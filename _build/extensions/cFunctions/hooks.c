#define PY_SSIZE_T_CLEAN
#include "Python.h"
#include <windows.h>
#include "utils.h"
#include "hooks.h"
#include "keyhook.h"
#include "mousehook.h"

volatile DWORD gLastTickCount;
volatile BOOL gIsInIdle = FALSE;
DWORD gWaitThreadId = 0;
static DWORD gHookThreadId = 0;
static HANDLE gHookThreadHandle = NULL;
static HANDLE gWaitThreadHandle = NULL;
static HANDLE waitEvent = NULL;
DWORD gIdleTimeout = 60000;

static PyObject *gPyIdleCallback = NULL;
static PyObject *gPyUnIdleCallback = NULL;


/* Call one of the idle callbacks from a non-Python thread. */
static void CallIdleCallback(PyObject **callbackPtr)
{
	PyGILState_STATE gil;
	PyObject *callback, *res;

	if (Py_IsFinalizing())
		return;
	gil = PyGILState_Ensure();
	callback = *callbackPtr;
	if (callback != NULL) {
		Py_INCREF(callback);
		res = PyObject_CallNoArgs(callback);
		if (res == NULL)
			PyErr_Print();
		else
			Py_DECREF(res);
		Py_DECREF(callback);
	}
	PyGILState_Release(gil);
}


static HMODULE GetOwnModuleHandle(void)
{
	HMODULE hMod = NULL;

	GetModuleHandleExW(
		GET_MODULE_HANDLE_EX_FLAG_FROM_ADDRESS |
		GET_MODULE_HANDLE_EX_FLAG_UNCHANGED_REFCOUNT,
		(LPCWSTR) &GetOwnModuleHandle,
		&hMod);
	return hMod;
}


static DWORD WINAPI
HookThreadProc(LPVOID startupEvent)
{
	MSG msg;
	BOOL bRet;
	HMODULE hMod;

	CoInitialize(NULL);
	khData.lock = CreateMutexW(NULL, FALSE, NULL);
	if (0 == SetThreadPriority(GetCurrentThread(), THREAD_PRIORITY_TIME_CRITICAL))
		ErrorExit("SetThreadPriority");
	hMod = GetOwnModuleHandle();
	SetKeyboardHook(hMod);
	SetMouseHook(hMod);
	PeekMessageW(&msg, NULL, WM_USER, WM_USER, PM_NOREMOVE);
	SetEvent((HANDLE) startupEvent);
	DBG("HookThread: started");
	while ((bRet = GetMessageW(&msg, NULL, 0, 0)) != 0)
	{
		if (bRet == -1)
		{
			DBG("HookThreadProc: GetMessage: error");
			break;
		}
		else
		{
			if (msg.message == WM_USER + 1)
			{
				DBG("HookThread: WM_USER+1\n");
			}
			TranslateMessage(&msg);
			DispatchMessageW(&msg);
		}
	}
	UnsetKeyboardHook();
	UnsetMouseHook();
	CloseHandle(khData.lock);
	CoUninitialize();
	DBG("HookThread: stopped");
	return 0;
}


static DWORD WINAPI
WaitThreadProc(LPVOID startupEvent)
{
	DWORD res;
	HANDLE pHandles[1];
	MSG msg;
	BOOL isKeyDown = FALSE;
	DWORD timeout, elapsed;

	pHandles[0] = waitEvent;
	CoInitialize(NULL);
	gLastTickCount = GetTickCount();

	if (0 == SetThreadPriority(GetCurrentThread(), THREAD_PRIORITY_TIME_CRITICAL))
		ErrorExit("WaitThread SetThreadPriority");

	PeekMessageW(&msg, NULL, WM_USER, WM_USER, PM_NOREMOVE);
	SetEvent((HANDLE) startupEvent);
	DBG("WaitThread: started");
	while (1)
	{
		while (PeekMessageW(&msg, NULL, 0, 0, PM_REMOVE))
		{
			switch (msg.message)
			{
				case WM_USER + 1: // awake thread
					DBG("WaitThread: WM_USER+1: awake)");
					if (gIsInIdle)
					{
						DBG("    calling gPyUnIdleCallback");
						CallIdleCallback(&gPyUnIdleCallback);
						gIsInIdle = FALSE;
					}
					continue;
				case WM_USER + 2: // key down
					DBG("WaitThread: WM_USER+2: key down");
					isKeyDown = TRUE;
					continue;
				case WM_USER + 3: // key up
					DBG("WaitThread: WM_USER+3: key up");
					isKeyDown = FALSE;
					continue;
				case WM_QUIT:
					DBG("WaitThread: WM_QUIT");
					goto out;
				default:
					DBG("WaitThread: got mesg");
					TranslateMessage(&msg);
					DispatchMessageW(&msg);
			}
		}
		if (isKeyDown)
		{
			timeout = 100;
		}
		else if (gIsInIdle)
		{
			timeout = INFINITE;
		}
		else
		{
			elapsed = GetTickCount() - gLastTickCount;
			timeout = (elapsed >= gIdleTimeout) ? 0 : gIdleTimeout - elapsed;
		}
		DBG("timeout: %lu", timeout);
		res = MsgWaitForMultipleObjects(1, pHandles, FALSE, timeout, QS_ALLEVENTS);

		switch (res)
		{
			case WAIT_OBJECT_0:
				DBG("WaitThread: WAIT_OBJECT_0");
				continue;
			case WAIT_OBJECT_0 + 1:
				DBG("WaitThread: WAIT_OBJECT_0+1");
				continue;
			case WAIT_TIMEOUT:
				DBG("WaitThread: WAIT_TIMEOUT");
				if (isKeyDown)
				{
					isKeyDown = CheckKeyState();
				}
				if (!gIsInIdle && ((GetTickCount() - gLastTickCount) >= gIdleTimeout))
				{
					DBG("    calling PyIdleCallback");
					CallIdleCallback(&gPyIdleCallback);
					gIsInIdle = TRUE;
				}
				continue;
			default:
				DBG("WaitThread: ***unknow result!***\n");
				continue;
		}
	}
out:
	DBG("WaitThread: stopped");
	CoUninitialize();
	return 0;
}


void AwakeWaitThread(void)
{
	gLastTickCount = GetTickCount();
	if (gIsInIdle)
		PostThreadMessageW(gWaitThreadId, WM_USER + 1, 0, 0);
}


PyObject *
SetIdleTime(PyObject *self, PyObject *args)
// def SetIdleTime(milliseconds) => None
{
	unsigned long idleTimeout;

	if (!PyArg_ParseTuple(args, "k", &idleTimeout))
		return NULL;
	gIdleTimeout = idleTimeout;
	PostThreadMessageW(gWaitThreadId, WM_USER + 1, 0, 0);
	Py_RETURN_NONE;
}


PyObject *
ResetIdleTimer(PyObject *self, PyObject *args)
{
	PostThreadMessageW(gWaitThreadId, WM_USER + 1, 0, 0);
	Py_RETURN_NONE;
}


static BOOL WaitForStartup(HANDLE startupEvent)
{
	DWORD res;

	Py_BEGIN_ALLOW_THREADS
	res = WaitForSingleObject(startupEvent, 3000);
	Py_END_ALLOW_THREADS
	return res == WAIT_OBJECT_0;
}


PyObject *
StartHooks(PyObject *self, PyObject *args)
// def StartHooks(idleCallback, unidleCallback) => None
{
	HANDLE startupEvent;
	PyObject *idleCallback, *unIdleCallback;

	if (!PyArg_ParseTuple(args, "OO", &idleCallback, &unIdleCallback))
		return NULL;
	if (gHookThreadId != 0 || gWaitThreadId != 0)
		RAISE_SYSTEMERR("hooks are already started");

	Py_INCREF(idleCallback);
	Py_XSETREF(gPyIdleCallback, idleCallback);
	Py_INCREF(unIdleCallback);
	Py_XSETREF(gPyUnIdleCallback, unIdleCallback);

	DBG("RegisterKeyhook");
	if (waitEvent == NULL)
		waitEvent = CreateEventW(NULL, FALSE, FALSE, NULL);
	startupEvent = CreateEventW(NULL, TRUE, FALSE, NULL);
	gWaitThreadHandle = CreateThread(
		NULL,           // default security
		0,              // default stack size
		WaitThreadProc, // name of the thread function
		startupEvent,   // the thread parameters
		0,              // default startup flags
		&gWaitThreadId);
	if (gWaitThreadHandle == NULL || !WaitForStartup(startupEvent))
	{
		CloseHandle(startupEvent);
		RAISE_SYSTEMERR("WAIT_TIMEOUT for WaitThread");
	}
	ResetEvent(startupEvent);
	if (PostThreadMessageW(gWaitThreadId, WM_USER + 1, 0, 0) == 0)
	{
		CloseHandle(startupEvent);
		RAISE_SYSTEMERR("PostThreadMessage WaitThread");
	}

	gHookThreadHandle = CreateThread(
		NULL,           // default security
		0,              // default stack size
		HookThreadProc, // name of the thread function
		startupEvent,   // the thread parameters
		0,              // default startup flags
		&gHookThreadId);
	if (gHookThreadHandle == NULL || !WaitForStartup(startupEvent))
	{
		CloseHandle(startupEvent);
		RAISE_SYSTEMERR("WAIT_TIMEOUT for HookThread");
	}
	CloseHandle(startupEvent);

	Py_RETURN_NONE;
}


static BOOL StopThread(DWORD *threadId, HANDLE *threadHandle)
{
	DWORD res;

	if (*threadId == 0)
		return TRUE;
	if (PostThreadMessageW(*threadId, WM_QUIT, 0, 0) == 0)
		return FALSE;
	/* The thread might need the GIL to finish a callback. */
	Py_BEGIN_ALLOW_THREADS
	res = WaitForSingleObject(*threadHandle, 3000);
	Py_END_ALLOW_THREADS
	if (res != WAIT_OBJECT_0)
		return FALSE;
	CloseHandle(*threadHandle);
	*threadHandle = NULL;
	*threadId = 0;
	return TRUE;
}


PyObject *
StopHooks(PyObject *self, PyObject *args)
// def StopHooks() => None
{
	DBG("StopHooks");

	if (!StopThread(&gHookThreadId, &gHookThreadHandle))
		RAISE_SYSTEMERR("could not stop HookThread");
	if (!StopThread(&gWaitThreadId, &gWaitThreadHandle))
		RAISE_SYSTEMERR("could not stop WaitThread");
	gIsInIdle = FALSE;
	Py_CLEAR(gPyIdleCallback);
	Py_CLEAR(gPyUnIdleCallback);
	Py_RETURN_NONE;
}
