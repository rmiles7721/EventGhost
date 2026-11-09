// VistaVolEvents: Core Audio (Vista+) master volume / mute access and
// change notifications for EventGhost (Python 3 extension module).
#define PY_SSIZE_T_CLEAN
#include "Python.h"
#include "stdafx.h"
#include <stdlib.h>
#include <stdio.h>
#include <math.h>
#include <windows.h>
#include <mmdeviceapi.h>
#include <endpointvolume.h>
#include <string.h>
#include <wchar.h>
#include <Functiondiscoverykeys_devpkey.h>

#define EXIT_ON_ERROR(hr)  \
              if (FAILED(hr)) { goto Exit; }

#define SAFE_RELEASE(punk)  \
              if ((punk) != NULL)  \
                { (punk)->Release(); (punk) = NULL; }

static PyObject *VolumeHandler = NULL;
static PyObject *MuteHandler = NULL;
static IMMDevice *defaultDevice = NULL;
static IMMDevice *selectedDevice = NULL;
static IMMDeviceCollection *deviceList = NULL;
static IMMDeviceEnumerator *deviceEnumerator = NULL;
static IAudioEndpointVolume *defaultVolume = NULL;
static IAudioEndpointVolume *selectedVolume = NULL;
static BOOL lastMute = FALSE;
static float lastVolume = 0;


/* Calls VolumeHandler or MuteHandler as handler(mute, "volume") from a COM
   notification thread. Acquires the GIL itself. */
static void CallHandler(PyObject **handlerPtr, BOOL iMute, float fVolume) {
  PyGILState_STATE state;
  PyObject *handler, *res;
  char str[16] = "";

  if (*handlerPtr == NULL || Py_IsFinalizing())
    return;
  sprintf_s(str, sizeof(str), "%3.2f", fVolume * 100);
  state = PyGILState_Ensure();
  handler = *handlerPtr;
  if (handler != NULL) {
    Py_INCREF(handler);
    res = PyObject_CallFunction(handler, "is", (int) iMute, str);
    if (res == NULL)
      PyErr_Print();
    else
      Py_DECREF(res);
    Py_DECREF(handler);
  }
  PyGILState_Release(state);
}


/* Fires the mute or the volume event if the state changed. */
static void ReportChange(BOOL iMute, float fVolume) {
  if (iMute != lastMute) {
    CallHandler(&MuteHandler, iMute, fVolume);
    lastMute = iMute;
    lastVolume = fVolume;
  } else if (fabs(lastVolume - fVolume) >= 0.000099) {
    CallHandler(&VolumeHandler, iMute, fVolume);
    lastVolume = fVolume;
  }
}


class CAudioEndpointVolumeCallback : public IAudioEndpointVolumeCallback {
  LONG _cRef;

public:
  CAudioEndpointVolumeCallback() :
    _cRef(1) {
  }

  virtual ~CAudioEndpointVolumeCallback() {
  }

  // IUnknown methods -- AddRef, Release, and QueryInterface
  // (the instance is static, so it is never deleted)

  ULONG STDMETHODCALLTYPE AddRef() {
    return InterlockedIncrement(&_cRef);
  }

  ULONG STDMETHODCALLTYPE Release() {
    return InterlockedDecrement(&_cRef);
  }

  HRESULT STDMETHODCALLTYPE QueryInterface(REFIID riid, VOID **ppvInterface) {
    if (IID_IUnknown == riid) {
      AddRef();
      *ppvInterface = (IUnknown*)this;
    } else if (__uuidof(IAudioEndpointVolumeCallback) == riid) {
      AddRef();
      *ppvInterface = (IAudioEndpointVolumeCallback*)this;
    } else {
      *ppvInterface = NULL;
      return E_NOINTERFACE;
    }
    return S_OK;
  }

  // Callback method for endpoint-volume-change notifications.

  HRESULT STDMETHODCALLTYPE OnNotify(PAUDIO_VOLUME_NOTIFICATION_DATA pNotify) {
    HRESULT hr, skipCOM;
    BOOL iMute;
    float fVolume;

    if (pNotify == NULL) {
      return E_INVALIDARG;
    }
    skipCOM = CoInitializeEx(NULL, COINIT_APARTMENTTHREADED);
    if (defaultVolume == NULL) goto Exit;
    hr = defaultVolume->GetMasterVolumeLevelScalar(&fVolume);
    EXIT_ON_ERROR(hr);
    hr = defaultVolume->GetMute(&iMute);
    EXIT_ON_ERROR(hr);
    ReportChange(iMute, fVolume);
  Exit:
    if (skipCOM == S_OK) {
      CoUninitialize();
    }
    return S_OK;
  }
};

static CAudioEndpointVolumeCallback EPVolEvents;


class CMMNotificationClient : public IMMNotificationClient {
  LONG _cRef;

public:
  CMMNotificationClient() :
    _cRef(1) {
  }

  virtual ~CMMNotificationClient() {
  }

  // IUnknown methods -- AddRef, Release, and QueryInterface
  // (the instance is static, so it is never deleted)

  ULONG STDMETHODCALLTYPE AddRef() {
    return InterlockedIncrement(&_cRef);
  }

  ULONG STDMETHODCALLTYPE Release() {
    return InterlockedDecrement(&_cRef);
  }

  HRESULT STDMETHODCALLTYPE QueryInterface(
    REFIID riid, VOID **ppvInterface) {
    if (IID_IUnknown == riid) {
      AddRef();
      *ppvInterface = (IUnknown*)this;
    } else if (__uuidof(IMMNotificationClient) == riid) {
      AddRef();
      *ppvInterface = (IMMNotificationClient*)this;
    } else {
      *ppvInterface = NULL;
      return E_NOINTERFACE;
    }
    return S_OK;
  }

  // Callback methods for device-event notifications.

  HRESULT STDMETHODCALLTYPE OnDefaultDeviceChanged(
    EDataFlow flow, ERole role,
    LPCWSTR pwstrDeviceId) {
    HRESULT hr, skipCOM;
    BOOL iMute;
    float fVolume;

    if (defaultVolume == NULL || deviceEnumerator == NULL) return S_OK;

    if (flow == eRender && role == eConsole) {
      skipCOM = CoInitializeEx(NULL, COINIT_APARTMENTTHREADED);
      defaultVolume->UnregisterControlChangeNotify((IAudioEndpointVolumeCallback*)&EPVolEvents);
      SAFE_RELEASE(defaultVolume);
      SAFE_RELEASE(defaultDevice);
      hr = deviceEnumerator->GetDefaultAudioEndpoint(eRender, eConsole, &defaultDevice);
      EXIT_ON_ERROR(hr);
      hr = defaultDevice->Activate(__uuidof(IAudioEndpointVolume), CLSCTX_INPROC_SERVER, NULL, (LPVOID *)&defaultVolume);
      EXIT_ON_ERROR(hr);
      hr = defaultVolume->RegisterControlChangeNotify((IAudioEndpointVolumeCallback*)&EPVolEvents);
      EXIT_ON_ERROR(hr);

      hr = defaultVolume->GetMute(&iMute);
      EXIT_ON_ERROR(hr);
      hr = defaultVolume->GetMasterVolumeLevelScalar(&fVolume);
      EXIT_ON_ERROR(hr);
      ReportChange(iMute, fVolume);
    Exit:
      if (skipCOM == S_OK) {
        CoUninitialize();
      }
    }
    return S_OK;
  }

  HRESULT STDMETHODCALLTYPE OnDeviceAdded(LPCWSTR pwstrDeviceId) {
    return S_OK;
  };

  HRESULT STDMETHODCALLTYPE OnDeviceRemoved(LPCWSTR pwstrDeviceId) {
    return S_OK;
  }

  HRESULT STDMETHODCALLTYPE OnDeviceStateChanged(
    LPCWSTR pwstrDeviceId,
    DWORD dwNewState) {
    return S_OK;
  }

  HRESULT STDMETHODCALLTYPE OnPropertyValueChanged(
    LPCWSTR pwstrDeviceId,
    const PROPERTYKEY key) {
    return S_OK;
  }
};

static CMMNotificationClient EPDevEvents;


BOOL APIENTRY DllMain(HMODULE hModule, DWORD ul_reason_for_call, LPVOID lpReserved) {
  switch (ul_reason_for_call) {
    case DLL_PROCESS_ATTACH:
      DisableThreadLibraryCalls(hModule);
      break;
    case DLL_PROCESS_DETACH:
      // Only clean up on FreeLibrary (lpReserved == NULL); at process exit
      // COM may already be gone.
      if (lpReserved == NULL) {
        if (defaultVolume != NULL) defaultVolume->UnregisterControlChangeNotify((IAudioEndpointVolumeCallback*)&EPVolEvents);
        if (deviceEnumerator != NULL) deviceEnumerator->UnregisterEndpointNotificationCallback((IMMNotificationClient*)&EPDevEvents);
        SAFE_RELEASE(selectedVolume);
        SAFE_RELEASE(selectedDevice);
        SAFE_RELEASE(deviceList);
        SAFE_RELEASE(defaultVolume);
        SAFE_RELEASE(defaultDevice);
        SAFE_RELEASE(deviceEnumerator);
      }
      break;
  }
  return TRUE;
}


/* Selects the first active endpoint whose friendly name starts with
   deviceId (the legacy mixer API, which the Python side uses to build the
   device list, truncates names to 31 characters). Sets selectedVolume, or
   leaves it NULL if nothing matches. */
static void SelectDevice(const wchar_t *deviceId) {
  HRESULT hr;
  UINT count = 0;
  size_t idLen = wcslen(deviceId);

  SAFE_RELEASE(selectedVolume);
  SAFE_RELEASE(selectedDevice);
  SAFE_RELEASE(deviceList);
  if (deviceEnumerator == NULL) return;

  hr = deviceEnumerator->EnumAudioEndpoints(eAll, DEVICE_STATE_ACTIVE, &deviceList);
  if (FAILED(hr)) return;
  hr = deviceList->GetCount(&count);
  if (FAILED(hr)) return;

  for (UINT i = 0; i < count; i++) {
    IMMDevice *device = NULL;
    IPropertyStore *pProps = NULL;
    PROPVARIANT varName;
    BOOL match = FALSE;

    hr = deviceList->Item(i, &device);
    if (FAILED(hr)) continue;
    hr = device->OpenPropertyStore(STGM_READ, &pProps);
    if (SUCCEEDED(hr)) {
      PropVariantInit(&varName);
      hr = pProps->GetValue(PKEY_Device_FriendlyName, &varName);
      if (SUCCEEDED(hr) && varName.vt == VT_LPWSTR && varName.pwszVal != NULL) {
        match = (wcsncmp(varName.pwszVal, deviceId, idLen) == 0);
      }
      PropVariantClear(&varName);
      pProps->Release();
    }
    if (match) {
      hr = device->Activate(__uuidof(IAudioEndpointVolume), CLSCTX_INPROC_SERVER, NULL, (LPVOID *)&selectedVolume);
      if (FAILED(hr)) selectedVolume = NULL;
      selectedDevice = device;
      return;
    }
    device->Release();
  }
}


/* Selects the device named by a str argument. Returns FALSE with an
   exception set on errors. */
static BOOL SelectDeviceFromObject(PyObject *deviceObj) {
  wchar_t *deviceId;

  deviceId = PyUnicode_AsWideCharString(deviceObj, NULL);
  if (deviceId == NULL) return FALSE;
  // Keeps the GIL: the selected* globals are not otherwise synchronized.
  SelectDevice(deviceId);
  PyMem_Free(deviceId);
  return TRUE;
}


// def GetMasterVolume(deviceName) => float 0.0..1.0 (None if not found)
static PyObject *Get_MasterVolume(PyObject *self, PyObject *args) {
  HRESULT hr;
  PyObject *deviceObj;
  float fVolume = 0;

  if (!PyArg_ParseTuple(args, "U:GetMasterVolume", &deviceObj)) return NULL;
  if (!SelectDeviceFromObject(deviceObj)) return NULL;
  if (selectedVolume == NULL) Py_RETURN_NONE;

  hr = selectedVolume->GetMasterVolumeLevelScalar(&fVolume);
  if (FAILED(hr)) return PyErr_SetFromWindowsErr(hr);
  return PyFloat_FromDouble(fVolume);
}


// def SetMasterVolume(value, deviceName) => None
static PyObject *Set_MasterVolume(PyObject *self, PyObject *args) {
  HRESULT hr;
  PyObject *deviceObj;
  float fVolume = 0;

  if (!PyArg_ParseTuple(args, "fU:SetMasterVolume", &fVolume, &deviceObj)) return NULL;
  if (!SelectDeviceFromObject(deviceObj)) return NULL;
  if (selectedVolume == NULL) Py_RETURN_NONE;

  hr = selectedVolume->SetMasterVolumeLevelScalar(fVolume, NULL);
  if (FAILED(hr)) return PyErr_SetFromWindowsErr(hr);
  Py_RETURN_NONE;
}


// def GetMute(deviceName) => int 0/1 (None if not found)
static PyObject *Get_Mute(PyObject *self, PyObject *args) {
  HRESULT hr;
  PyObject *deviceObj;
  BOOL iMute = FALSE;

  if (!PyArg_ParseTuple(args, "U:GetMute", &deviceObj)) return NULL;
  if (!SelectDeviceFromObject(deviceObj)) return NULL;
  if (selectedVolume == NULL) Py_RETURN_NONE;

  hr = selectedVolume->GetMute(&iMute);
  if (FAILED(hr)) return PyErr_SetFromWindowsErr(hr);
  return PyLong_FromLong(iMute);
}


// def SetMute(mute, deviceName) => None
static PyObject *Set_Mute(PyObject *self, PyObject *args) {
  HRESULT hr;
  PyObject *deviceObj;
  int iMute = 0;

  if (!PyArg_ParseTuple(args, "iU:SetMute", &iMute, &deviceObj)) return NULL;
  if (!SelectDeviceFromObject(deviceObj)) return NULL;
  if (selectedVolume == NULL) Py_RETURN_NONE;

  hr = selectedVolume->SetMute(iMute ? TRUE : FALSE, NULL);
  if (FAILED(hr)) return PyErr_SetFromWindowsErr(hr);
  Py_RETURN_NONE;
}


static PyObject *SetHandler(PyObject **handlerPtr, PyObject *args) {
  PyObject *handler;

  if (!PyArg_ParseTuple(args, "O", &handler)) return NULL;
  if (handler == Py_None) {
    Py_CLEAR(*handlerPtr);
  } else {
    if (!PyCallable_Check(handler)) {
      PyErr_SetString(PyExc_TypeError, "handler must be callable");
      return NULL;
    }
    Py_INCREF(handler);
    Py_XSETREF(*handlerPtr, handler);
  }
  Py_RETURN_NONE;
}


// def RegisterVolumeHandler(handler) => None; handler(mute, "volume")
static PyObject *Register_Volume_Handler(PyObject *self, PyObject *args) {
  return SetHandler(&VolumeHandler, args);
}


// def RegisterMuteHandler(handler) => None; handler(mute, "volume")
static PyObject *Register_Mute_Handler(PyObject *self, PyObject *args) {
  return SetHandler(&MuteHandler, args);
}


static struct PyMethodDef VistaVolEvents_methods[] = {
  {"RegisterVolumeHandler", Register_Volume_Handler, METH_VARARGS, ""},
  {"RegisterMuteHandler",   Register_Mute_Handler,   METH_VARARGS, ""},
  {"GetMute",               Get_Mute,                METH_VARARGS, ""},
  {"SetMute",               Set_Mute,                METH_VARARGS, ""},
  {"GetMasterVolume",       Get_MasterVolume,        METH_VARARGS, ""},
  {"SetMasterVolume",       Set_MasterVolume,        METH_VARARGS, ""},
  {NULL, NULL, 0, NULL}
};


static struct PyModuleDef VistaVolEvents_module = {
  PyModuleDef_HEAD_INIT,
  "VistaVolEvents",
  "Core Audio (Vista+) master volume / mute access and change notifications.",
  -1,
  VistaVolEvents_methods
};


PyMODINIT_FUNC PyInit_VistaVolEvents(void) {
  HRESULT hr;
  BOOL iMute;
  float fVolume;
  PyObject *module;

  module = PyModule_Create(&VistaVolEvents_module);
  if (module == NULL) return NULL;

  // COM stays initialized for the importing thread (EventGhost's main
  // thread already has COM initialized, so this normally just adds a
  // reference). The objects below must outlive this function.
  CoInitializeEx(NULL, COINIT_APARTMENTTHREADED);
  hr = CoCreateInstance(__uuidof(MMDeviceEnumerator), NULL, CLSCTX_INPROC_SERVER, __uuidof(IMMDeviceEnumerator), (LPVOID *)&deviceEnumerator);
  EXIT_ON_ERROR(hr);
  hr = deviceEnumerator->RegisterEndpointNotificationCallback((IMMNotificationClient*)&EPDevEvents);
  EXIT_ON_ERROR(hr);

  hr = deviceEnumerator->GetDefaultAudioEndpoint(eRender, eConsole, &defaultDevice);
  EXIT_ON_ERROR(hr);
  hr = defaultDevice->Activate(__uuidof(IAudioEndpointVolume), CLSCTX_INPROC_SERVER, NULL, (LPVOID *)&defaultVolume);
  EXIT_ON_ERROR(hr);
  hr = defaultVolume->RegisterControlChangeNotify((IAudioEndpointVolumeCallback*)&EPVolEvents);
  EXIT_ON_ERROR(hr);
  hr = defaultVolume->GetMute(&iMute);
  if (SUCCEEDED(hr)) {
    lastMute = iMute;
  }
  hr = defaultVolume->GetMasterVolumeLevelScalar(&fVolume);
  if (SUCCEEDED(hr)) {
    lastVolume = fVolume;
  }
Exit:
  return module;
}
