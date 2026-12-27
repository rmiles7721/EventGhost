import ast
import threading
import socket
import traceback
import sys
import atexit

eg = None

# The wire protocol is '\r' terminated text lines, encoded as UTF-8.
ENCODING = 'utf-8'


def _recv_line(sock, buf):
    """
    Read from sock until buf (bytes) contains a '\r'. Returns the decoded
    line and the remaining bytes.
    """
    while b'\r' not in buf:
        chunk = sock.recv(4096)
        if not chunk:
            raise ConnectionError('connection closed by peer')
        buf += chunk
    line, _, rest = buf.partition(b'\r')
    return line.decode(ENCODING, 'replace'), rest


def _send_line(sock, message):
    sock.sendall((str(message) + '\r').encode(ENCODING))


class SocketException(Exception):
    def __init__(self, msg):
        self.msg = msg

    def __str__(self):
        return str(self.msg)


class SocketDataError(SocketException):
    pass


class SocketCommandError(SocketException):
    pass


class SocketConnectionError(SocketException):

    def __getitem__(self, item):
        if item in self.__dict__:
            return self.__dict__[item]

        return self.msg[item]


def shutdown():
    import wx
    wx.CallAfter(eg.app.Exit)

    return True


# The only commands another instance may send. Everything else is refused, and
# the arguments are read as plain data. Nothing that arrives here is executed.
COMMANDS = (
    'eg.PluginInstall.Import',
    'eg.TriggerEvent',
    'eg.document.HideFrame',
    'eg.document.IsDirty',
    'eg.document.Open',
    'eg.document.Save',
    'eg.document.SetIsDirty',
    'eg.document.ShowFrame',
    'shutdown',
)


def get_command(name):
    if name not in COMMANDS:
        raise SocketCommandError('Command not allowed: ' + name)
    if name == 'shutdown':
        return shutdown
    command = eg
    for attribute in name.split('.')[1:]:
        command = getattr(command, attribute)
    return command


def parse_data(data):
    try:
        res = ast.literal_eval(data)
    except (ValueError, SyntaxError, TypeError, MemoryError, RuntimeError):
        raise SocketDataError('Data malformed: ' + data)
    if not isinstance(res, tuple):
        raise SocketDataError('Data not allowed: ' + data)
    return res


def process_data(message):
    """
    Run a command from COMMANDS. Raises SocketException if the message is not
    valid; the connection must be closed then, because the sender is not
    EventGhost (it can be a web page that sends an HTTP request to this port).
    """
    name, _, data = message.partition(',')
    command = get_command(name.strip())
    args = parse_data(data.strip() or '()')

    try:
        return command(*args)
    except Exception:
        eg.PrintDebugNotice(traceback.format_exc())
        return None


def send_message(message):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.settimeout(2.0)
    try:
        # if running from source (our Py2ExeBootScript.py isn't used)
        sys.stderr._displayMessage = False
    except AttributeError:
        pass
    sys.stderr.write('New Instance: send message ' + repr(message) + '\n')
    res = None

    try:
        sock.connect(('127.0.0.1', 38765))
        data, buf = _recv_line(sock, b'')
        if data == '?':
            _send_line(sock, message)
            response, buf = _recv_line(sock, buf)
            sys.stderr.write('New Instance: response ' + repr(response) + '\n')
            _send_line(sock, 'closecon')

            try:
                res = ast.literal_eval(response)
            except (ValueError, SyntaxError):
                res = response

    except TimeoutError:
        pass
    except OSError:
        pass

    _close_sock(sock)
    return res


def _close_sock(sock):
    try:
        sock.shutdown(socket.SHUT_RDWR)
    except AttributeError:
        return
    except OSError:
        pass

    try:
        sock.close()
    except OSError:
        pass


def is_eg_running():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.settimeout(2.0)
    try:
        sock.connect(('127.0.0.1', 38765))
        data, _ = _recv_line(sock, b'')
        if data == '?':
            _send_line(sock, 'testcon')
            res = True
        else:
            res = None

    except TimeoutError:
        res = None
    except OSError:
        res = False

    _close_sock(sock)
    return res


class Client(threading.Thread):

    def __init__(self, handler, ip, sock, id):
        self.timeout_clicks = 0
        self.id = id
        self.rsa_key = None
        self.handler = handler
        self.ip = ip
        self.sock = sock
        self.event = threading.Event()
        threading.Thread.__init__(
            self,
            name=f'Socket Client: {ip}:{id}'
        )
        eg.PrintDebugNotice('new client')

    def run(self):
        try:
            self.sock.settimeout(1)
            data = b''
            _send_line(self.sock, '?')
        except OSError:
            pass

        else:
            while not self.event.is_set():
                try:
                    command, data = _recv_line(self.sock, data)

                    if not self.event.is_set():
                        eg.PrintDebugNotice(' ---> EG - ' + repr(command))

                        if command in ('testcon', 'closecon'):
                            self.event.set()
                        else:
                            self.Send(process_data(command))
                except SocketException as err:
                    eg.PrintDebugNotice(str(err))
                    self.event.set()

                except TimeoutError:
                    self.timeout_clicks += 1
                    if self.timeout_clicks == 600 or self.event.is_set():
                        self.Send('closecon')
                        self.event.set()

                except OSError:
                    self.event.set()

            eg.PrintDebugNotice('connection closed')

        _close_sock(self.sock)
        self.sock = None

    def Send(self, message):
        eg.PrintDebugNotice('<---- EG - ' + repr(message))
        _send_line(self.sock, message)

    def Start(self):
        self.start()

    def Stop(self):
        self.event.set()


class Server(threading.Thread):

    def __init__(self):
        self.unauth_count = 0
        self.sock = None
        self.threads = []
        self.error_count = 0
        self.conn_count = 0
        self.event = threading.Event()
        threading.Thread.__init__(self, name='Socket Server')

    def run(self):
        atexit.register(self.Stop)

        def start_sock():
            try:
                eg.PrintDebugNotice('starting...')
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
                s.bind(('127.0.0.1', 38765))
                # SOMAXCONN = 2147483647
                s.listen(socket.SOMAXCONN)
                s.settimeout(1)
                eg.PrintDebugNotice('started.')
                return s
            except OSError:
                eg.PrintDebugNotice('startup failed.')
                eg.PrintDebugNotice(traceback.format_exc())
                return None

        def restart_sock():
            self.error_count += 1

            if self.error_count > 2:
                self.end_threads()
                _close_sock(self.sock)

                self.event.wait(self.error_count)

                return start_sock()
            return self.sock

        self.sock = sock = start_sock()

        if sock is not None:
            while not self.event.is_set():
                try:
                    conn, addr = sock.accept()
                    if self.event.is_set():
                        _close_sock(conn)
                    else:
                        self.conn_count += 1
                        t = Client(self, addr[0], conn, self.conn_count)
                        t.start()
                        self.threads.append(t)
                        self.threads = list(t for t in self.threads if t.is_alive())
                        self.error_count = 0
                except TimeoutError:
                    pass

                except OSError:
                    tb = traceback.format_exc().split('\n')
                    tb = '    ' + '\n    '.join(tb)
                    eg.PrintDebugNotice('connection error')
                    eg.PrintDebugNotice(tb)

                    if not self.event.is_set():
                        self.sock = sock = restart_sock()
                        while not self.event.is_set() and self.sock is None:
                            self.sock = sock = restart_sock()

            eg.PrintDebugNotice('stopping...')
            self.end_threads()
            _close_sock(self.sock)
            eg.PrintDebugNotice('stopped.')

    def Send(self, message):
        self.threads = list(t for t in self.threads if t.is_alive())
        for t in self.threads:
            t.Send(message)

    def Start(self):
        global eg
        eg = __import__('eg')
        self.start()
        return self

    def end_threads(self):
        while self.threads:
            t = self.threads.pop(0)
            if t.is_alive():
                t.Stop()
                self.threads += [t]

    def Stop(self):
        if not self.event.is_set():
            self.event.set()
            self.join(2.0)


def Start():
    server = Server()
    return server.Start()
