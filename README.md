# <img src="assets/icon.png" width="32"> StructureBuilder

一个基于 Python 的图形化function文件转structure文件构建工具

- 📌[nbtlib](https://github.com/vberlier/nbtlib)
- 📌[nbtlib PyPI](https://pypi.org/project/nbtlib/)
- 📌[PyInstaller](https://github.com/pyinstaller/pyinstaller)
- Subscribe to [NeilGreenFly](https://space.bilibili.com/1649414414) !

## 环境要求

- Python 3.10+
- 第三方依赖: `nbtlib`, `pyinstaller`(用于构建可执行文件, 非必要)

## 依赖安装

```bash
pip install nbtlib
pip install pyinstaller # 用于构建可执行文件, 非必要
```

## 构建运行

### 直接运行源码

```bash
python src/StructureBuilder.py
```

### 打包为可执行文件 (Windows)

构建前需要[安装依赖 pyinstaller](#依赖安装)

```bat
build.bat
```

执行后在 `dist/StructureBuilder.exe` 生成单文件可执行程序

> [!WARNING]
> **注意**
>
> 如果您的 function 文件存在嵌套函数调用，那么这个工具可能帮不了你，我们已经确定嵌套函数调用在通常情况下是不能直接展开的，除非额外为此实现模拟函数调用。
> 
> 目前反向读取指令仅支持读取版本1的结构文件，暂不支持读取版本2的结构文件.
