#ifndef CFUNCTIONS_WIN_FUNCS_H
#define CFUNCTIONS_WIN_FUNCS_H

extern PyObject *
GetTopLevelWindowList(PyObject *self, PyObject *args);

extern PyObject *
GetWindowChildsList(PyObject *self, PyObject *args);

extern PyObject *
GetProcessName(PyObject *self, PyObject *args);

extern PyObject *
GetProcessDict(PyObject *self, PyObject *args);

extern PyObject *
PyWin_GetClassName(PyObject *self, PyObject *args);

extern PyObject *
PyWin_GetWindowText(PyObject *self, PyObject *args);

#endif
