#define PY_SSIZE_T_CLEAN
#include "Python.h"
#include <windows.h>

#include "registry_funcs.h"
#include "hooks.h"
#include "keyhook.h"
#include "mousehook.h"
#include "win_funcs.h"


static PyMethodDef cFunctions_methods[] = {
	{"RegEnumKeysAndValues", RegEnumKeysAndValues, METH_VARARGS, ""},
	{"StartHooks", StartHooks, METH_VARARGS, ""},
	{"StopHooks", StopHooks, METH_VARARGS, ""},
	{"ResetIdleTimer", ResetIdleTimer, METH_VARARGS, ""},
	{"SetIdleTime", SetIdleTime, METH_VARARGS, ""},
	{"SetKeyboardCallback", SetKeyboardCallback, METH_VARARGS, ""},
	{"SetMouseCallback", SetMouseCallback, METH_VARARGS, ""},
	{"GetTopLevelWindowList", GetTopLevelWindowList, METH_VARARGS, ""},
	{"GetWindowChildsList", GetWindowChildsList, METH_VARARGS, ""},
	{"GetProcessName", GetProcessName, METH_VARARGS, ""},
	{"GetProcessDict", GetProcessDict, METH_VARARGS, ""},
	{"GetWindowText", PyWin_GetWindowText, METH_VARARGS, ""},
	{"GetClassName", PyWin_GetClassName, METH_VARARGS, ""},
	{NULL, NULL, 0, NULL}
};


static struct PyModuleDef cFunctions_module = {
	PyModuleDef_HEAD_INIT,
	"cFunctions",
	"Native helper functions for EventGhost (window enumeration, "
	"low-level keyboard/mouse hooks, idle detection, registry).",
	-1,
	cFunctions_methods
};


PyMODINIT_FUNC
PyInit_cFunctions(void)
{
	return PyModule_Create(&cFunctions_module);
}
