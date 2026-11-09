Porting plugins to Python 3
===========================

EventGhost now runs on 64-bit Python 3.15 with wxPython 4 ("Phoenix")
instead of 32-bit Stackless Python 2.7 with wxPython Classic. The ``eg.*``
API is unchanged, but plugin code has to be valid Python 3 and follow a few
new rules. All plugins shipped with EventGhost have been ported; use them as
examples.

Python
------

* Text is ``str`` everywhere: event strings, payloads, paths, window titles,
  registry values and exception messages. Do not ``.decode()`` or
  ``.encode("mbcs")`` them any more.
* ``bytes`` are only used at binary boundaries. ``eg.SerialThread`` and
  ``eg.WinApi.serial`` read and write ``bytes``. HID callbacks
  (``eg.WinApi.HID``) receive ``bytes``, and so do sockets. Encode and
  decode explicitly with the protocol's encoding. Indexing ``bytes`` gives
  ``int``.
* ``/`` always returns a float. Use ``//`` for pixel sizes, indices and
  ``struct`` values.
* Removed modules: ``asyncore``/``asynchat`` are still available through
  the ``pyasyncore``/``pyasynchat`` packages that EventGhost ships. Replace
  ``imp`` with ``importlib``, ``urllib2``/``httplib`` with
  ``urllib.request``/``http.client``, and ``time.clock`` with
  ``time.perf_counter``.
* Python scripts inside a tree (``EventGhost.PythonScript`` /
  ``PythonCommand``) run under Python 3 as well.

64-bit
------

* ctypes: declare ``argtypes``/``restype`` for every function that takes
  or returns a handle or pointer. Use ``HWND``, ``HANDLE``, ``WPARAM``,
  ``LPARAM``, ``LRESULT`` or ``c_void_p``, never ``c_long``/``c_int``.
  Prefer the ``W`` (wide character) Win32 functions.
* ``INVALID_HANDLE_VALUE`` returned through a pointer-sized ``restype``
  is ``0xFFFFFFFFFFFFFFFF``. Compare against
  ``eg.WinApi.Dynamic.INVALID_HANDLE_VALUE``.
* 32-bit DLLs and in-process COM servers cannot be loaded. A plugin that
  depends on a vendor DLL needs a 64-bit build of it.

wxPython Phoenix
----------------

* Use the Phoenix spellings: ``wx.Bitmap`` instead of ``wx.EmptyBitmap``
  and ``BitmapFromImage``, ``SetToolTip`` instead of ``SetToolTipString``,
  ``GetItemData`` instead of ``GetPyData``, and ``wx.adv.TaskBarIcon``,
  ``wx.adv.DatePickerCtrl`` and so on.
* wxWidgets 3.3 raises ``wx.wxAssertionError`` for invalid sizer flags.
  Examples are ``wx.EXPAND`` combined with ``wx.ALIGN_*``, or alignment
  flags along the sizer's own orientation.
* Sizes, positions and colours must be ``int``.
* ``wx.FlexGridSizer(rows, cols)`` needs four arguments:
  ``FlexGridSizer(rows, cols, vgap, hgap)``.
* Use ``wx.NewIdRef()`` instead of the deprecated ``wx.NewId()``.

Tasklets
--------

Stackless Python is gone. ``eg.Tasklet``, ``eg.TaskletDialog`` and
``eg.AsTasklet`` keep their API but are implemented on top of the
``greenlet`` package. ``eg.Tasklet.Channel`` replaces
``stackless.channel``. Code must not ``import stackless``.
