import math
import pathlib
from tkinter import StringVar, IntVar, BooleanVar
from tkinter.ttk import Combobox, Treeview
from typing import Callable

from nbtlib import *
from nbtlib import File, Compound

import LazyTool
from Vars import *

log_info: Callable[[str], None]
can_build: Callable[[], bool]
get_text: Callable[[], list[str]]
get_save_path: Callable[[], pathlib.Path]
size_x_getter: IntVar
size_z_getter: IntVar
config_1: BooleanVar
config_2: BooleanVar
color_getter: Combobox
add_size_tmp: Callable[[str, int, int], None]
lock_run: Callable[[], None]
unlock_run: Callable[[], None]
tree_view: Treeview
tree_root_key: str

size_history: list[int] = []


def init() -> None:
    global tree_root_key
    tree_root_key = tree_view.insert("", "end", text=f"📄.{o_suffix}", open=True)


def new_block_palette(name: str, **states) -> Compound:
    return Compound(
        version=Int(STRUCTURE_VERSION),
        name=String(f"{NAMESPACE}:{name}"),
        states=Compound(**states)
    )


def block_entity_data_json(complete: bool, frag: dict[str, Base]):
    return {
        **frag,
        "id": String("CommandBlock"),
        "TrackOutput": Byte(0),
        "Version": Int(36),
        "conditionalMode": Byte(0),
        **({
            "ExecuteOnFirstTick": Byte(0),
            "LPCommandMode": Int(0),
            "LPCondionalMode": Byte(0),
            "LPRedstoneMode": Byte(0),
            "LastExecution": Long(0),
            "SuccessCount": Int(0),
            "conditionMet": Byte(0),
            "LastOutput": String(),  # eg: "commands.generic.syntax"
            "LastOutputParams": List[String](),
            "TickDelay": Int(0),
            "powered": Byte(0),
            "x": Int(0),
            "y": Int(0),
            "z": Int(0)
        } if complete else {})
    }


def build() -> File | None:
    r"""- subscribe to [NeilGreenFly](https://space.bilibili.com/1649414414) !"""

    if not can_build():
        log_info("无效的路径或名称")
        return None

    lock_run()

    log_info("正在准备构建...")
    save_path = get_save_path()

    log_info(f"正在读取{i_suffix}文件...")
    cmd = get_text()

    log_info("正在适配结构尺寸...")
    length = len(cmd)
    size_x = size_x_getter.get()
    size_z = size_z_getter.get()
    size_y = math.ceil(length / (size_x * size_z))
    size_s = size_x * size_z
    size_v = size_s * size_y
    size = [size_x, size_y, size_z]
    color = color_getter.get()
    if not color in LazyTool.ColorBoard.data: color = LazyTool.ColorBoard.data[0]
    box_enable = color_getter.current()
    box_x, box_y, box_z = size_x + 2, size_y + 2, size_z + 2
    box = [box_x, box_y, box_z]

    # TODO 这部分逻辑维护难度较高暂时搁置
    cmd += [None] * (size_v - length)
    cmd = [[(lambda X, Z, YZ: (lambda x, y: (((1 if idx // YZ == (0 if y else X - 1) else (4 if y else 5)) if idx % Z == (Z - 1 if x == y else 0) else (2 if x != y else 3)) if cmd[c] else -1) if idx else 6)(idx // YZ % 2, idx % YZ // Z % 2))(size_x, size_z, size_y * size_z), cmd[c]] for idx, c in enumerate([size_z * (size_x - x - 1 if y % 2 else x) + size_s * y + (size_z - z - 1 if (x + y) % 2 else z) for x in range(size_x) for y in range(size_y) for z in range(size_z)])]

    if box_enable:
        cmd = [cmd[(x - 1) * size_y * size_z + (y - 1) * size_z + (z - 1)] if 0 < x < box_x - 1 and 0 < y < box_y - 1 and 0 < z < box_z - 1 else [7 if 0 < y < box_y - 1 else (7 if 0 < x < box_x - 1 and y and 0 < z < box_z - 1 else 8), None]
            for x in range(box_x)
            for y in range(box_y)
            for z in range(box_z)
        ]
    log_info(f"结构尺寸 {size_x}*{size_y}*{size_z}, 总方块数量 {length}")
    if size_y > WORLD_HEIGHT:
        log_info(f"结构高度已超出高度上限({WORLD_HEIGHT}), 请重新调整结构尺寸")
        if not length in size_history:
            size_history.append(length)
            size_x, size_z = (lambda c: [math.floor(c), math.ceil(c)])(math.sqrt(length / WORLD_HEIGHT))
            add_size_tmp(f"{size_x}*{size_z}", size_x, size_z)
            log_info(f"推荐使用尺寸 {size_x}*{size_z}")
            log_info("新的推荐已添加至尺寸模板, 轻触按钮以配置尺寸")
        unlock_run()
        return None

    log_info(f"正在生成结构文件... 预计 {length / 1000} s")
    complete = config_1.get()
    head = config_2.get()
    f = File(
        Compound(
            format_version=Int(1),
            size=List([Int(value) for value in (box if box_enable else size)]),
            structure=Compound(
                block_indices=List[List]([
                    List([Int(i[0]) for i in cmd]),
                    List([Int(-1)] * len(cmd))
                ]),
                entities=List(),
                palette=Compound(
                    default=Compound(
                        block_palette=List[Compound]([
                            new_block_palette("chain_command_block",
                                conditional_bit=Byte(0),
                                facing_direction=Int(facing_direction)
                            ) for facing_direction in range(6)
                        ] + [
                            new_block_palette("repeating_command_block" if head else "command_block",
                                conditional_bit=Byte(0),
                                facing_direction=Int((1 if size_x == 1 else 5) if size_z == 1 else 3))
                        ] + [
                            new_block_palette(f"{color}_{block}")
                            for block in ["stained_glass", "concrete"]
                        ]),
                        block_position_data=Compound({
                            str(i): Compound(
                                block_entity_data=Compound(
                                    block_entity_data_json(complete, {
                                        # "CustomName": String(f"idx: {i}\n{cmd[i]}"), # debug
                                        "Command": String(f"{c[1]}"),
                                        "auto": Byte(1 if (i - (box_y + 1) * box_z - 1 if box_enable else i) else 0),
                                    })
                                )
                            ) for i, c in enumerate(cmd) if c[1]
                        })
                    )
                )
            ),
            structure_world_origin=List[Int]([Int(0)] * 3)
        ),
        gzipped=False,
        byteorder="little"
    )
    f.save(save_path)
    log_info("生成结束: " + LazyTool.bytes_size_fmt(pathlib.Path(save_path).stat().st_size))
    unlock_run()
    return f


def tree_view_reset() -> None:
    tree_view.delete(*tree_view.get_children(tree_root_key))


def tree_view_add(root: str | None, json: dict) -> None:
    root = root or tree_root_key
    if isinstance(json, dict):
        for key, value in json.items():
            text = f"{key}: {value}" if not isinstance(value, (dict, list)) else key
            this = tree_view.insert(root, "end", text=text, open=True)
            if isinstance(value, dict):
                tree_view_add(this, value)
            elif isinstance(value, list):
                for item in value:
                    if isinstance(item, Compound):
                        tree_view_add(tree_view.insert(this, "end", text=r"{Compound}", open=True), item)
                    else:
                        tree_view_add(this, item)
    elif isinstance(json, list):
        this = tree_view.insert(root, "end", text=r"[List]", open=False)
        for item in json:
            tree_view_add(this, item)
    elif json is not None:
        tree_view.insert(root, "end", text=f"{json}", open=True)
