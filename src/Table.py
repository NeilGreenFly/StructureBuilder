import tkinter
from tkinter import ttk, StringVar, IntVar, BooleanVar
from typing import Callable, Any

from Vars import *


# X: Literal["x"] = cast(Literal["x"], tkinter.X)
# Y: Literal["y"] = cast(Literal["y"], tkinter.Y)


class AutoGridInterface(ttk.Widget):

    def inner_grid(self, row_size: int = 1, **kw) -> "AutoGridInterface":
        for i, child in enumerate(self.winfo_children()):
            child.grid(row=(i // row_size), column=(i % row_size), **kw)
        return self


class AutoGridTable(AutoGridInterface, ttk.Frame): ...


class AutoGridLabelTable(AutoGridInterface, ttk.Labelframe): ...


class CheckGroupTable(ttk.Labelframe):

    def __init__(self, master=None, **kw):
        super().__init__(master, **kw)
        self.group: list[BooleanVar] = []
        self.var_all: BooleanVar | None = None
        self.button_all: ttk.Checkbutton | None = None
        self._add_the_all("全选")

    def check(self):
        states: list[bool] = [v.get() for v in self.group]
        self.var_all.set(len(self.group) == len([0 for v in self.group if v.get()]))
        if all(states):
            self.var_all.set(True)
            self.button_all.state(["!alternate"])
        else:
            self.var_all.set(False)
            self.button_all.state(["alternate" if any(states) else "!alternate"])

    def check_all(self):
        var = self.var_all.get()
        for v in self.group:
            v.set(var)

    def _add_button(self, text: str) -> tuple[BooleanVar, ttk.Checkbutton]:
        var = BooleanVar()
        button = ttk.Checkbutton(self, text=text, variable=var)
        button.pack(anchor="w")
        return var, button

    def _add_the_all(self, text: str) -> None:
        pack = self._add_button(text)
        pack[1].config(command=self.check_all)
        self.var_all, self.button_all = pack[:2]

    def add_button(self, text: str) -> BooleanVar:
        pack = self._add_button(text)
        pack[1].config(command=self.check)
        self.group.append(pack[0])
        return pack[0]


def entry_with_button_by(parent: AutoGridInterface, var: StringVar, text: str, button_text: str = "open", *, command: Callable[[], Any] = None) -> StringVar:
    ttk.Label(parent, text=text).grid(sticky=tkinter.E)
    ttk.Entry(parent, textvariable=var)
    ttk.Button(parent, width=8, text=button_text, command=command)


def entry_with_button(parent: AutoGridInterface, text: str, button_text: str = "open", *, command: Callable[[], Any] = None) -> StringVar:
    var = StringVar()
    entry_with_button_by(parent, var, text, button_text, command=command)
    return var


def scale_with_spinbox(parent: AutoGridLabelTable, text: str) -> IntVar:
    var = IntVar()
    shift = BooleanVar()

    ttk.Label(parent, text=text).grid(sticky=tkinter.E)
    scale = ttk.Scale(parent, from_=MIN_SIZE, to=MAX_SIZE, orient="horizontal", length=160, variable=var)
    ttk.Spinbox(parent, from_=MIN_SIZE, to=MAX_SIZE, width=3, textvariable=var)

    scale.config(command=lambda _: var.set(int(min(MAX_SIZE, max(MIN_SIZE, int(scale.get() + 4) // 8 * 8)) if shift.get() else scale.get())))
    scale.bind("<ButtonPress-3>", lambda e: shift.set(True))
    scale.bind("<ButtonRelease-3>", lambda e: shift.set(False))

    def check(*_):
        try:
            var.get()
        except tkinter.TclError:
            var.set(MIN_SIZE)

    var.trace_add("write", check)

    return var
