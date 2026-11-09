#ifndef CFUNCTIONS_KEYHOOK_H
#define CFUNCTIONS_KEYHOOK_H

extern PyObject *
SetKeyboardCallback(PyObject *self, PyObject *args);

extern void
SetKeyboardHook(HINSTANCE hMod);

extern void
UnsetKeyboardHook(void);

extern BOOL CheckKeyState(void);

typedef struct {
  BYTE numPressedKeys;
  BYTE lastNumPressedKeys;
  DWORD lastVkCode;
  DWORD lastScanCode;
  DWORD lastFlags;
  BOOL lastWasBlocked;
  BOOL blockNextWin;
  BYTE lastWin;
  BYTE pressedKeys[16];
  HANDLE lock;
} KEYHOOK_DATA;

extern KEYHOOK_DATA khData;

#endif
