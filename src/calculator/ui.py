"""Tkinter-based sleek dark UI for the calculator."""

import tkinter as tk
from tkinter import font
from typing import Callable, Optional

from .engine import CalculationError, CalculatorEngine
from .history import HistoryManager

# Modern Color Palette
BG_COLOR = "#1e1f29"
DISPLAY_BG = "#282a36"
BTN_NUM_BG = "#343746"
BTN_NUM_ACTIVE = "#44475a"
BTN_OP_BG = "#bd93f9"
BTN_OP_ACTIVE = "#caa9fa"
BTN_SPEC_BG = "#44475a"
BTN_SPEC_ACTIVE = "#6272a4"
BTN_EQ_BG = "#50fa7b"
BTN_EQ_ACTIVE = "#69ff94"
TEXT_PRIMARY = "#f8f8f2"
TEXT_MUTED = "#6272a4"
TEXT_DARK = "#21222c"


class CalculatorUI(tk.Tk):
    """Main application window for the Calculator."""

    def __init__(self, engine: Optional[CalculatorEngine] = None, history: Optional[HistoryManager] = None) -> None:
        super().__init__()
        self.title("Calculator")
        self.geometry("360x540")
        self.minsize(340, 500)
        self.configure(bg=BG_COLOR)

        self.engine = engine or CalculatorEngine()
        self.history = history or HistoryManager()

        self.expression: str = ""
        self._history_open: bool = False

        self._setup_styles()
        self._build_widgets()
        self._bind_keys()

    def _setup_styles(self) -> None:
        self.font_display = font.Font(family="Helvetica", size=24, weight="bold")
        self.font_sub = font.Font(family="Helvetica", size=12)
        self.font_btn = font.Font(family="Helvetica", size=13, weight="bold")

    def _build_widgets(self) -> None:
        # Top Display Area
        display_frame = tk.Frame(self, bg=DISPLAY_BG, padx=16, pady=12)
        display_frame.pack(fill=tk.X, padx=12, pady=(12, 6))

        self.sub_label = tk.Label(
            display_frame,
            text="",
            anchor="e",
            bg=DISPLAY_BG,
            fg=TEXT_MUTED,
            font=self.font_sub,
        )
        self.sub_label.pack(fill=tk.X)

        self.main_entry = tk.Entry(
            display_frame,
            font=self.font_display,
            bg=DISPLAY_BG,
            fg=TEXT_PRIMARY,
            bd=0,
            justify="right",
            insertbackground=TEXT_PRIMARY,
        )
        self.main_entry.insert(0, "0")
        self.main_entry.pack(fill=tk.X, pady=(4, 0))

        # Middle Control Toolbar (History & Memory Indicators)
        tool_frame = tk.Frame(self, bg=BG_COLOR, padx=12)
        tool_frame.pack(fill=tk.X, pady=4)

        self.mem_label = tk.Label(tool_frame, text="M: 0", bg=BG_COLOR, fg=TEXT_MUTED, font=self.font_sub)
        self.mem_label.pack(side=tk.LEFT)

        self.btn_history = tk.Button(
            tool_frame,
            text="🕒 History",
            command=self._toggle_history,
            bg=BG_COLOR,
            fg=BTN_OP_BG,
            bd=0,
            font=self.font_sub,
            activebackground=BG_COLOR,
            activeforeground=TEXT_PRIMARY,
            cursor="hand2",
        )
        self.btn_history.pack(side=tk.RIGHT)

        # History Popup Drawer
        self.history_frame = tk.Frame(self, bg=DISPLAY_BG, padx=8, pady=8)
        self.history_listbox = tk.Listbox(
            self.history_frame,
            bg=DISPLAY_BG,
            fg=TEXT_PRIMARY,
            selectbackground=BTN_SPEC_BG,
            font=self.font_sub,
            bd=0,
            highlightthickness=0,
        )
        self.history_listbox.pack(fill=tk.BOTH, expand=True)
        self.history_listbox.bind("<Double-Button-1>", self._on_history_select)

        # Keypad Grid
        self.grid_frame = tk.Frame(self, bg=BG_COLOR, padx=12, pady=8)
        self.grid_frame.pack(fill=tk.BOTH, expand=True)

        for c in range(4):
            self.grid_frame.columnconfigure(c, weight=1)
        for r in range(6):
            self.grid_frame.rowconfigure(r, weight=1)

        buttons = [
            ("MC", 0, 0, self._mem_clear, BTN_SPEC_BG, BTN_SPEC_ACTIVE, TEXT_PRIMARY),
            ("MR", 0, 1, self._mem_recall, BTN_SPEC_BG, BTN_SPEC_ACTIVE, TEXT_PRIMARY),
            ("M+", 0, 2, self._mem_add, BTN_SPEC_BG, BTN_SPEC_ACTIVE, TEXT_PRIMARY),
            ("C",  0, 3, self._clear_all, BTN_OP_BG, BTN_OP_ACTIVE, TEXT_DARK),
            ("(",  1, 0, lambda: self._append("("), BTN_SPEC_BG, BTN_SPEC_ACTIVE, TEXT_PRIMARY),
            (")",  1, 1, lambda: self._append(")"), BTN_SPEC_BG, BTN_SPEC_ACTIVE, TEXT_PRIMARY),
            ("^",  1, 2, lambda: self._append("^"), BTN_SPEC_BG, BTN_SPEC_ACTIVE, TEXT_PRIMARY),
            ("÷",  1, 3, lambda: self._append("÷"), BTN_OP_BG, BTN_OP_ACTIVE, TEXT_DARK),
            ("7",  2, 0, lambda: self._append("7"), BTN_NUM_BG, BTN_NUM_ACTIVE, TEXT_PRIMARY),
            ("8",  2, 1, lambda: self._append("8"), BTN_NUM_BG, BTN_NUM_ACTIVE, TEXT_PRIMARY),
            ("9",  2, 2, lambda: self._append("9"), BTN_NUM_BG, BTN_NUM_ACTIVE, TEXT_PRIMARY),
            ("×",  2, 3, lambda: self._append("×"), BTN_OP_BG, BTN_OP_ACTIVE, TEXT_DARK),
            ("4",  3, 0, lambda: self._append("4"), BTN_NUM_BG, BTN_NUM_ACTIVE, TEXT_PRIMARY),
            ("5",  3, 1, lambda: self._append("5"), BTN_NUM_BG, BTN_NUM_ACTIVE, TEXT_PRIMARY),
            ("6",  3, 2, lambda: self._append("6"), BTN_NUM_BG, BTN_NUM_ACTIVE, TEXT_PRIMARY),
            ("-",  3, 3, lambda: self._append("-"), BTN_OP_BG, BTN_OP_ACTIVE, TEXT_DARK),
            ("1",  4, 0, lambda: self._append("1"), BTN_NUM_BG, BTN_NUM_ACTIVE, TEXT_PRIMARY),
            ("2",  4, 1, lambda: self._append("2"), BTN_NUM_BG, BTN_NUM_ACTIVE, TEXT_PRIMARY),
            ("3",  4, 2, lambda: self._append("3"), BTN_NUM_BG, BTN_NUM_ACTIVE, TEXT_PRIMARY),
            ("+",  4, 3, lambda: self._append("+"), BTN_OP_BG, BTN_OP_ACTIVE, TEXT_DARK),
            ("⌫", 5, 0, self._backspace, BTN_SPEC_BG, BTN_SPEC_ACTIVE, TEXT_PRIMARY),
            ("0",  5, 1, lambda: self._append("0"), BTN_NUM_BG, BTN_NUM_ACTIVE, TEXT_PRIMARY),
            (".",  5, 2, lambda: self._append("."), BTN_NUM_BG, BTN_NUM_ACTIVE, TEXT_PRIMARY),
            ("=",  5, 3, self._calculate, BTN_EQ_BG, BTN_EQ_ACTIVE, TEXT_DARK),
        ]

        for text, row, col, cmd, bg, abg, fg in buttons:
            btn = tk.Button(
                self.grid_frame,
                text=text,
                command=cmd,
                font=self.font_btn,
                bg=bg,
                fg=fg,
                activebackground=abg,
                activeforeground=fg,
                bd=0,
                relief=tk.FLAT,
                cursor="hand2",
            )
            btn.grid(row=row, column=col, sticky="nsew", padx=3, pady=3)

    def _bind_keys(self) -> None:
        self.bind("<Return>", lambda _: self._calculate())
        self.bind("<Escape>", lambda _: self._clear_all())
        self.bind("<BackSpace>", lambda _: self._backspace())
        for ch in "0123456789+-*/.^()":
            self.bind(ch, lambda e, char=ch: self._append(char.replace("*", "×").replace("/", "÷")))

    def _append(self, value: str) -> None:
        curr = self.main_entry.get()
        if curr == "0" and value not in (".", "+", "-", "×", "÷", "^"):
            self.main_entry.delete(0, tk.END)
            self.main_entry.insert(tk.END, value)
        else:
            self.main_entry.insert(tk.END, value)

    def _clear_all(self) -> None:
        self.main_entry.delete(0, tk.END)
        self.main_entry.insert(0, "0")
        self.sub_label.config(text="")

    def _backspace(self) -> None:
        text = self.main_entry.get()
        if len(text) > 1:
            self.main_entry.delete(len(text) - 1, tk.END)
        else:
            self.main_entry.delete(0, tk.END)
            self.main_entry.insert(0, "0")

    def _calculate(self) -> None:
        raw = self.main_entry.get().strip()
        if not raw:
            return
        try:
            result = self.engine.evaluate(raw)
            self.sub_label.config(text=f"{raw} =")
            self.main_entry.delete(0, tk.END)
            self.main_entry.insert(0, str(result))
            self.history.add(raw, str(result))
            self._refresh_history_listbox()
        except CalculationError as err:
            self.sub_label.config(text="Error")
            self.main_entry.delete(0, tk.END)
            self.main_entry.insert(0, str(err))

    def _mem_clear(self) -> None:
        self.engine.memory_clear()
        self.mem_label.config(text="M: 0")

    def _mem_recall(self) -> None:
        self.main_entry.delete(0, tk.END)
        self.main_entry.insert(0, str(self.engine.memory_recall()))

    def _mem_add(self) -> None:
        try:
            val = float(self.main_entry.get())
            self.engine.memory_add(val)
            self.mem_label.config(text=f"M: {self.engine.memory}")
        except ValueError:
            pass

    def _toggle_history(self) -> None:
        if self._history_open:
            self.history_frame.pack_forget()
            self.grid_frame.pack(fill=tk.BOTH, expand=True)
            self._history_open = False
            self.btn_history.config(text="🕒 History")
        else:
            self.grid_frame.pack_forget()
            self._refresh_history_listbox()
            self.history_frame.pack(fill=tk.BOTH, expand=True, padx=12, pady=8)
            self._history_open = True
            self.btn_history.config(text="⬅ Back")

    def _refresh_history_listbox(self) -> None:
        self.history_listbox.delete(0, tk.END)
        entries = self.history.get_all()
        if not entries:
            self.history_listbox.insert(tk.END, "No history available")
            return
        for item in entries:
            self.history_listbox.insert(tk.END, f"{item.expression} = {item.result}")

    def _on_history_select(self, event: tk.Event) -> None:
        sel = self.history_listbox.curselection()
        if not sel:
            return
        text = self.history_listbox.get(sel[0])
        if "=" in text:
            _, res = text.split("=", 1)
            self.main_entry.delete(0, tk.END)
            self.main_entry.insert(0, res.strip())
            self._toggle_history()
