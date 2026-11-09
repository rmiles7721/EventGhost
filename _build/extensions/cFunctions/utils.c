#define PY_SSIZE_T_CLEAN
#include "Python.h"
#include <windows.h>
#include <stdio.h>
#include "utils.h"

void ErrorExit(const char *functionName)
{
    LPWSTR msgBuf = NULL;
    WCHAR displayBuf[1024];
    DWORD dw = GetLastError();

    FormatMessageW(
        FORMAT_MESSAGE_ALLOCATE_BUFFER |
        FORMAT_MESSAGE_FROM_SYSTEM |
        FORMAT_MESSAGE_IGNORE_INSERTS,
        NULL,
        dw,
        MAKELANGID(LANG_NEUTRAL, SUBLANG_DEFAULT),
        (LPWSTR) &msgBuf,
        0, NULL);

    _snwprintf_s(
        displayBuf, _countof(displayBuf), _TRUNCATE,
        L"%hs failed with error %lu: %s",
        functionName, dw, msgBuf ? msgBuf : L"");
    MessageBoxW(NULL, displayBuf, L"Error", MB_OK);

    if (msgBuf)
        LocalFree(msgBuf);
    ExitProcess(dw);
}


void dbgprint(const char *fmt, ...)
{
    char buf[1024];
    va_list ap;

    va_start(ap, fmt);
    vsnprintf(buf, sizeof(buf), fmt, ap);
    va_end(ap);
    OutputDebugStringA(buf);
}


int HandleConverter(PyObject *obj, void *result)
{
    void *handle;
    PyObject *number;

    if (obj == Py_None) {
        *(void **)result = NULL;
        return 1;
    }
    if (PyLong_Check(obj)) {
        handle = PyLong_AsVoidPtr(obj);
    } else {
        number = PyNumber_Long(obj);
        if (number == NULL) {
            PyErr_Format(PyExc_TypeError,
                         "expected an integer handle, got %.200s",
                         Py_TYPE(obj)->tp_name);
            return 0;
        }
        handle = PyLong_AsVoidPtr(number);
        Py_DECREF(number);
    }
    if (handle == NULL && PyErr_Occurred())
        return 0;
    *(void **)result = handle;
    return 1;
}
