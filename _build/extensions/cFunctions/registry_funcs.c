#define PY_SSIZE_T_CLEAN
#include "Python.h"
#include <windows.h>
#include "utils.h"
#include "registry_funcs.h"

#define MAX_KEY_LENGTH 256
#define MAX_VALUE_NAME 16384


PyObject *
RegEnumKeysAndValues(PyObject *self, PyObject *args)
// def RegEnumKeysAndValues(hKey) => (
//     [(subKeyName, numSubKeys, numValues), ...],
//     [(valueName, valueType), ...]
// )
// hKey is an int (e.g. winreg.HKEYType.handle or a predefined HKEY_* constant)
{
    HKEY hKey;
    HKEY hSubKey;
    PyObject *pyKeyNameList = NULL;
    PyObject *pyValueNameList = NULL;
    PyObject *pyTemp;
    PyObject *pyName;
    WCHAR achKey[MAX_KEY_LENGTH];
    WCHAR *achValue = NULL;
    DWORD cchName;
    DWORD cchValue;
    DWORD cSubKeys = 0;
    DWORD cValues = 0;
    DWORD cType;
    DWORD cSubSubValues, cSubSubKeys;
    DWORD i;
    LONG retCode;

    if (!PyArg_ParseTuple(args, "O&", HandleConverter, &hKey))
        return NULL;

    Py_BEGIN_ALLOW_THREADS
    retCode = RegQueryInfoKeyW(
        hKey, NULL, NULL, NULL,
        &cSubKeys, NULL, NULL,
        &cValues, NULL, NULL,
        NULL, NULL);
    Py_END_ALLOW_THREADS
    if (retCode != ERROR_SUCCESS)
        return PyErr_SetFromWindowsErrWithFilename(retCode, "RegQueryInfoKey");

    pyKeyNameList = PyList_New(0);
    if (pyKeyNameList == NULL)
        goto error;
    for (i = 0; i < cSubKeys; i++)
    {
        cchName = MAX_KEY_LENGTH;
        retCode = RegEnumKeyExW(hKey, i, achKey, &cchName, NULL, NULL, NULL, NULL);
        if (retCode != ERROR_SUCCESS)
            continue;
        cSubSubKeys = 0;
        cSubSubValues = 0;
        if (RegOpenKeyExW(hKey, achKey, 0, KEY_READ, &hSubKey) == ERROR_SUCCESS)
        {
            RegQueryInfoKeyW(
                hSubKey, NULL, NULL, NULL,
                &cSubSubKeys, NULL, NULL,
                &cSubSubValues, NULL, NULL,
                NULL, NULL);
            RegCloseKey(hSubKey);
        }
        pyName = PyUnicode_FromWideChar(achKey, cchName);
        if (pyName == NULL)
            goto error;
        pyTemp = Py_BuildValue("(Nkk)", pyName, cSubSubKeys, cSubSubValues);
        if (pyTemp == NULL)
            goto error;
        if (PyList_Append(pyKeyNameList, pyTemp) < 0)
        {
            Py_DECREF(pyTemp);
            goto error;
        }
        Py_DECREF(pyTemp);
    }

    pyValueNameList = PyList_New(0);
    if (pyValueNameList == NULL)
        goto error;
    achValue = (WCHAR *) PyMem_Malloc(MAX_VALUE_NAME * sizeof(WCHAR));
    if (achValue == NULL)
    {
        PyErr_NoMemory();
        goto error;
    }
    for (i = 0; i < cValues; i++)
    {
        cchValue = MAX_VALUE_NAME;
        achValue[0] = L'\0';
        retCode = RegEnumValueW(hKey, i, achValue, &cchValue, NULL, &cType, NULL, NULL);
        if (retCode != ERROR_SUCCESS)
            continue;
        pyName = PyUnicode_FromWideChar(achValue, cchValue);
        if (pyName == NULL)
            goto error;
        pyTemp = Py_BuildValue("(Nk)", pyName, cType);
        if (pyTemp == NULL)
            goto error;
        if (PyList_Append(pyValueNameList, pyTemp) < 0)
        {
            Py_DECREF(pyTemp);
            goto error;
        }
        Py_DECREF(pyTemp);
    }
    PyMem_Free(achValue);
    return Py_BuildValue("(NN)", pyKeyNameList, pyValueNameList);

error:
    PyMem_Free(achValue);
    Py_XDECREF(pyKeyNameList);
    Py_XDECREF(pyValueNameList);
    return NULL;
}
