"""Widget flutuante opcional: clique para gravar, o texto e colado via Ctrl+V.

O widget e uma pequena bolinha sempre visivel (arraste para mover). Ao clicar:

    azul (pronto) -> vermelho (gravando) -> laranja (transcrevendo) -> cola

Como o clique tira o foco do terminal, o widget lembra qual janela estava ativa
e devolve o foco para ela antes de enviar o Ctrl+V. Assim o texto cai no prompt
do OpenCode (ou em qualquer outro app) e nao no proprio widget.
"""

from __future__ import annotations

import json
import os
import time
import tkinter as tk
from pathlib import Path
from typing import Any

from . import focus
from .app import ERROR, IDLE, LISTENING, TRANSCRIBING, Dictation
from .config import config_path, state_dir
from .logs import log

# Paleta por estado: (cor do circulo, cor do icone, cor da borda, cor da pilula)
_PALETTE = {
    IDLE: ("#2563eb", "#ffffff", "#1d4ed8", "#1d4ed8"),
    LISTENING: ("#dc2626", "#ffffff", "#b91c1c", "#991b1b"),
    TRANSCRIBING: ("#d97706", "#ffffff", "#b45309", "#b45309"),
    ERROR: ("#475569", "#fca5a5", "#334155", "#334155"),
}
_CAPTIONS = {
    LISTENING: "gravando...",
    TRANSCRIBING: "transcrevendo...",
    ERROR: "nada detectado",
}
_KEY = "#010203"  # cor magica para recorte transparente no Windows
_SIZE = 104
_HEIGHT = 112
_RADIUS = 30
_CX, _CY = _SIZE // 2, 38  # centro do circulo
_PILL_TOP, _PILL_BOTTOM = _HEIGHT - 28, _HEIGHT - 8
_FLASH_S = 1.0


def _pos_file() -> Path:
    return state_dir() / "widget.json"


def _load_pos() -> tuple[int, int] | None:
    try:
        data = json.loads(_pos_file().read_text(encoding="utf-8"))
        x, y = int(data["x"]), int(data["y"])
        if -5000 < x < 10000 and -5000 < y < 10000:
            return x, y
    except Exception:
        pass
    return None


def _save_pos(x: int, y: int) -> None:
    try:
        path = _pos_file()
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"x": int(x), "y": int(y)}), encoding="utf-8")
    except OSError:
        pass


class VozCodeWidget:
    """Botao flutuante desenhado em Tkinter (sem imagens externas)."""

    def __init__(self, root: tk.Tk, dictation: Dictation, cfg: dict[str, Any]) -> None:
        self.root = root
        self.dictation = dictation
        self.cfg = cfg
        self.tracker = focus.ForegroundTracker()
        self._incoming = IDLE  # ultimo estado recebido do Dictation (outra thread)
        self._state = IDLE
        self._flash_until = 0.0
        self._dragging = False
        self._moved = False
        self._press: tuple[int, int, int, int] | None = None
        self._hover = False
        self._last_drawn = ""
        self._last_hover = False

        self._setup_window()
        self._build_canvas()
        self._bind_events()
        self._poll_focus()
        self._sync()

    # ------------------------------------------------------------------ janela
    def _setup_window(self) -> None:
        root = self.root
        root.title("VozCode")
        root.overrideredirect(True)
        root.attributes("-topmost", True)
        try:
            root.wm_attributes("-transparentcolor", _KEY)
        except tk.TclError:
            pass  # outros SOs: fica um quadrado com fundo escuro

        pos = _load_pos()
        if pos is None:
            pos = (root.winfo_screenwidth() - _SIZE - 48, root.winfo_screenheight() - _HEIGHT - 140)
        self._x, self._y = pos
        root.geometry(f"{_SIZE}x{_HEIGHT}+{self._x}+{self._y}")

    def _build_canvas(self) -> None:
        self.canvas = tk.Canvas(self.root, width=_SIZE, height=_HEIGHT, bg=_KEY, highlightthickness=0, bd=0)
        self.canvas.pack()
        self.canvas.configure(cursor="hand2")

        c = self.canvas
        # sombra
        c.create_oval(_CX - _RADIUS + 1, _CY - _RADIUS + 3, _CX + _RADIUS + 1, _CY + _RADIUS + 3,
                      fill="#000000", outline="", stipple="gray50", tags=("shadow",))
        # circulo principal
        self.circle = c.create_oval(_CX - _RADIUS, _CY - _RADIUS, _CX + _RADIUS, _CY + _RADIUS,
                                    fill=_PALETTE[IDLE][0], outline=_PALETTE[IDLE][2], width=2, tags=("circle",))

        # icone do microfone (capsula + arco + haste + base)
        icon = "#ffffff"
        self._icon_items = [
            c.create_oval(_CX - 7, _CY - 18, _CX + 7, _CY - 4, fill=icon, outline="", tags=("icon",)),
            c.create_rectangle(_CX - 7, _CY - 11, _CX + 7, _CY + 4, fill=icon, outline="", tags=("icon",)),
            c.create_oval(_CX - 7, _CY - 2, _CX + 7, _CY + 12, fill=icon, outline="", tags=("icon",)),
            c.create_arc(_CX - 13, _CY - 8, _CX + 13, _CY + 16, start=180, extent=180, style="arc",
                         outline=icon, width=3, tags=("icon",)),
            c.create_line(_CX, _CY + 16, _CX, _CY + 22, fill=icon, width=3, tags=("icon",)),
            c.create_line(_CX - 6, _CY + 22, _CX + 6, _CY + 22, fill=icon, width=3, tags=("icon",)),
        ]

        # pilula de legenda (escondida quando ocioso; largura acompanha o texto)
        self._pill_items = [
            c.create_oval(0, 0, 0, 0, fill="#111827", outline="", tags=("pill",)),
            c.create_oval(0, 0, 0, 0, fill="#111827", outline="", tags=("pill",)),
            c.create_rectangle(0, 0, 0, 0, fill="#111827", outline="", tags=("pill",)),
        ]
        self.caption = c.create_text(_CX, (_PILL_TOP + _PILL_BOTTOM) // 2, text="", fill="#ffffff",
                                     font=("Segoe UI", 8, "bold"), tags=("pill",))
        self._set_caption("")

    def _bind_events(self) -> None:
        c = self.canvas
        c.bind("<ButtonPress-1>", self._on_press)
        c.bind("<B1-Motion>", self._on_drag)
        c.bind("<ButtonRelease-1>", self._on_release)
        c.bind("<Button-3>", self._on_menu)
        c.bind("<Enter>", self._on_enter)
        c.bind("<Leave>", self._on_leave)

    # ------------------------------------------------------------------ visual
    def _display_state(self) -> str:
        if time.monotonic() < self._flash_until:
            return ERROR
        return self._state

    # ------------------------------------------------------------------ eventos
    def _on_enter(self, _event: Any = None) -> None:
        self._hover = True
        self._draw()

    def _on_leave(self, _event: Any = None) -> None:
        self._hover = False
        self._draw()

    def _on_press(self, event: Any) -> None:
        self._dragging = True
        self._moved = False
        self._press = (event.x_root, event.y_root, self._x, self._y)

    def _on_drag(self, event: Any) -> None:
        if not self._dragging or self._press is None:
            return
        px, py, wx, wy = self._press
        dx, dy = event.x_root - px, event.y_root - py
        if not self._moved and abs(dx) + abs(dy) < 5:
            return
        self._moved = True
        self._x = wx + dx
        self._y = wy + dy
        self.root.geometry(f"{_SIZE}x{_HEIGHT}+{self._x}+{self._y}")

    def _on_release(self, _event: Any = None) -> None:
        if not self._dragging:
            return
        self._dragging = False
        self._press = None
        if self._moved:
            _save_pos(self._x, self._y)
            return
        self.trigger()

    def _on_menu(self, event: Any) -> None:
        menu = tk.Menu(self.root, tearoff=0)
        menu.add_command(label="Gravar / parar", command=self.trigger)
        menu.add_command(label="Abrir config.json", command=self._open_config)
        menu.add_separator()
        menu.add_command(label="Sair do widget", command=self.quit)
        try:
            menu.tk_popup(event.x_root, event.y_root)
        finally:
            menu.grab_release()

    def _open_config(self) -> None:
        path = config_path()
        try:
            os.startfile(str(path))  # type: ignore[attr-defined]
        except Exception:
            try:
                import subprocess

                subprocess.Popen(["notepad", str(path)])
            except Exception:
                pass

    # ------------------------------------------------------------------ acoes
    def trigger(self) -> None:
        """Clique no widget: grava/para e depois cola via Ctrl+V."""
        self.dictation.toggle(restore_hwnd=self.tracker.last)

    def quit(self) -> None:
        self.tracker.stop()
        _save_pos(self._x, self._y)
        try:
            self.root.destroy()
        except tk.TclError:
            pass

    # ------------------------------------------------------------------ loops
    def _poll_focus(self) -> None:
        self.tracker.poll()
        self.root.after(150, self._poll_focus)

    def _set_incoming(self, state: str) -> None:
        """Chamado pelo Dictation (de qualquer thread)."""
        self._incoming = state

    def _sync(self) -> None:
        state = self._incoming
        if state == ERROR:
            self._flash_until = time.monotonic() + _FLASH_S
            self._incoming = self._state
        elif state in (LISTENING, TRANSCRIBING, IDLE):
            self._state = state
        if self._display_state() != self._last_drawn or self._hover != self._last_hover:
            self._draw()
        self.root.after(50, self._sync)

    def _set_caption(self, text: str) -> None:
        items = [*self._pill_items, self.caption]
        if not text:
            for item in items:
                self.canvas.itemconfigure(item, state="hidden")
            return
        self.canvas.itemconfigure(self.caption, text=text, state="normal")
        bbox = self.canvas.bbox(self.caption)
        if bbox is None:
            return
        radius = (_PILL_BOTTOM - _PILL_TOP) / 2
        half = min(_SIZE / 2 - 2, max(radius, (bbox[2] - bbox[0]) / 2 + 9))
        left, right = _CX - half, _CX + half
        oval_left, oval_right, rect = self._pill_items
        self.canvas.coords(oval_left, left, _PILL_TOP, left + 2 * radius, _PILL_BOTTOM)
        self.canvas.coords(oval_right, right - 2 * radius, _PILL_TOP, right, _PILL_BOTTOM)
        self.canvas.coords(rect, left + radius, _PILL_TOP, right - radius, _PILL_BOTTOM)
        for item in self._pill_items:
            self.canvas.itemconfigure(item, state="normal")
            self.canvas.tag_raise(item, self.caption)
        self.canvas.tag_raise(self.caption)

    def _draw(self) -> None:
        state = self._display_state()
        self._last_drawn = state
        self._last_hover = self._hover
        fill, icon, outline, pill = _PALETTE[state]
        if state == IDLE and self._hover:
            fill, outline = "#3b82f6", "#1d4ed8"
        self.canvas.itemconfigure(self.circle, fill=fill, outline=outline)
        for item in self._icon_items:
            self.canvas.itemconfigure(item, fill=icon)
        caption = _CAPTIONS.get(state, "")
        if caption:
            for item in self._pill_items:
                self.canvas.itemconfigure(item, fill=pill)
        self._set_caption(caption)


def run_widget(dictation: Dictation, cfg: dict[str, Any]) -> int:
    """Abre o widget e bloqueia ate o usuario escolher 'Sair do widget'."""
    try:
        root = tk.Tk()
    except tk.TclError as exc:
        log(f"Tkinter indisponivel ({exc}); o widget precisa do Tk instalado com o Python.")
        return 2

    widget = VozCodeWidget(root, dictation, cfg)
    dictation.on_state = widget._set_incoming
    widget._draw()
    if focus.IS_WINDOWS:
        widget.tracker.start()
    log("Widget aberto: clique para gravar, arraste para mover, botao direito para mais opcoes.")
    root.protocol("WM_DELETE_WINDOW", widget.quit)
    try:
        root.mainloop()
    except KeyboardInterrupt:
        widget.quit()
    return 0
