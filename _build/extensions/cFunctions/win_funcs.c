#define PY_SSIZE_T_CLEAN
#include "Python.h"
#include <windows.h>
#include <tlhelp32.h>
#include "utils.h"
#include "win_funcs.h"

#define WINDOW_TEXT_BUFFER 512


static BOOL CALLBACK
EnumAllWindowsProc(HWND hwnd, LPARAM lParam)
{
	PyObject *item;

	item = PyLong_FromVoidPtr(hwnd);
	if (item == NULL)
		return FALSE;
	if (PyList_Append((PyObject *) lParam, item) < 0)
	{
		Py_DECREF(item);
		return FALSE;
	}
	Py_DECREF(item);
	return TRUE;
}


static BOOL CALLBACK
EnumVisibleWindowsProc(HWND hwnd, LPARAM lParam)
{
	if (IsWindowVisible(hwnd))
		return EnumAllWindowsProc(hwnd, lParam);
	return TRUE;
}


PyObject *
GetTopLevelWindowList(PyObject *self, PyObject *args)
// def GetTopLevelWindowList(includeInvisible=True) => [hwnd, ...]
{
	PyObject *pyWindowList;
	int invisible = TRUE;

	if (!PyArg_ParseTuple(args, "|p", &invisible))
		return NULL;
	pyWindowList = PyList_New(0);
	if (pyWindowList == NULL)
		return NULL;
	EnumWindows(
		invisible ? EnumAllWindowsProc : EnumVisibleWindowsProc,
		(LPARAM) pyWindowList);
	if (PyErr_Occurred())
	{
		Py_DECREF(pyWindowList);
		return NULL;
	}
	return pyWindowList;
}


PyObject *
GetWindowChildsList(PyObject *self, PyObject *args)
// def GetWindowChildsList(hwndParent, includeInvisible=True) => [hwnd, ...]
{
	PyObject *pyWindowList;
	int invisible = TRUE;
	HWND hWndParent;

	if (!PyArg_ParseTuple(args, "O&|p", HandleConverter, &hWndParent, &invisible))
		return NULL;
	pyWindowList = PyList_New(0);
	if (pyWindowList == NULL)
		return NULL;
	EnumChildWindows(
		hWndParent,
		invisible ? EnumAllWindowsProc : EnumVisibleWindowsProc,
		(LPARAM) pyWindowList);
	if (PyErr_Occurred())
	{
		Py_DECREF(pyWindowList);
		return NULL;
	}
	return pyWindowList;
}


PyObject *
PyWin_GetWindowText(PyObject *self, PyObject *args)
// def GetWindowText(hwnd) => str
{
	HWND hwnd;
	int len;
	WCHAR buffer[WINDOW_TEXT_BUFFER];

	if (!PyArg_ParseTuple(args, "O&", HandleConverter, &hwnd))
		return NULL;
	Py_BEGIN_ALLOW_THREADS
	len = GetWindowTextW(hwnd, buffer, WINDOW_TEXT_BUFFER);
	Py_END_ALLOW_THREADS
	return PyUnicode_FromWideChar(buffer, len);
}


PyObject *
PyWin_GetClassName(PyObject *self, PyObject *args)
// def GetClassName(hwnd) => str
{
	HWND hwnd;
	int len;
	WCHAR buffer[WINDOW_TEXT_BUFFER];

	if (!PyArg_ParseTuple(args, "O&", HandleConverter, &hwnd))
		return NULL;
	Py_BEGIN_ALLOW_THREADS
	len = GetClassNameW(hwnd, buffer, WINDOW_TEXT_BUFFER);
	Py_END_ALLOW_THREADS
	return PyUnicode_FromWideChar(buffer, len);
}


static HANDLE CreateProcessSnapshot(PROCESSENTRY32W *pe32)
{
	HANDLE hProcessSnap;
	BOOL ok;

	Py_BEGIN_ALLOW_THREADS
	hProcessSnap = CreateToolhelp32Snapshot(TH32CS_SNAPPROCESS, 0);
	Py_END_ALLOW_THREADS
	if (hProcessSnap == INVALID_HANDLE_VALUE)
	{
		PyErr_SetFromWindowsErrWithFilename(0, "CreateToolhelp32Snapshot");
		return INVALID_HANDLE_VALUE;
	}
	pe32->dwSize = sizeof(PROCESSENTRY32W);
	ok = Process32FirstW(hProcessSnap, pe32);
	if (!ok)
	{
		PyErr_SetFromWindowsErrWithFilename(0, "Process32First");
		CloseHandle(hProcessSnap);
		return INVALID_HANDLE_VALUE;
	}
	return hProcessSnap;
}


PyObject *
GetProcessName(PyObject *self, PyObject *args)
// def GetProcessName(pid) => str (exe file name or "<not found>")
{
	HANDLE hProcessSnap;
	PROCESSENTRY32W pe32;
	unsigned long pid;

	if (!PyArg_ParseTuple(args, "k", &pid))
		return NULL;

	hProcessSnap = CreateProcessSnapshot(&pe32);
	if (hProcessSnap == INVALID_HANDLE_VALUE)
		return NULL;
	do
	{
		if (pe32.th32ProcessID == pid)
		{
			CloseHandle(hProcessSnap);
			return PyUnicode_FromWideChar(pe32.szExeFile, -1);
		}
	} while (Process32NextW(hProcessSnap, &pe32));

	CloseHandle(hProcessSnap);
	return PyUnicode_FromString("<not found>");
}


PyObject *
GetProcessDict(PyObject *self, PyObject *args)
// def GetProcessDict() => {pid: exeName, ...}
{
	HANDLE hProcessSnap;
	PROCESSENTRY32W pe32;
	PyObject *pyDict, *pyPid, *pyName;
	int res;

	if (!PyArg_ParseTuple(args, ""))
		return NULL;

	hProcessSnap = CreateProcessSnapshot(&pe32);
	if (hProcessSnap == INVALID_HANDLE_VALUE)
		return NULL;

	pyDict = PyDict_New();
	if (pyDict == NULL)
		goto error;
	do
	{
		pyPid = PyLong_FromUnsignedLong(pe32.th32ProcessID);
		if (pyPid == NULL)
			goto error;
		pyName = PyUnicode_FromWideChar(pe32.szExeFile, -1);
		if (pyName == NULL)
		{
			Py_DECREF(pyPid);
			goto error;
		}
		res = PyDict_SetItem(pyDict, pyPid, pyName);
		Py_DECREF(pyPid);
		Py_DECREF(pyName);
		if (res < 0)
			goto error;
	} while (Process32NextW(hProcessSnap, &pe32));

	CloseHandle(hProcessSnap);
	return pyDict;

error:
	CloseHandle(hProcessSnap);
	Py_XDECREF(pyDict);
	return NULL;
}
