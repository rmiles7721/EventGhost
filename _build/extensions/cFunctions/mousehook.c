#define PY_SSIZE_T_CLEAN
#include "Python.h"
#include <windows.h>
#include "utils.h"
#include "hooks.h"
#include "mousehook.h"

static PyObject* gPyMouseCallback = NULL;
HHOOK oldMouseHook = NULL;


LRESULT CALLBACK MouseHookProc(int nCode, WPARAM wParam, LPARAM lParam) 
{
	PyObject *callback, *pyRes;
	PyGILState_STATE gil;
	BOOL block = FALSE;
	PMSLLHOOKSTRUCT mhs;
	static BOOL mouseState[5] = {FALSE, FALSE, FALSE, FALSE, FALSE};
	const char *mesg = NULL;
	int buttonNum = 0;
	int param = 0;
	
	AwakeWaitThread();
	if (nCode == HC_ACTION)
	{	
		mhs = (PMSLLHOOKSTRUCT) lParam;
		switch(wParam)
		{
			//case WM_LBUTTONDOWN:
			//	DBG("WM_LBUTTONDOWN");
			//	mouseState[0] = TRUE;
			//	mesg = "LeftButton";
			//	buttonNum = 0;
			//	param = 1;
			//	break;
			//case WM_LBUTTONUP:
			//	DBG("WM_LBUTTONUP");
			//	mouseState[0] = FALSE;
			//	mesg = "LeftButton";
			//	buttonNum = 0;
			//	param = 0;
			//	break;
			//case WM_MOUSEMOVE:
			//	DBG("WM_MOUSEMOVE");
			//	break;
			//case WM_MOUSEWHEEL:
			//	DBG("WM_MOUSEWHEEL");
			//	break;
			case WM_MBUTTONDOWN:
				DBG("WM_MBUTTONDOWN");
				mouseState[1] = TRUE;
				mesg = "MiddleButton";
				buttonNum = 1;
				param = 1;
				break;
			case WM_MBUTTONUP:
				DBG("WM_MBUTTONUP");
				mouseState[1] = FALSE;
				mesg = "MiddleButton";
				buttonNum = 1;
				param = 0;
				break;
			//case WM_RBUTTONDOWN:
			//	DBG("WM_RBUTTONDOWN");
			//	mouseState[2] = TRUE;
			//	mesg = "RightButton";
			//	buttonNum = 2;
			//	param = 1;
			//	break;
			//case WM_RBUTTONUP:
			//	DBG("WM_RBUTTONUP");
			//	mouseState[2] = FALSE;
			//	mesg = "RightButton";
			//	buttonNum = 2;
			//	param = 0;
			//	break;
			case WM_XBUTTONDOWN:
				DBG("WM_XBUTTONDOWN");
				if (HIWORD(mhs->mouseData) == XBUTTON1)
				{
					mouseState[3] = TRUE;
					mesg = "XButton1";
					buttonNum = 3;
				}else{
					mouseState[4] = TRUE;
					mesg = "XButton2";
					buttonNum = 4;
				}
				param = 1;
				break;
			case WM_XBUTTONUP:
				DBG("WM_XBUTTONUP");
				if (HIWORD(mhs->mouseData) == XBUTTON1)
				{
					mouseState[3] = FALSE;
					mesg = "XButton1";
					buttonNum = 3;
				}else{
					mouseState[4] = FALSE;
					mesg = "XButton2";
					buttonNum = 4;
				}
				param = 0;
				break;
			//case WM_XBUTTONDBLCLK:
			//	DBG("WM_XBUTTONDBLCLK");
			//	break;
			//default:
			//	DBG("unknown mouse message");
		}
		if (mesg && gPyMouseCallback && !Py_IsFinalizing())
		{
			gil = PyGILState_Ensure();
			// Re-read under the GIL; SetMouseCallback might have replaced it.
			callback = gPyMouseCallback;
			if (callback != NULL)
			{
				Py_INCREF(callback);
				pyRes = PyObject_CallFunction(callback, "sii", mesg, buttonNum, param);
				if (pyRes == NULL)
				{
					PyErr_Print();
				}
				else
				{
					block = (pyRes == Py_True);
					Py_DECREF(pyRes);
				}
				Py_DECREF(callback);
			}
			PyGILState_Release(gil);
			if (block)
				return 42;
		}
		//print("%i: x:%i, y:%i", mhs->time, mhs->pt.x, mhs->pt.y);
	}
	return CallNextHookEx(oldMouseHook, nCode, wParam, lParam);
}


PyObject *
SetMouseCallback(PyObject *self, PyObject *args)
// def SetMouseCallback(callback) => None
{
	PyObject* callback;

	if (!PyArg_ParseTuple(args, "O", &callback))
		return NULL;
	if (callback == Py_None)
	{
		Py_CLEAR(gPyMouseCallback);
	}
	else
	{
		Py_INCREF(callback);
		Py_XSETREF(gPyMouseCallback, callback);
	}
	Py_RETURN_NONE;
}


void SetMouseHook(HINSTANCE hMod)
{
	oldMouseHook = SetWindowsHookExW(WH_MOUSE_LL, MouseHookProc, (HINSTANCE) hMod, 0);
}

void UnsetMouseHook(void)
{
	if (oldMouseHook != NULL)
	{
		UnhookWindowsHookEx(oldMouseHook);
		oldMouseHook = NULL;
	}
}
