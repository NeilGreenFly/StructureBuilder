import webbrowser
from pathlib import Path
from tkinter import filedialog

import LazyTool
from Table import *

root = tkinter.Tk()
root.title("Structure Builder")
root.wm_minsize(200, 100)
root.resizable(False, False)
root.bind("<Escape>", lambda _: root.destroy())


def mainloop():
    root.mainloop()


##  ##  ##  ##
# region :: root_frame

main_frame = tkinter.Frame(root)
main_frame.grid(padx=5, pady=5, row=0, column=0)
tree_frame = tkinter.Frame(root)
tree_frame.grid(padx=(0, 5), pady=5, row=0, column=1)

##  ##  ##  ##
# region :: main_book

main_book = ttk.Notebook(main_frame)
main_book.grid(row=0, column=0)
main_book_page: list[tkinter.Frame] = []
for text in ("结构 -> 指令", "结构 <- 指令"):
    main_book.add(v := tkinter.Frame(main_book), text=text)
    main_book_page.append(v)

##  ##  ##  ##
# region :: file_frame

file_frame = ttk.Labelframe(main_book_page[0], text="文件选择")
file_frame.grid(padx=5, row=0, column=0, sticky=tkinter.NSEW, columnspan=3)
book = ttk.Notebook(file_frame)
book.pack(fill="both")

book.add(file_page := AutoGridTable(book), text="路径")
read_path: StringVar = entry_with_button(file_page, "function文件路径", "选择", command=lambda: read_path.set(filedialog.askopenfilename(filetypes=i_file_types)))
save_path: StringVar = entry_with_button(file_page, "结构文件保存路径", "选择", command=lambda: save_path.set(filedialog.askdirectory()))
save_name: StringVar = entry_with_button(file_page, "保存文件名称", "默认", command=lambda: save_name.set(Path(read_path.get()).stem))
file_page.inner_grid(3)
ttk.Label(file_page, foreground="gray", text="> 以function的名字作为结构名(不需要后缀名)").grid(row=2, column=3)

book.add(input_page := ttk.Frame(book), text="粘贴")

input_page_path_frame = AutoGridTable(input_page)
entry_with_button_by(input_page_path_frame, save_path, "结构文件保存路径", "选择", command=lambda: save_path.set(filedialog.askdirectory()))
entry_with_button_by(input_page_path_frame, save_name, "保存文件名称", "默认", command=lambda: save_name.set(Path(read_path.get()).stem))
input_page_path_frame.inner_grid(3).pack(side="left", fill="y")

input_page_input_frame = ttk.Frame(input_page)
input_page_input_frame.pack(side="left", fill="both")
input_text = tkinter.Text(input_page_input_frame, wrap="none", width=30, height=5)
scroll_h = ttk.Scrollbar(input_page_input_frame, orient="horizontal", command=input_text.xview)
scroll_v = ttk.Scrollbar(input_page_input_frame, orient="vertical", command=input_text.yview)
input_text.configure(xscrollcommand=scroll_h.set, yscrollcommand=scroll_v.set)

scroll_v.pack(side="right", fill="y")
input_text.pack(fill="both")
scroll_h.pack(fill="x")


def get_input_text() -> str:
    return input_text.get("1.0", "end-1c")


##  ##  ##  ##
# region :: size_frame

size_frame = AutoGridLabelTable(main_book_page[0], text="尺寸配置")
size_x: IntVar = scale_with_spinbox(size_frame, "X")
size_z: IntVar = scale_with_spinbox(size_frame, "Z")
size_frame.inner_grid(3).grid(padx=5, row=1, column=0, sticky=tkinter.NSEW)
size_x.set(16)
size_z.set(16)

##  ##  ##  ##
# region :: size_template_frame

size_template_frame: AutoGridLabelTable


def resize(x: int, z: int) -> None:
    size_x.set(x)
    size_z.set(z)


def _add_size_tmp(text: str, x: int, z: int) -> ttk.Button:
    return ttk.Button(size_template_frame, width=5, text=text, command=lambda: resize(x, z))


def add_size_tmp(text: str, x: int, z: int) -> None:
    pos = len(size_template_frame.winfo_children())
    _add_size_tmp(text, x, z).grid(row=(pos // 4), column=(pos % 4))


size_template_frame = AutoGridLabelTable(size_frame, text="常用尺寸模板")
_add_size_tmp("1x", 1, 1)
_add_size_tmp("4x", 4, 4)
_add_size_tmp("8x", 8, 8)
_add_size_tmp("16x", 16, 16)
size_template_frame.inner_grid(4).grid(row=2, column=0, sticky=tkinter.NSEW, columnspan=3, padx=5, pady=5)

##  ##  ##  ##
# region :: config_frame

config_frame = CheckGroupTable(main_book_page[0], text="结构配置")
config_1: BooleanVar = config_frame.add_button("完整结构文件")
config_2: BooleanVar = config_frame.add_button("循环类型命令方块起始")
config_frame.grid(padx=5, row=1, column=1, sticky=tkinter.NSEW)
config_frame.var_all.set(True)
config_frame.check_all()

##  ##  ##  ##
# region :: glass_frame

glass_frame = ttk.Labelframe(main_book_page[0], text="玻璃盒封装")
glass_frame.grid(padx=5, row=1, column=2, sticky=tkinter.NSEW)
ttk.Label(glass_frame, text="玻璃盒颜色").grid(row=0, column=0)
combo = ttk.Combobox(glass_frame, width=8, state="readonly", values=["未启用"] + LazyTool.ColorBoard.data)
combo.grid(row=0, column=1)
combo.set(combo.cget("values")[0])
ttk.Label(glass_frame, text="您可以选择启用此项来为\n您的结构添加一个玻璃盒").grid(row=1, column=0, columnspan=2, pady=(30, 0))

##  ##  ##  ##
# region :: file_frame_1

file_frame_1 = AutoGridLabelTable(main_book_page[1], text="文件选择")
read_path_1: StringVar = entry_with_button(file_frame_1, "structure文件路径", "选择", command=lambda: read_path_1.set(filedialog.askopenfilename(filetypes=o_file_types)))
save_path_1: StringVar = entry_with_button(file_frame_1, "指令文件保存路径", "选择", command=lambda: save_path_1.set(filedialog.askdirectory()))
save_name_1: StringVar = entry_with_button(file_frame_1, "保存文件名称", "默认", command=lambda: save_name_1.set(Path(read_path_1.get()).stem))
file_frame_1.inner_grid(3).grid(padx=5, row=0, column=0, sticky=tkinter.NSEW)

##  ##  ##  ##
# region :: config_frame_1

config_frame_1 = CheckGroupTable(main_book_page[1], text="结构配置")
config_1_list: list[BooleanVar] = [config_frame_1.add_button(text) for text in ("顶部类型指引", "坐标", "类型")]
config_frame_1.grid(padx=5, row=1, column=0, sticky=tkinter.NSEW)
config_frame_1.var_all.set(True)
config_frame_1.check_all()

##  ##  ##  ##
# region :: log_frame

log_frame = ttk.Labelframe(main_frame, text="日志")
log_frame.grid(padx=5, row=1, column=0, sticky=tkinter.NSEW)
run_button = ttk.Button(log_frame, text="开始生成")
log_text = tkinter.Text(log_frame, height=10, wrap="word", state="disabled")
progress_bar = ttk.Progressbar(log_frame, orient="horizontal", length=200, mode="determinate")
log_scroll_bar = ttk.Scrollbar(log_frame, orient="vertical", command=log_text.yview)

log_text.configure(yscrollcommand=log_scroll_bar.set)
log_scroll_bar.pack(side="right", fill="y")
run_button.pack(pady=5)
log_text.pack(fill="x")
progress_bar.pack(fill="x") # TODO 暂时没用


def lock_run():
    run_button.config(state=tkinter.DISABLED)


def unlock_run():
    run_button.config(state=tkinter.NORMAL)


def log_info(msg: str) -> None:
    log_text.configure(state="normal")
    log_text.insert(tkinter.END, f"[{LazyTool.time_fmt()}] {msg}\n")
    log_text.configure(state="disabled")
    log_text.see(tkinter.END)


##  ##  ##  ##
# region :: tree_view

tree_view = ttk.Treeview(tree_frame, show="tree", height=22)
tree_scroll_bar = ttk.Scrollbar(tree_frame, orient="vertical", command=tree_view.yview)

tree_view.column("#0", width=400)
tree_view.configure(yscrollcommand=tree_scroll_bar.set)
tree_view.pack(side="left", fill="both", padx=10, pady=10)
tree_scroll_bar.pack(side="left", fill="y")

## END      ##
# region :: run


def get_save_path() -> Path:
    return Path(save_path.get()) / f"{save_name.get()}.{o_suffix}"


def can_build() -> bool:
    return (save_path.get() and save_name.get()) and ((read_path.get(), get_input_text())[book.index("current")])


def get_command_list(lines: list[str]) -> list[str]:
    return [command for line in lines if (command := line.strip()) and command[0] != "#"]


def get_text() -> list[str]:
    index = book.index("current")
    if index == 0:
        with open(Path(read_path.get()), "r", encoding="utf-8") as function:
            return get_command_list(function.readlines())
    else:
        return get_command_list(get_input_text().splitlines())


# 1


def can_build_1() -> bool:
    return bool(read_path_1.get() and save_path_1.get() and save_name_1.get())


def get_structure_path() -> Path:
    return Path(read_path_1.get())


def get_save_path_1() -> Path:
    return Path(save_path_1.get()) / f"{save_name_1.get()}.{i_suffix}"


# /1


def debug_msg() -> None:
    log_info(read_path.get())
    log_info(save_path.get())
    log_info(save_name.get())
    log_info(f"{size_x.get()} x {size_z.get()}")


# for debug
# run_button.config(command=debug_msg)


def readme():
    log_text.configure(state="normal")
    log_text.insert(tkinter.END, "欢迎使用指令函数结构转换器\nby NeilGreenFly\n\n如果可以, 您也可以订阅我们: Subscribe to NeilGreenFly !\n\n")
    log_text.tag_add("subscribeLink", "4.16", "4.43")
    log_text.tag_config("subscribeLink", foreground="blue", underline=True)
    log_text.tag_bind("subscribeLink", "<Button-1>", lambda e: webbrowser.open_new(bilibili))
    log_text.configure(state="disabled")


readme()
log_info(f"{LazyTool.time_now()}好~")
