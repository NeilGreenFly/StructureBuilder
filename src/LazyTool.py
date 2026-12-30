import datetime
import math
import time


class ColorBoard:
    r"""
    colors
    - ``ROYGBIV`` : list[str]
    - ``data`` : list[str]
    """
    rainbow: list[str] = ["red", "orange", "yellow", "lime", "green", "cyan",
                          "light_blue", "blue", "purple", "magenta", "pink"]  # ROYGBIV
    data: list[str] = ["white", "orange", "magenta", "light_blue", "yellow", "lime", "pink", "gray",
                       "light_gray", "cyan", "purple", "blue", "brown", "green", "red", "black"]


def bytes_size_fmt(size: int) -> str:
    b: int = min(int(math.log(size, 1024)), 4)
    return f"{size / (1024 ** b):.2f} {['B', 'KB', 'MB', 'GB', 'TB'][b]} ({size:,} 字节)"


def time_fmt() -> str:
    return time.strftime('%H:%M:%S', time.localtime(time.time()))


def date_time_fmt() -> str:
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def time_now() -> str:
    return f"{['凌晨', '早上', '上午', '中午', '下午', '傍晚', '晚上', '午夜'][(24 + time.localtime(time.time()).tm_hour - 2) % 24 // 3]}"
