# public static final any

bilibili: str = "https://space.bilibili.com/1649414414"

MIN_SIZE: int = 1
MAX_SIZE: int = 64

i_suffix: str = "mcfunction"
o_suffix: str = "mcstructure"

i_file_types: list[tuple[str, str]] = [("Minecraft函数文件", f"*.{i_suffix}"), ("文本文件", "*.txt")]
o_file_types: list[tuple[str, str]] = [("Minecraft结构文件", f"*.{o_suffix}")]

jsonError: tuple[type[Exception], ...] = (KeyError, TypeError, IndexError)

WORLD_HEIGHT: int = 384
STRUCTURE_VERSION: int = 17959425  # 18168865
NAMESPACE: str = "minecraft"

command_block: str = NAMESPACE + ":command_block"
chain_command_block: str = NAMESPACE + ":chain_command_block"
repeating_command_block: str = NAMESPACE + ":repeating_command_block"

command_block_type_map: str = "ICR"
command_block_conditional_mode_map: str = "FT"
command_block_auto_map: str = "RA"


def get_command_block_type_fmt(name: str) -> str:
    try:
        return command_block_type_map[{
            command_block: 0,
            chain_command_block: 1,
            repeating_command_block: 2}[name]]
    except jsonError:
        return "-"
