# public static final any

bilibili: str = "https://space.bilibili.com/1649414414"

MIN_SIZE: int = 1
MAX_SIZE: int = 64

i_suffix: str = "mcfunction"
o_suffix: str = "mcstructure"

i_file_types: list[tuple[str, str]] = [("Minecraft函数文件", f"*.{i_suffix}"), ("文本文件", "*.txt")]
o_file_types: list[tuple[str, str]] = [("Minecraft结构文件", f"*.{o_suffix}")]

WORLD_HEIGHT: int = 384
STRUCTURE_VERSION: int = 17959425  # 18168865
NAMESPACE: str = "minecraft"
