#include <windows.h>
#include <stdio.h>
#include <stdlib.h>
#include "strsafe.h"
#include <objbase.h>

#pragma warning(disable:4200)  //
#pragma warning(disable:4201)  // nameless struct/union
#pragma warning(disable:4214)  // bit field types other than int

#include <setupapi.h>
#include <basetyps.h>
#include "usbdi.h"
#include <winusb.h>

#pragma warning(default:4200)
#pragma warning(default:4201)
#pragma warning(default:4214)

// Global variable for the instance (i.e. module) handle
static HINSTANCE hInstance = NULL;

typedef struct _ThreadParams {
	PWCHAR devicePath;
	HANDLE startEvent;
	HANDLE endEvent;
	HANDLE thread;
	HWND notifyWnd;
	UINT msg;
	UINT chunkSize;
	BOOL suppressRepeat;
	UINT error;
} ThreadParams, *PThreadParams;


void Stop(PThreadParams threadParams);


BOOL WINAPI DllMain(HINSTANCE hModule, DWORD dwReason, LPVOID lpvReserved)
{
	switch(dwReason)
	{
	case DLL_PROCESS_ATTACH:
		DisableThreadLibraryCalls(hModule);
		hInstance = hModule;
		break;
	case DLL_PROCESS_DETACH:
		break;
	default:
	    break;
	}
	return TRUE;
}


static DWORD WINAPI Reader(LPVOID lpParam)
{
	PThreadParams params = (PThreadParams) lpParam;
	BOOL bResult = FALSE;
	HANDLE deviceHandle = INVALID_HANDLE_VALUE;
	WINUSB_INTERFACE_HANDLE usbHandle = NULL;
	USB_INTERFACE_DESCRIPTOR ifaceDescriptor;
	WINUSB_PIPE_INFORMATION pipeInfo;
	UCHAR inPipeId = 0;
	ULONG length = 0;
	UCHAR* buffer = NULL;
	UCHAR* oldBuffer = NULL;
	UCHAR* tmpBuffer;
	OVERLAPPED overlapped;
	HANDLE handles[2];
	int i;

	memset(&overlapped, 0, sizeof(OVERLAPPED));
	params->error = 1;
	deviceHandle = CreateFileW(
		params->devicePath,
		GENERIC_WRITE | GENERIC_READ,
		FILE_SHARE_WRITE | FILE_SHARE_READ,
		NULL,
		OPEN_EXISTING,
		FILE_ATTRIBUTE_NORMAL | FILE_FLAG_OVERLAPPED, NULL
	);

	if (deviceHandle == INVALID_HANDLE_VALUE)
	{
		printf("Failed to open the device, error - %lu", GetLastError());
		goto exit;
	}

	bResult = WinUsb_Initialize(deviceHandle, &usbHandle);
	if (!bResult)
		goto exit;

	bResult = WinUsb_QueryInterfaceSettings(usbHandle, 0, &ifaceDescriptor);
	if (!bResult)
		goto exit;

	for (i=0; i<ifaceDescriptor.bNumEndpoints; i++)
	{
		bResult = WinUsb_QueryPipe(usbHandle, 0, (UCHAR) i, &pipeInfo);
		if (!bResult)
			goto exit;
		if (USB_ENDPOINT_DIRECTION_IN(pipeInfo.PipeId))
			inPipeId = pipeInfo.PipeId;
	}

	if (inPipeId==0)
		goto exit;

	overlapped.hEvent = CreateEventW(NULL, TRUE, FALSE, NULL);
	handles[0] = overlapped.hEvent;
	handles[1] = params->endEvent;
	// (the 32-bit build allocated only sizeof(chunkSize) == 4 bytes here)
	buffer = (UCHAR*) HeapAlloc(GetProcessHeap(), HEAP_ZERO_MEMORY, params->chunkSize);
	oldBuffer = (UCHAR*) HeapAlloc(GetProcessHeap(), HEAP_ZERO_MEMORY, params->chunkSize);
	if (!overlapped.hEvent || !buffer || !oldBuffer)
		goto exit;

	params->error = 0;
	SetEvent(params->startEvent);
	while (TRUE)
	{
		WinUsb_ReadPipe(usbHandle, inPipeId, buffer, params->chunkSize, &length, &overlapped);
		if (WaitForMultipleObjects(2, handles, FALSE, INFINITE)!=WAIT_OBJECT_0)
		{
			WinUsb_AbortPipe(usbHandle, inPipeId);
			goto exit;
		}
		WinUsb_GetOverlappedResult(usbHandle, &overlapped, &length, FALSE);
		if (!params->suppressRepeat || memcmp(buffer, oldBuffer, params->chunkSize))
			SendMessageW(params->notifyWnd, params->msg, (WPARAM) length, (LPARAM) buffer);
		tmpBuffer = oldBuffer;
		oldBuffer = buffer;
		buffer = tmpBuffer;
		ResetEvent(overlapped.hEvent);
	}

exit:
	if (usbHandle) WinUsb_Free(usbHandle);
	if (deviceHandle != INVALID_HANDLE_VALUE) CloseHandle(deviceHandle);
	if (overlapped.hEvent) CloseHandle(overlapped.hEvent);
	if (buffer) HeapFree(GetProcessHeap(), 0, buffer);
	if (oldBuffer) HeapFree(GetProcessHeap(), 0, oldBuffer);
	SetEvent(params->startEvent);
	return 1;
}


// Exported (see WinUsbWrapper.def). Returns an opaque pointer, so ctypes
// callers must declare restype = c_void_p and
// argtypes = (HWND, UINT, c_wchar_p, UINT, BOOL).
// The reader thread sends msg to notifyWnd with wParam = number of bytes
// read and lParam = pointer to the data (valid only during SendMessage).
PThreadParams Start(HWND notifyWnd, UINT msg, const WCHAR* devicePath, UINT chunkSize, BOOL suppressRepeat)
{
	PThreadParams threadParams;
	size_t pathLen;

	if (!devicePath || !chunkSize)
		return NULL;
	threadParams = (PThreadParams) HeapAlloc(GetProcessHeap(), HEAP_ZERO_MEMORY, sizeof(ThreadParams));
	if (!threadParams)
	{
		printf("Start.HeapAlloc failed!");
		return NULL;
	}
	// Keep a private copy: the caller's buffer is only valid during the call.
	pathLen = wcslen(devicePath) + 1;
	threadParams->devicePath = (PWCHAR) HeapAlloc(GetProcessHeap(), 0, pathLen * sizeof(WCHAR));
	if (!threadParams->devicePath)
		goto error_exit;
	memcpy(threadParams->devicePath, devicePath, pathLen * sizeof(WCHAR));
	threadParams->startEvent = CreateEventW(NULL, TRUE, FALSE, NULL);
	if (!threadParams->startEvent)
	{
		printf("Start.CreateEvent1 failed");
		goto error_exit;
	}
	threadParams->endEvent = CreateEventW(NULL, TRUE, FALSE, NULL);
	if (!threadParams->endEvent)
	{
		printf("Start.CreateEvent2 failed");
		goto error_exit;
	}
	threadParams->notifyWnd = notifyWnd;
	threadParams->msg = msg;
	threadParams->chunkSize = chunkSize;
	threadParams->suppressRepeat = suppressRepeat;
	threadParams->thread = CreateThread(NULL, 0, Reader, threadParams, 0, NULL);
	if (!threadParams->thread)
	{
		printf("Start.CreateThread failed");
		goto error_exit;
	}
	if (WaitForSingleObject(threadParams->startEvent, 2000) != WAIT_OBJECT_0
		|| threadParams->error)
	{
		Stop(threadParams);
		return NULL;
	}
	return threadParams;

error_exit:
	if (threadParams->startEvent) CloseHandle(threadParams->startEvent);
	if (threadParams->endEvent) CloseHandle(threadParams->endEvent);
	if (threadParams->devicePath) HeapFree(GetProcessHeap(), 0, threadParams->devicePath);
	HeapFree(GetProcessHeap(), 0, threadParams);
	return NULL;
}


// Exported. argtypes = (c_void_p,)
void Stop(PThreadParams threadParams)
{
	if (!threadParams)
		return;
	if (threadParams->endEvent)
		SetEvent(threadParams->endEvent);
	if (threadParams->thread)
	{
		if (WaitForSingleObject(threadParams->thread, 1000)!=WAIT_OBJECT_0)
		{
			// Still running: leak the parameters rather than free them
			// under the thread's feet.
			printf("Error waiting for thread\r\n");
			return;
		}
		CloseHandle(threadParams->thread);
	}
	if (threadParams->endEvent)
		CloseHandle(threadParams->endEvent);
	if (threadParams->startEvent)
		CloseHandle(threadParams->startEvent);
	if (threadParams->devicePath)
		HeapFree(GetProcessHeap(), 0, threadParams->devicePath);
	HeapFree(GetProcessHeap(), 0, threadParams);
}
