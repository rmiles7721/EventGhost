#ifndef CFUNCTIONS_UTILS_H
#define CFUNCTIONS_UTILS_H

extern void ErrorExit(const char *functionName);
extern void dbgprint(const char *fmt, ...);

/* PyArg_ParseTuple "O&" converter: accepts an int (or anything with
   __int__, like a winreg PyHKEY) or None and stores it as a pointer-sized
   handle (HWND, HKEY, ...) in *(void **)result. */
extern int HandleConverter(PyObject *obj, void *result);

//#define DEBUG

#ifdef DEBUG
	#define DBG(...) dbgprint(__VA_ARGS__)
#else
	#define DBG(...)
#endif

#define RAISE_SYSTEMERR(msg) {PyErr_SetString(PyExc_SystemError, msg); return NULL;}

#endif
