import pathlib
from tkinter import BooleanVar
from typing import Callable

from nbtlib import *
from nbtlib import Compound

import LazyTool
from Vars import *

log_info: Callable[[str], None]
can_build: Callable[[], bool]
get_structure_path: Callable[[], pathlib.Path]
get_save_path: Callable[[], pathlib.Path]
config_1: BooleanVar
config_2: BooleanVar
config_3: BooleanVar
lock_run: Callable[[], None]
unlock_run: Callable[[], None]


def is_head(name: str) -> bool:
    return name == command_block or name == repeating_command_block


rotation_map: list[list[int]] = [
    [0, -1, 0],
    [0, 1, 0],
    [0, 0, -1],
    [0, 0, 1],
    [-1, 0, 0],
    [1, 0, 0],
]


def move(size: list[int], curr: int, rotation: int) -> int:
    size_x, size_y, size_z = size
    dx, dy, dz = rotation_map[rotation]
    s = size_y * size_z
    x = dx + curr // s
    y = dy + curr % s // size_z
    z = dz + curr % size_z
    if 0 <= x <= size_x and 0 <= y <= size_y and 0 <= z <= size_z:
        return x * s + y * size_z + z
    return -1


def unpack() -> Compound | None:
    if not can_build():
        log_info("无效的路径或名称")
        return None

    lock_run()

    log_info("正在准备生成...")
    structure: File = File.load(get_structure_path(), False, "little")
    structure_world_origin: list[int] | None = None
    try:
        structure_world_origin = structure["structure_world_origin"]
    except jsonError:
        log_info("[W] 无效的结构坐标")
    try:
        structure_size: List[Int] = structure["size"]
        structure: Compound = structure["structure"]
        block_indices: List[Int] = structure["block_indices"][0]
        block_palette: List[Compound] = structure["palette"]["default"]["block_palette"]
        block_position_data: Compound = structure["palette"]["default"]["block_position_data"]
    except jsonError:
        log_info("[W] 无效的结构坐标")
        unlock_run()
        return None

    def get_palette(entity_idx: int) -> Compound:
        return block_palette[block_indices[entity_idx]]

    # e 方块实体索引
    # i 方块池索引
    seq: list[int] = [e for e, i in enumerate(block_indices) if is_head(block_palette[i]["name"])]
    with open(get_save_path(), "w", encoding="utf-8") as function:
        function.write(f"# >> {LazyTool.date_time_fmt()}\n")
        if structure_world_origin:
            ox, oy, oz = structure_world_origin
            function.write(f"# structure_world_origin: [{int(ox)}, {int(oy)}, {int(oz)}]\n\n")
        if config_1.get():
            function.write("# I--  脉冲\n")
            function.write("# C--  链\n")
            function.write("# R--  循环\n")
            function.write("# -F-  无条件\n")
            function.write("# -T-  有条件\n")
            function.write("# --R  红石控制\n")
            function.write("# --A  保持开启\n")
            function.write("# eg: CFA  链 无条件 保持开启\n\n")
        for block in seq:
            function.write(f"# Start >>>\n")
            read = set()
            entity = block
            while entity != -1 and entity not in read:
                rotation: int = get_palette(entity)["states"]["facing_direction"]
                block_entity_data: Compound = block_position_data[str(entity)]["block_entity_data"]
                command: str = str(block_entity_data["Command"]).strip()

                if config_2.get():
                    try:
                        x: Int = block_entity_data["x"]
                        y: Int = block_entity_data["y"]
                        z: Int = block_entity_data["z"]
                        function.write("# ")
                        if structure_world_origin:
                            ox, oy, oz = structure_world_origin
                            function.write(f"[{ox + x}, {oy + y}, {oz + z}] ")
                        function.write(f"[~{int(x)}, ~{int(y)}, ~{int(z)}]")
                        function.write("\n")
                    except jsonError:
                        pass

                if config_3.get():
                    try:
                        type_fmt: str = get_command_block_type_fmt(get_palette(entity)["name"])
                        conditional: str = command_block_conditional_mode_map[block_entity_data["conditionalMode"]]
                        auto: str = command_block_auto_map[block_entity_data["auto"]]
                        function.write(f"# {type_fmt}{conditional}{auto}\n")
                    except jsonError:
                        pass

                if custom_name := block_entity_data.get("CustomName"):
                    function.write(f"# {custom_name}\n")
                function.write((command or "# /") + "\n\n")

                read.add(entity)
                entity = move(structure_size, entity, rotation)
                if get_palette(entity)["name"] != chain_command_block:
                    break

    log_info("生成结束")
    unlock_run()
    return structure


def main():
    global get_save_path, get_structure_path
    get_save_path = lambda: pathlib.Path("D:/D-Desktop/Documents/Minecraft/MCstructure/a测试/build/say_.mcfunction")
    get_structure_path = lambda: "D:/D-Desktop/Documents/Minecraft/MCstructure/a测试/build/say.mcstructure"
    unpack()


if __name__ == '__main__':
    main()
