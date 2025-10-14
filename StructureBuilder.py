# region NeilGreenFly
import math
import time
import pathlib
import tkinter as tk
from tkinter import ttk, filedialog
import webbrowser
from nbtlib import *
import vistaStyle

MIN, MAX = 1, 64
r""" ``MIN`` and ``MAX`` """
WORLDHEIGHT = 384
r""" The height of your world """

# region :: base classes
class ColorBoard:
    r"""
    颜色板，包含彩虹色和常用颜色列表
    """
    rainbow:list[str] = ["red", "orange", "yellow", "lime", "green", "cyan", "light_blue", "blue", "purple", "magenta", "pink"] # ROYGBIV
    data:list[str] = ["white", "orange", "magenta", "light_blue", "yellow", "lime", "pink", "gray", "light_gray", "cyan", "purple", "blue", "brown", "green", "red", "black"]

class RootChildren:
    # 获取所有子控件的工具类
    def __init__(self, root:ttk.Frame):
        self.root = root
        self.root_childrens:list[ttk.Frame] = []
        self.childrenGet(self.root)
    def childrenGet(self, parent):
        self.root_childrens.append(parent)
        this_childrens = parent.winfo_children()
        if this_childrens :
            self.root_childrens += this_childrens
            for parent in this_childrens :
                self.childrenGet(parent)

class MultiFrameStack:
    r"""
    多组合框架基类，便于复杂布局
    """
    def __init__(self, frame):
        self.frame = ttk.Frame(frame)
        self.initSet()
        self.config()
        self.layout()
    def initSet(self):
        r"""
        初始化方法，子类可重写
        """
    def config(self):
        r"""
        配置方法，子类可重写
        """
    def layout(self):
        self.frame.pack(fill=tk.X)

class BaseFrame:
    r"""
    基础Labelframe类，带标题边框
    """
    def __init__(self, frame, title="Frame", **kwargs):
        self.frame = ttk.Labelframe(frame, text=title, padding=5)
        self.__dict__.update(kwargs)
        self.initSet()
        self.config()
        self.layout()
    def initSet(self):
        r"""
        初始化方法，子类可重写
        """
    def config(self):
        r"""
        配置方法，子类可重写
        """
    def layout(self):
        self.frame.pack(fill=tk.X)

class FrameStack(BaseFrame):
    r"""
    文本边框栈，适合分区
    """
    def __init__(self, frame, title="Frame", **kwargs):
        super().__init__(frame, title, **kwargs)
    def layout(self):
        self.frame.pack(fill=tk.X, padx=10, pady=2)

class Template:
    r""" 模板类，存储命令和模板数据 """
    def __init__(self, command, temps:dict):
        self.command = command
        self.temps = temps

# region PathFrame
class PathFrame(FrameStack):
    # 路径选择区
    class Items:
        # 单项：标签+输入框+按钮
        def __init__(self, frame, label, button="选择"):
            self.label = ttk.Label(frame, text=label)
            self.entry = ttk.Entry(frame)
            self.button = ttk.Button(frame, width=8, text=button, style="Border.TButton")
            self.path = tk.StringVar()
            self.config()
        def config(self):
            self.entry.config(textvariable=self.path)
        def path_set(self, path):
            if path:
                self.path.set(path)
        def levitating(self):
            # 按钮悬浮效果（未实际用到）
            self.x = self.button.winfo_x()
            self.y = self.button.winfo_y()
            self.button.grid_forget()
            self.button.place(x=self.x, y=self.y)
    def __init__(self, frame, title="文件选择"):
        super().__init__(frame, title)
    def initSet(self):
        # 三个路径项：读取、写入、名称
        self.read = self.Items(self.frame, "function文件路径")
        self.write = self.Items(self.frame, "结构文件保存路径")
        self.name = self.Items(self.frame, "保存文件名称", "默认")
    def config(self):
        # 配置按钮事件
        filetypes=[
            ("Minecraft函数文件", "*.mcfunction"),
            ("文本文件", "*.txt")
        ]
        self.read.button.config(command=lambda: self.read.path_set(filedialog.askopenfilename(filetypes=filetypes)))
        self.write.button.config(command=lambda: self.write.path_set(filedialog.askdirectory()))
        self.name.button.config(command=lambda: self.name.path_set(pathlib.Path(self.read.path.get()).stem))
    def layout(self):
        super().layout()
        for row, item in enumerate([self.read, self.write, self.name]):
            item.label.grid(row=row, column=0, sticky=tk.E)
            item.entry.grid(row=row, column=1)
            item.button.grid(row=row, column=2)
        ttk.Label(self.frame, text="> 以function的名字作为结构名(不需要后缀名)").grid(row=2, column=3)

# region SizeTemplateFrame
class SizeTemplateFrame(BaseFrame):
    # 常用尺寸模板按钮区
    def __init__(self, frame, title="常用尺寸模板", **temps):
        super().__init__(frame, title, **temps)
    def initSet(self):
        self.columns = 4
        self.tempCount = 0
        self.addTemp(self.temps)
    def addTemp(self, temps:dict):
        # 添加模板按钮
        for text, size in temps.items():
            ttk.Button(self.frame, text=text, command=lambda size=size: self.command(size[0], size[1]), width=5).grid(row=self.tempCount//self.columns,column=self.tempCount%self.columns)
            self.tempCount += 1
    def layout(self):
        pass

# region SizeFrame
class SizeFrame(BaseFrame):
    # 尺寸配置区
    class Items:
        # 单项：标签+滑块+微调框
        def __init__(self, frame, label):
            self.label = ttk.Label(frame, text=label)
            self.scale = ttk.Scale(frame, from_=MIN, to=MAX, orient="horizontal", length=160, command=lambda e: self.option.set(int(max(MIN, (self.scale.get()+4)//8*8)if self.shift else self.scale.get())))
            self.spinbox = ttk.Spinbox(frame, from_=MIN, to=MAX, width=3)
            self.option = tk.IntVar()
            self.optionLast = 16
            self.shift = False
            self.config()
        def config(self):
            self.option.set(16)
            self.scale.config(variable=self.option)
            self.spinbox.config(textvariable=self.option)
            self.scale.bind("<ButtonPress-3>", lambda e: self.statu(True))
            self.scale.bind("<ButtonRelease-3>", lambda e: self.statu(False))
            self.spinbox.bind("<KeyPress>", self.on_validate)
            self.spinbox.bind("<KeyRelease>", self.refresh)
        def statu(self, get):
            # 右键按下时启用8的倍数对齐
            self.shift = get
        def on_validate(self, event:tk.Event):
            # 输入校验
            try :
                self.optionLast = self.option.get()
            except tk.TclError :
                self.spinbox.config(state=tk.DISABLED)
                self.option.set(MIN)
            if event.char.isalpha():
                return "break"
        def refresh(self, event:tk.Event):
            # 输入刷新
            self.spinbox.config(state=tk.NORMAL)
            if not self.spinbox.get().isdigit():
                self.option.set(self.optionLast)
            self.option.set(max(MIN, min(MAX, self.option.get())))
    def __init__(self, frame, title="尺寸配置"):
        super().__init__(frame, title)
    def initSet(self):
        self.x = self.Items(self.frame, "X")
        self.z = self.Items(self.frame, "Z")
        self.frame_sizeTemplate = SizeTemplateFrame(
            self.frame,
            command=self.sizeSet,
            temps={
                "x1": [1, 1],
                "x4": [4, 4],
                "x8": [8, 8],
                "x16": [16, 16]
            }
        )
    def sizeSet(self, x, z):
        # 设置尺寸
        self.x.option.set(x)
        self.z.option.set(z)
    def layout(self):
        for row, item in enumerate([self.x, self.z]):
            item.label.grid(row=row, column=0, sticky=tk.E)
            item.scale.grid(row=row, column=1)
            item.spinbox.grid(row=row, column=2, sticky=tk.W)
        self.frame.columnconfigure(0, weight=1)
        self.frame.columnconfigure(1, weight=0)
        self.frame.columnconfigure(2, weight=1)
        self.frame_sizeTemplate.frame.grid(row=9, column=0, columnspan=3)

# region CheckFrame
class CheckFrame(BaseFrame):
    # 结构配置区（勾选项）
    class Items:
        getAll:list["CheckFrame.Items"] = []
        def __init__(self, frame, checkbutton:list=["text", None, None]):
            checkbutton += [None]*2
            self.text_on = checkbutton[0]
            self.text_off = checkbutton[1] or self.text_on
            self.text_note = str()
            # self.text_note = checkbutton[2] or str()
            self.checkbutton = ttk.Checkbutton(frame)
            self.option = tk.BooleanVar()
            self.config()
            self.getAll.append(self)
        def config(self):
            self.option.set(True)
            self.checkbutton.config(text=f"{self.text_on if self.option.get() else self.text_off}{self.text_note}", variable=self.option)
            # self.checkbutton.config(text=f"{self.text_on if self.option.get() else self.text_off}{self.text_note}", command=lambda: self.check(self.option.get()), variable=self.option)
        def check(self, optionSet):
            self.option.set(optionSet)
            self.checkbutton.config(text=self.text_on if self.option.get() else self.text_off)
    def __init__(self, frame, title="结构配置"):
        super().__init__(frame, title)
    def initSet(self):
        # 添加各个勾选项
        self.selectAll = self.Items(self.frame, ["全选", "取消全选", "  > 取消后关闭所有设置"])
        self.default = self.Items(self.frame, ["完整结构文件", "精简结构文件", "  > 取消后转换为精简版"])
        self.head = self.Items(self.frame, ["首命令方块为循环类型", "首命令方块为脉冲类型", "  > 取消后切换为脉冲型"])
        self.update = self.Items(self.frame, ["敬请期待"])
        self.buttons = len(self.Items.getAll) - 1
        self.turnOn = sum([item.option.get() for idx, item in enumerate(self.Items.getAll) if idx])
    def config(self):
        # 配置勾选事件
        for idx, item in enumerate(self.Items.getAll):
            if idx: item.checkbutton.config(command=lambda item=item: self.check(item, item.option.get()))
        self.selectAll.checkbutton.config(command=lambda: self.select(self.selectAll.option.get()))
    def check(self, item:"CheckFrame.Items", optionSet):
        # 单项勾选
        item.check(optionSet)
        self.turnOn = sum([item.option.get() for idx, item in enumerate(self.Items.getAll) if idx])
        self.selectAll.check(self.buttons==self.turnOn)
    def select(self, optionSet):
        # 全选/全不选
        for item in self.Items.getAll:
            item.check(optionSet)
    def layout(self):
        for row, checkbutton in enumerate(self.frame.winfo_children()):
            checkbutton.grid(row=row, column=0, sticky=tk.W)

# region BoxFrame
class BoxFrame(BaseFrame):
    # 玻璃盒封装区
    def __init__(self, frame, title="玻璃盒封装"):
        super().__init__(frame, title)
    def initSet(self):
        self.label = ttk.Label(self.frame, text="玻璃盒颜色")
        self.colorSet = ttk.Combobox(self.frame, width=8, state="readonly", values=["未启用"]+ColorBoard.data)
        self.description = ttk.Label(self.frame, text="\n\n您可以选择启用此项来为\n您的结构添加一个玻璃盒")
    def config(self):
        self.colorSet.set(self.colorSet.cget("values")[0])
    def layout(self):
        self.label.grid(row=0, column=0, sticky=tk.E)
        self.colorSet.grid(row=0, column=1)
        self.description.grid(row=1, column=0, columnspan=2)

# region LogFrame
class LogFrame(FrameStack):
    # 日志与进度区
    def __init__(self, frame, title="运行"):
        super().__init__(frame, title)
    def initSet(self):
        self.button = ttk.Button(self.frame, text="开始生成", style="Border.TButton")
        self.log = tk.Text(self.frame, height=10, wrap="word", state="disabled")
        self.progressbar = ttk.Progressbar(self.frame, orient="horizontal", length=200, mode="determinate")
        self.label = ttk.Label(self.frame, text=">")
        self.scrollbar = ttk.Scrollbar(self.frame, orient="vertical", command=self.log.yview)
        self.log.configure(yscrollcommand=self.scrollbar.set)
        self.i = 0
    def layout(self):
        super().layout()
        self.scrollbar.pack(side="right", fill="y")
        self.button.pack()
        self.log.pack()
        self.progressbar.pack(fill=tk.X)
        self.label.pack(fill=tk.X)

# region ConfigFrame
class ConfigFrame(MultiFrameStack):
    # 配置区，包含尺寸、结构、玻璃盒
    def __init__(self, frame):
        super().__init__(frame)
    def initSet(self):
        self.frame_size = SizeFrame(self.frame)
        self.frame_check = CheckFrame(self.frame)
        self.frame_box = BoxFrame(self.frame)
    def layout(self):
        super().layout()
        for column, frame in enumerate(self.frame.winfo_children()):
            frame.grid(row=0, column=column, padx=10, pady=2, sticky="news")
        self.frame.columnconfigure(len(self.frame.winfo_children())-1, weight=1)

# region ChainFrame
class ChainFrame(MultiFrameStack):
    # 主功能区，包含路径、配置、日志
    def __init__(self, frame):
        super().__init__(frame)
    def initSet(self):
        self.frame_path = PathFrame(self.frame)
        self.frame_config = ConfigFrame(self.frame)
        self.frame_save = LogFrame(self.frame)
        self.logLine = 0
        self.history = []
        self.readme()
        self.log(f"{['凌晨', '早上', '上午', '中午', '下午', '傍晚', '晚上', '午夜'][(24+time.localtime(time.time()).tm_hour-2)%24//3]}好~")
        self.test()
    def config(self):
        self.frame_save.button.config(command=self.build)
    def timeGet(self) -> str :
        # 获取当前时间字符串
        return time.strftime('%H:%M:%S', time.localtime(time.time()))
    def log(self, msg:str):
        # 日志输出到文本框
        self.frame_save.log.configure(state="normal")
        self.frame_save.log.insert(tk.END, f"[{self.timeGet()}] {msg}\n")
        self.frame_save.log.configure(state="disabled")
        self.frame_save.log.see(tk.END)
        self.logLine += 1
    def readme(self):
        # 欢迎信息和订阅链接
        self.frame_save.log.configure(state="normal")
        self.frame_save.log.insert(tk.END, "欢迎使用指令函数结构转换器\nby NeilGreenFly\n\n如果可以, 您也可以订阅我们: Subscribe to NeilGreenFly !\n\n")
        self.frame_save.log.tag_add("subscribeLink", "4.16", "4.43")
        self.frame_save.log.tag_config("subscribeLink", foreground="blue", underline=True)
        self.frame_save.log.tag_bind("subscribeLink", "<Button-1>", lambda e: webbrowser.open_new("https://space.bilibili.com/1649414414?spm_id_from=333.1007.0.0"))
        self.frame_save.log.configure(state="disabled")
    def layout(self):
        self.frame.grid(row=0, column=0)
    # region build
    def build(self) -> bool :
        r"""- subscribe to [NeilGreenFly](https://space.bilibili.com/1649414414?spm_id_from=333.1007.0.0) !"""
        # 结构文件生成主逻辑
        self.log("-build")
        self.log("正在准备构建...")
        namespace = "minecraft"
        COMPABILITY_VERSION: Int = Int(17959425) # 18168865
        READ_PATH = pathlib.Path(self.frame_path.read.path.get())
        WRITE_PATH = pathlib.Path(self.frame_path.write.path.get())/ f"{self.frame_path.name.path.get()}.mcstructure"
        if not (self.frame_path.read.path.get() and self.frame_path.write.path.get() and self.frame_path.name.path.get()):
            self.log("无效的路径或名称")
            return False
        self.frame_save.button.config(state=tk.DISABLED)

        self.log("正在读取function文件...")
        with open(READ_PATH, "r", encoding="utf-8") as function:
            cmd = [command for command in function.readlines() if command.strip() and command[0]!="#"]
        self.log("正在适配结构尺寸...")
        length = len(cmd)
        sizeX = self.frame_config.frame_size.x.option.get()
        sizeZ = self.frame_config.frame_size.z.option.get()
        sizeY = math.ceil(length /(sizeX * sizeZ))
        sizeS = sizeX * sizeZ
        sizeV = sizeS * sizeY
        size = [sizeX, sizeY, sizeZ]
        color = self.frame_config.frame_box.colorSet.get()
        if not color in ColorBoard.data: color = ColorBoard.data[0]
        cmd += [None]*(sizeV - length)
        # 生成命令方块排列及朝向
        cmd = [[(lambda X, Z, YZ: (lambda x, y: (((1 if idx//YZ==(0 if y else X-1)else(4 if y else 5))if idx%Z==(Z-1 if x==y else 0)else(2 if x!=y else 3))if cmd[c] else -1)if idx else 6)(idx//YZ%2, idx%YZ//Z%2))(sizeX, sizeZ, sizeY*sizeZ), cmd[c]]for idx, c in enumerate([sizeZ*(sizeX-x-1 if y%2 else x)+sizeS*y+(sizeZ-z-1 if (x+y)%2 else z)for x in range(sizeX)for y in range(sizeY)for z in range(sizeZ)])]
        boxEnable = self.frame_config.frame_box.colorSet.current()
        boxX, boxY, boxZ = sizeX+2, sizeY+2, sizeZ+2
        box = [boxX, boxY, boxZ]
        if boxEnable:
            # 添加玻璃盒包裹
            cmd = [cmd[(x-1)*sizeY*sizeZ+(y-1)*sizeZ+(z-1)] if 0<x<boxX-1 and 0<y<boxY-1 and 0<z<boxZ-1 else [7 if 0<y<boxY-1 else(7 if 0<x<boxX-1 and y and 0<z<boxZ-1 else 8), None]
                for x in range(boxX)
                for y in range(boxY)
                for z in range(boxZ)
            ]
        self.log(f"结构尺寸 {sizeX}*{sizeY}*{sizeZ}, 总方块数量 {length}")
        if sizeY > WORLDHEIGHT :
            # 超高提示与推荐尺寸
            self.log(f"结构高度已超出高度上限({WORLDHEIGHT}), 请重新调整结构尺寸")
            if not length in self.history :
                self.history.append(length)
                sizeX, sizeZ = (lambda c: [math.floor(c), math.ceil(c)])(math.sqrt(length/WORLDHEIGHT))
                self.frame_config.frame_size.frame_sizeTemplate.addTemp({f"{sizeX}*{sizeZ}": [sizeX, sizeZ]})
                self.log(f"推荐使用尺寸 {sizeX}*{sizeZ}")
                self.log("新的推荐已添加至尺寸模板, 轻触按钮以配置尺寸")
            self.frame_save.button.config(state=tk.NORMAL)
            return False
        self.log(f"正在生成结构文件... 预计 {length/1000} s")
        # 生成nbt结构文件
        self.f = File(
            Compound(
                format_version = Int(1),
                size = List([Int(value) for value in (box if boxEnable else size)]),
                structure = Compound(
                    block_indices = List[List]([
                        List([Int(i[0]) for i in cmd]),
                        List([Int(-1)]*len(cmd))
                    ]),
                    entities = List(),
                    palette = Compound(
                        default = Compound(
                            block_palette = List[Compound]([
                                Compound(
                                    name = String(f"{namespace}:chain_command_block"),
                                    states = Compound(
                                        conditional_bit = Byte(0),
                                        facing_direction = Int(facing_direction)
                                    ),
                                    version = COMPABILITY_VERSION
                                ) for facing_direction in range(6)
                            ] + [
                                Compound(
                                    name = String(f"{namespace}:{'repeating_command_block' if self.frame_config.frame_check.head.option.get() else 'command_block'}"),
                                    states = Compound(
                                        conditional_bit = Byte(0),
                                        facing_direction = Int((1 if sizeX==1 else 5)if sizeZ==1 else 3)
                                    ),
                                    version = COMPABILITY_VERSION
                                )
                            ] + [
                                Compound(
                                    name = String(f"{namespace}:{color}_{block}"),
                                    states = Compound(),
                                    version = COMPABILITY_VERSION
                                ) for block in ["stained_glass", "concrete"]
                            ]),
                            block_position_data = Compound({
                                f"{i}": Compound(
                                    block_entity_data = Compound({
                                        "Command"           : String(f"{c[1]}"),
                                        "CustomName"        : String(f"idx : {i}\n{c[1]}"),
                                        # "CustomName"        : String(f"idx : {i}\n{CustomName[i]}"),
                                        "ExecuteOnFirstTick": Byte(0),
                                        "LPCommandMode"     : Int(0),
                                        "LPCondionalMode"   : Byte(0),
                                        "LPRedstoneMode"    : Byte(0),
                                        "LastExecution"     : Long(0),
                                        "LastOutput"        : String("commands.generic.syntax"),
                                        "LastOutputParams"  : List[String]([String()]*3),
                                        "SuccessCount"      : Int(0),
                                        "TickDelay"         : Int(0),
                                        "TrackOutput"       : Byte(1),
                                        "Version"           : Int(36),
                                        "auto"              : Byte(1 if (i-(boxY+1)*boxZ-1 if boxEnable else i) else 0),
                                        "conditionMet"      : Byte(0),
                                        "conditionalMode"   : Byte(0),
                                        "id"                : String("CommandBlock"),
                                        "isMovable"         : Byte(1),
                                        "powered"           : Byte(0),
                                        "x"                 : Int(0),
                                        "y"                 : Int(0),
                                        "z"                 : Int(0)
                                    }if self.frame_config.frame_check.default.option.get() else{
                                        "Command"           : String(f"{c[1]}"),
                                        # "CustomName"        : String(f"idx : {i}\n{cmd[i]}"),
                                        "ExecuteOnFirstTick": Byte(0),
                                        "LPCommandMode"     : Int(0),
                                        "LPCondionalMode"   : Byte(0),
                                        "LPRedstoneMode"    : Byte(0),
                                        "LastExecution"     : Long(0),
                                        "SuccessCount"      : Int(0),
                                        "TrackOutput"       : Byte(1),
                                        "Version"           : Int(36),
                                        "auto"              : Byte(1 if (i-(boxY+1)*boxZ-1 if boxEnable else i) else 0),
                                        "conditionMet"      : Byte(0),
                                        "conditionalMode"   : Byte(0),
                                        "id"                : String("CommandBlock"),
                                        "isMovable"         : Byte(1)
                                    })
                                ) for i, c in enumerate(cmd) if c[1]
                            })
                        )
                    )
                ),
                structure_world_origin = List[Int]([Int(0)]*3)
            ),
            gzipped=False,
            byteorder="little"
        )
        self.f.save(WRITE_PATH)
        self.log("Done")
        self.log((lambda size: (lambda B: f"{size/(1024**B):.2f} {['B', 'KB', 'MB', 'GB'][B]} ({size:,} 字节)")(int(math.log(size, 1024))))(pathlib.Path(WRITE_PATH).stat().st_size))
        self.frame_save.button.config(state=tk.NORMAL)
        return True

    def test(self):
        # 实时显示路径信息
        self.frame_save.label.config(text=f"{self.frame_path.read.path.get()}\n{self.frame_path.write.path.get()}\n{self.frame_path.name.path.get()}")
        self.frame.after(300, self.test)

# region TreeFrame
class TreeFrame(FrameStack):
    # 结构树展示区
    def __init__(self, frame, title="结构", **kwargs):
        super().__init__(frame, title, **kwargs)
    def initSet(self):
        self.tree = ttk.Treeview(self.frame, show="tree", height=22)
        self.treeRoot = self.tree.insert("", tk.END, text="📄.mcstructure", open=True)
        self.scrollbar = ttk.Scrollbar(self.frame, orient="vertical", command=self.tree.yview)
    def config(self):
        self.tree.configure(yscrollcommand=self.scrollbar.set)
        self.tree.column("#0", width=400)
    def add(self, root:str, json:dict):
        # 递归添加树节点
        root = root or self.treeRoot
        if isinstance(json, dict):
            for key, value in json.items():
                this = self.tree.insert(root, tk.END, text=f"{key}: {value}"if not isinstance(value, (dict, list))else key, open=True)
                if isinstance(value, dict):
                    self.add(this, value)
                elif isinstance(value, list):
                    for item in value:
                        if isinstance(item, Compound):
                            self.add(self.tree.insert(this, tk.END, text=r"{Compound}", open=True), item)
                        else:
                            self.add(this, item)
        elif isinstance(json, list):
            this = self.tree.insert(root, tk.END, text="[List]", open=False)
            for item in json:
                self.add(this, item)
        elif json != None:
            self.tree.insert(root, tk.END, text=json, open=True)
    def reset(self):
        # 清空树
        for i in self.tree.get_children(self.treeRoot):
            self.tree.delete(i)
    def layout(self):
        self.frame.grid(row=0, column=1, padx=10, pady=2, sticky="news")
        self.scrollbar.pack(fill=tk.Y,side=tk.RIGHT)
        self.tree.pack(fill=tk.BOTH, padx=10, pady=10)

# region MainFrame
class MainFrame(MultiFrameStack):
    # 主页面，包含主功能和结构树
    def __init__(self, frame):
        super().__init__(frame)
    def initSet(self):
        self.frame_chain = ChainFrame(self.frame)
        self.frame_tree = TreeFrame(self.frame)
    def config(self):
        self.frame_chain.frame_save.button.config(command=self.load)
    def load(self):
        # 生成并加载结构树
        if self.frame_chain.build():
            self.frame_tree.reset()
            self.frame_tree.add("", self.frame_chain.f)

class DefaultStyleFrame(FrameStack):
    # 默认主题选择区
    def __init__(self, frame, title="主题设置"):
        super().__init__(frame, title)
    def initSet(self):
        for style in ttk.Style().theme_names():
            ttk.Button(self.frame, text=style, command=lambda style=style: ttk.Style().theme_use(style)).pack()

class CustomStyleFrame(FrameStack):
    # 自定义主题区
    def __init__(self, frame, title="更多主题"):
        super().__init__(frame, title)
    def initSet(self):
        self.b = ttk.Button(self.frame, text="check", command=self.styleSet)
        self.b.pack()
        ttk.Style().theme_create("my_theme", parent="vista", settings=vistaStyle.new_style)
    def styleSet(self):
        # 应用自定义主题
        bg = "#202535"
        fg = "#bfffff"
        style = ttk.Style()
        style.theme_use("my_theme")
        for i in [
            "Notebook",
            "Frame",
            "Labelframe",
            "Label",
            "Entry",
            "Button",
            "Checkbutton",
            "Text",
            "Scrollbar",
            "Progressbar"
        ]:
            style.configure(f"T{i}", background=bg, foreground=fg) # focuscolor 暂时不知道是什么
            style.map(f"T{i}", background=[("active", "#2980b9"), ("pressed", "#21618c")])
    def layout(self):
        self.frame.pack(fill=tk.BOTH, padx=10, pady=2, expand=True)

# region StyleFrame
class StyleFrame(MultiFrameStack):
    # 主题设置页面
    def __init__(self, frame):
        super().__init__(frame)
    def initSet(self):
        self.frame_defaultStyle = DefaultStyleFrame(self.frame)
        self.frame_customStyle = CustomStyleFrame(self.frame)

# region debug
class DebugFrame(MultiFrameStack):
    # 调试页面
    def __init__(self, frame):
        super().__init__(frame)
    def initSet(self):
        self.frame_debug = FrameStack(self.frame, "debug")
        self.path = ttk.Entry(self.frame_debug.frame)
        self.input = ttk.Entry(self.frame_debug.frame)
        self.load = ttk.Button(self.frame_debug.frame, text="生成")
    def config(self):
        self.load.config(command=self.write)
    def write(self):
        # 生成测试function文件
        try :
            c = int(self.input.get())
        except :
            c = 1
        with open(r"D:/D-Desktop/Documents/Minecraft/MCstructure/a测试/build/say.mcfunction", "w") as f :
            f.write("\n".join([f"tellraw @a {{\"rawtext\":[{{\"text\":\"{i}\"}}]}}" for i in range(c)]))
    def layout(self):
        super().layout()
        self.input.pack(side="left")
        self.load.pack(side="left")

r"""
root: tk.Tk
    page0: ttk.Notebook
        frame_chain: ChainFrame(MultiFrameStack)
            frame_path: PathFrame(FrameStack)
                read: self.Items
                write: self.Items
                name: self.Items
            frame_config: ConfigFrame(MultiFrameStack)
                frame_size: SizeFrame(BaseFrame)
                    x: self.Items
                    z: self.Items
                    frame_sizeTemplate: SizeTemplateFrame(BaseFrame, Template)
                frame_check: CheckFrame(BaseFrame)
                    default: self.Items
                    update: self.Items
            frame_save: LogFrame(FrameStack)
                button: ttk.Button
                log: tk.Text
                progressbar: ttk.Progressbar
                label: ttk.Label
                scrollbar: ttk.Scrollbar
        frame_style: StyleFrame(MultiFrameStack)
            :: ttk.Button
"""

# region :: main
class StructureBuilder:
    r""" v 1.0 主窗口与页面管理 """
    def __init__(self, root):
        self.root = root
        self.page0 = ttk.Notebook(self.root)
        self.frame_main = MainFrame(self.page0)
        self.frame_style = StyleFrame(self.page0)
        self.frame_debug = DebugFrame(self.page0)
        self.notes = [
            "解决关于传参的问题 v",
            "按键检测 v",
            "自定义主题",
            "尝试按钮悬浮 未解决"
        ]
        self.note = ttk.Frame(self.page0)
        self.config()
    def config(self):
        # 主窗口配置
        self.root.title("就知道喵喵喵不许再喵了呜喵")
        self.root.resizable(False, False)
        self.root.bind("<Escape>", lambda event: self.root.destroy())
        text = ["build", "style", "debug", "update"]
        for t, frame in enumerate(self.page0.winfo_children()):
            self.page0.add(frame, text=text[t])
    def styleSet(self):
        # 全局主题设置
        bg = "#202535"
        fg = "#bfffff"
        for i in RootChildren(self.root).root_childrens:
            try :
                i.config(background=bg, foreground=fg)
            except :
                print(i)
    def layout(self):
        # 页面布局与主循环
        self.page0.pack()
        ttk.Label(self.note, text="...暂未解决的部分...").pack(fill=tk.X)
        for i, n in enumerate(self.notes):
            ttk.Label(self.note, text=f"{i+1}. {n}").pack(fill=tk.X)
        self.root.mainloop()


# region :: run
ui = StructureBuilder(tk.Tk())
ui.layout()

