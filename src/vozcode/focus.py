"""Integracao com janelas do Windows: recuperar o foco antes de colar.

Quando o ditado e disparado pelo widget flutuante, o clique tira o foco do
terminal. Antes de enviar Ctrl+V precisamos devolver o foco para a janela que
estava ativa (o OpenCode, o editor, o navegador...).
"""

from __future__ import annotations

import os
import threading
import time

IS_WINDOWS = os.name == "nt"

if IS_WINDOWS:
    import ctypes
    from ctypes import wintypes

    _user32 = ctypes.WinDLL("user32", use_last_error=True)
    _kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)

    _SW_RESTORE = 9

    _user32.GetForegroundWindow.restype = wintypes.HWND
    _user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
    _user32.GetWindowThreadProcessId.restype = wintypes.DWORD
    _user32.IsWindow.argtypes = [wintypes.HWND]
    _user32.IsWindow.restype = wintypes.BOOL
    _user32.IsIconic.argtypes = [wintypes.HWND]
    _user32.IsIconic.restype = wintypes.BOOL
    _user32.ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]
    _user32.ShowWindow.restype = wintypes.BOOL
    _user32.SetForegroundWindow.argtypes = [wintypes.HWND]
    _user32.SetForegroundWindow.restype = wintypes.BOOL
    _user32.BringWindowToTop.argtypes = [wintypes.HWND]
    _user32.BringWindowToTop.restype = wintypes.BOOL
    _user32.AttachThreadInput.argtypes = [wintypes.DWORD, wintypes.DWORD, wintypes.BOOL]
    _user32.AttachThreadInput.restype = wintypes.BOOL
    _user32.GetWindowRect.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.RECT)]
    _user32.GetWindowRect.restype = wintypes.BOOL


def get_foreground() -> int:
    """Handle (HWND) da janela em foco, ou 0."""
    if not IS_WINDOWS:
        return 0
    return int(_user32.GetForegroundWindow() or 0)


def window_pid(hwnd: int) -> int:
    """PID dono da janela."""
    if not IS_WINDOWS or not hwnd:
        return 0
    pid = wintypes.DWORD(0)
    _user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
    return int(pid.value)


def window_rect(hwnd: int) -> tuple[int, int, int, int] | None:
    """Retangulo (esquerda, topo, direita, base) da janela."""
    if not IS_WINDOWS or not hwnd:
        return None
    rect = wintypes.RECT()
    if not _user32.GetWindowRect(hwnd, ctypes.byref(rect)):
        return None
    return int(rect.left), int(rect.top), int(rect.right), int(rect.bottom)


def focus_window(hwnd: int) -> bool:
    """Traz a janela para frente e devolve o foco do teclado."""
    if not IS_WINDOWS or not hwnd or not _user32.IsWindow(hwnd):
        return False
    if int(_user32.GetForegroundWindow() or 0) == hwnd:
        return True
    if _user32.IsIconic(hwnd):
        _user32.ShowWindow(hwnd, _SW_RESTORE)

    current_thread = int(_kernel32.GetCurrentThreadId())
    foreground = int(_user32.GetForegroundWindow() or 0)
    foreground_thread = int(_user32.GetWindowThreadProcessId(foreground, None)) if foreground else 0

    attached = False
    if foreground_thread and foreground_thread != current_thread:
        attached = bool(_user32.AttachThreadInput(current_thread, foreground_thread, True))
    try:
        _user32.BringWindowToTop(hwnd)
        _user32.SetForegroundWindow(hwnd)
    finally:
        if attached:
            _user32.AttachThreadInput(current_thread, foreground_thread, False)

    if int(_user32.GetForegroundWindow() or 0) == hwnd:
        return True

    # Ultimo recurso: um toque de ALT libera o bloqueio de foreground do Windows.
    try:
        import keyboard

        keyboard.send("alt")
        time.sleep(0.05)
        _user32.SetForegroundWindow(hwnd)
    except Exception:
        pass
    return int(_user32.GetForegroundWindow() or 0) == hwnd


class ForegroundTracker:
    """Lembra a ultima janela em foco que nao pertence ao proprio VozCode."""

    def __init__(self, interval_s: float = 0.2, own_pid: int | None = None) -> None:
        self.interval_s = interval_s
        self.own_pid = os.getpid() if own_pid is None else own_pid
        self._last = 0
        self._lock = threading.Lock()
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None

    @property
    def last(self) -> int:
        with self._lock:
            return self._last

    def poll(self) -> int:
        hwnd = get_foreground()
        if hwnd and window_pid(hwnd) != self.own_pid:
            with self._lock:
                self._last = hwnd
        return hwnd

    def start(self) -> None:
        if not IS_WINDOWS:
            return
        self._stop.clear()
        self._thread = threading.Thread(target=self._loop, daemon=True)
        self._thread.start()

    def stop(self) -> None:
        self._stop.set()

    def _loop(self) -> None:
        while not self._stop.is_set():
            try:
                self.poll()
            except Exception:
                pass
            self._stop.wait(self.interval_s)
