# This file is part of EventGhost.
# Copyright © 2005-2020 EventGhost Project <http://www.eventghost.net/>
#
# EventGhost is free software: you can redistribute it and/or modify it under
# the terms of the GNU General Public License as published by the Free
# Software Foundation, either version 2 of the License, or (at your option)
# any later version.
#
# EventGhost is distributed in the hope that it will be useful, but WITHOUT
# ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or
# FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for
# more details.
#
# You should have received a copy of the GNU General Public License along
# with EventGhost. If not, see <http://www.gnu.org/licenses/>.

"""
    eg.Tasklet
    ~~~~~~~~~~

    Cooperative micro-threads ("tasklets") and channels built on greenlet.

    EventGhost used to run on Stackless Python. This module provides the small
    subset of the stackless API that EventGhost uses (tasklet creation, run(),
    blocking channels and the scheduler loop) on top of regular CPython and
    the greenlet package.

    All tasklets live in the GUI thread. The scheduling order mimics stackless
    with the default channel preference (-1, "prefer receiver"): a tasklet
    that hands control to another one without blocking is put at the *front*
    of the run queue, so control returns to it as soon as the other tasklet
    blocks or finishes. This matters because the wx main loop runs inside a
    tasklet that never blocks on its own.

    :copyright: 2009 by EventGhost team, see AUTHORS.txt for more details.
    :license: GNU GPL v2, see LICENSE.txt for more details.
"""

from collections import deque

import greenlet

__all__ = ["Tasklet", "Channel"]

# The run queue holds greenlets. Each tasklet's greenlet has a ``tasklet``
# attribute pointing back to its Tasklet; the root greenlet (the code outside
# of all tasklets) has ``tasklet = None``.
_root = greenlet.getcurrent()
_root.tasklet = None
_root.blocked = False
_runnables = deque()


def _current():
    return greenlet.getcurrent()


def _next_runnable():
    """Remove and return the greenlet that should run next."""
    while _runnables:
        glet = _runnables.popleft()
        if not glet.dead:
            return glet
    if _current() is not _root:
        return _root
    raise RuntimeError("Deadlock: the last runnable tasklet cannot block")


def _yield_to(glet, *value):
    """Run *glet* now and resume the current greenlet as soon as possible."""
    current = _current()
    if glet is current:
        return None
    _runnables.appendleft(current)
    return glet.switch(*value)


def _block():
    """Suspend the current greenlet until it is made runnable again."""
    current = _current()
    glet = _next_runnable()
    if glet is _root and current is not _root:
        # Nothing else can run. Falling back to the root would end
        # EventGhost's main loop (the root only waits for the program to
        # finish), so treat this as a deadlock in the blocking tasklet.
        _runnables.appendleft(_root)
        raise RuntimeError(
            "Deadlock: %r would block with no other tasklet to run"
            % (getattr(current, "tasklet", None) or current)
        )
    return glet.switch()


def _remove_runnable(glet):
    try:
        _runnables.remove(glet)
    except ValueError:
        pass


class Tasklet:
    countTasklets = 0

    def __init__(self, func):
        self.func = func
        self.args = ()
        self.kwargs = {}
        self.scheduled = False
        self._greenlet = greenlet.greenlet(self._Bootstrap, parent=_root)
        self._greenlet.tasklet = self
        self._greenlet.blocked = False
        Tasklet.countTasklets += 1
        self.taskId = Tasklet.countTasklets

    def __call__(self, *args, **kwargs):
        """
        Bind the arguments and append the tasklet to the run queue (like
        stackless.tasklet.setup()). Returns the tasklet itself.
        """
        self.args = args
        self.kwargs = kwargs
        self.scheduled = True
        _runnables.append(self._greenlet)
        return self

    def __repr__(self):
        name = getattr(self.func, "__qualname__", repr(self.func))
        return f"<Tasklet {self.taskId} {name}>"

    @property
    def alive(self):
        return not self._greenlet.dead

    @property
    def blocked(self):
        return self._greenlet.blocked

    def _Bootstrap(self):
        try:
            self.func(*self.args, **self.kwargs)
        except greenlet.GreenletExit:
            pass
        except Exception:
            try:
                import eg
                eg.PrintTraceback()
            except Exception:
                import traceback
                traceback.print_exc()
        finally:
            self.scheduled = False
            # Hand control to the next runnable greenlet when we return.
            self._greenlet.parent = _next_runnable()

    def run(self):
        """Switch to this tasklet immediately."""
        if self._greenlet.dead:
            raise RuntimeError(f"{self!r} is dead")
        if self.blocked:
            raise RuntimeError(f"{self!r} is blocked on a channel")
        if not self.scheduled:
            raise RuntimeError(f"{self!r} has not been set up")
        _remove_runnable(self._greenlet)
        _yield_to(self._greenlet)

    def kill(self):
        glet = self._greenlet
        if not glet.dead:
            glet.blocked = False
            _remove_runnable(glet)
            if glet:  # started
                _runnables.appendleft(_current())
                glet.throw(greenlet.GreenletExit)
            else:
                self.scheduled = False

    @classmethod
    def GetCurrent(cls):
        """Return the current Tasklet or None outside of tasklets."""
        return getattr(_current(), "tasklet", None)

    @classmethod
    def GetCurrentId(cls):
        task = cls.GetCurrent()
        return task.taskId if task is not None else 0

    @staticmethod
    def RunScheduler():
        """
        Run all runnable tasklets until none is left (like stackless.run()).
        Must be called from the root (non-tasklet) context.
        """
        while _runnables:
            glet = _runnables.popleft()
            if glet.dead or glet is _root:
                continue
            _runnables.append(_root)
            glet.switch()
            _remove_runnable(_root)


class Channel:
    """
    A synchronous channel between tasklets (like stackless.channel with the
    default preference -1: the receiver of a value runs first).
    """

    def __init__(self):
        self._receivers = deque()
        self._senders = deque()

    @property
    def balance(self):
        return len(self._senders) - len(self._receivers)

    def send(self, value):
        if self._receivers:
            receiver = self._receivers.popleft()
            receiver.blocked = False
            _yield_to(receiver, value)
            return
        current = _current()
        entry = (current, value)
        self._senders.append(entry)
        current.blocked = True
        try:
            _block()
        except BaseException:
            if entry in self._senders:
                self._senders.remove(entry)
            raise
        finally:
            current.blocked = False

    def receive(self):
        if self._senders:
            sender, value = self._senders.popleft()
            sender.blocked = False
            _runnables.appendleft(sender)
            return value
        current = _current()
        self._receivers.append(current)
        current.blocked = True
        try:
            return _block()
        except BaseException:
            if current in self._receivers:
                self._receivers.remove(current)
            raise
        finally:
            current.blocked = False


Tasklet.Channel = Channel
