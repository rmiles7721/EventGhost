#ifndef CFUNCTIONS_MOUSEHOOK_H
#define CFUNCTIONS_MOUSEHOOK_H

extern PyObject *
SetMouseCallback(PyObject *self, PyObject *args);

extern void
SetMouseHook(HINSTANCE hMod);

extern void
UnsetMouseHook(void);

#endif
