# 命令行入门教材：Windows Terminal + PowerShell

> 边读边敲。每节末尾有「试一试」，配套练习文件在 `E:\Dsk\PowerShell入门\练习`。

---

## 0. 开始前：先分清三个词

| 词 | 是什么 | 类比 |
|---|---|---|
| **Windows Terminal** | 一个"窗口程序"，负责显示文字、开多标签页、换配色。它自己不懂任何命令 | 电视机 |
| **PowerShell** | 真正读取你输入、执行命令的程序，运行在终端窗口里 | 电视节目 |
| **命令行（CLI）** | 你敲命令、它回文字的交互方式 | 看电视的方式 |

Windows 自带两个 Shell：**CMD**（老的，1970 年代风格）和 **PowerShell**（新的，2016+）。你以后敲的命令都是说给 PowerShell 听的。

> **试一试**：打开 Windows Terminal，敲 `Get-Location` 回车。看到一行路径就说明一切正常。左上角下拉箭头 `∨` 可以看到/切换配置文件（PowerShell、CMD…）。

---

## 1. 路径：最重要的概念

### 1.1 什么是路径

路径 = 文件在磁盘上的**地址**。你的 Python 解释器就住在：

```
C:\Users\a\AppData\Local\Programs\Python\Python313\python.exe
```

- 盘符开头（`C:\`、`E:\`），分隔符是 `\`
- Windows 不区分大小写：`README.TXT` 和 `readme.txt` 是同一个文件
- 含空格的路径要加引号：`"C:\Program Files"`

### 1.2 绝对路径 vs 相对路径

- **绝对路径**：从盘符写起的完整地址，如 `E:\Dsk\PowerShell入门\练习\hello.py`
- **相对路径**：从"当前目录"写起。**你现在站在哪，决定相对路径指向谁。**

| 写法 | 含义 |
|---|---|
| `hello.py` | 当前目录下的文件 |
| `数据\词表.txt` | 当前目录下 `数据` 子文件夹里的文件 |
| `..\教材` | 上一级目录里的 `教材` 文件夹 |
| `.` | 当前目录本身 |
| `..` | 上一级目录 |

"当前目录"就是命令行此刻**站的位置**。**新手 90% 的"文件找不到"，都是因为站错了地方。** 随时用 `pwd` 检查。

### 1.3 切换目录：cd

```powershell
cd E:\Dsk\PowerShell入门\练习   # 绝对路径，一步到位
cd 数据                          # 进入当前目录下的子目录
cd ..                            # 回到上一级
cd \                             # 回到当前盘的根目录
cd ~                             # 回到用户主目录（C:\Users\a）
```

和 CMD 的重要区别：**PowerShell 的 cd 会连盘符一起切换**；在 CMD 里 `cd E:\xxx` 只改记录不真正过去，还得再敲一次 `E:`。所以用 PowerShell 省心。

> **试一试**：`cd E:\` → `pwd` → `cd Users\a` → `cd ~` → `cd E:\Dsk\PowerShell入门\练习`。
> **Tab 键是最好朋友**：输入 `cd Pow` 再按 Tab，自动补全成 `cd .\PowerShell入门\`——又快又防拼错。

---

## 2. 看目录：ls、pwd 和好朋友们

PowerShell 命令的真名是"动词-名词"（如 `Get-ChildItem`），但都配了短别名。CMD 的老命令在 PowerShell 里也大多能用。

| 你想做的事 | PowerShell 完整名 | 常用别名 | CMD 对应 |
|---|---|---|---|
| 我在哪 | `Get-Location` | `pwd` | `cd`（不带参数） |
| 看目录内容 | `Get-ChildItem` | `ls`、`dir` | `dir` |
| 切换目录 | `Set-Location` | `cd` | `cd` |
| 新建文件夹 | `New-Item -ItemType Directory` | `mkdir` | `md` |
| 新建空文件 | `New-Item a.txt` | `ni a.txt` | — |
| 复制 | `Copy-Item` | `cp` | `copy` |
| 移动 / 改名 | `Move-Item` | `mv` | `move` / `ren` |
| 删除 | `Remove-Item` | `rm`、`del` | `del` / `rd` |
| 清屏 | `Clear-Host` | `cls` | `cls` |
| 看文件内容 | `Get-Content a.txt` | `cat`、`type` | `type` |

`ls` 的进阶玩法：

```powershell
ls                 # 当前目录的内容
ls *.py            # 只要 .py 文件（* 是通配符）
ls 数据            # 只看 数据 子目录
ls -Recurse        # 连子目录一起翻出来
ls -Force          # 连隐藏文件一起显示
ls | Sort-Object Length -Descending   # 按文件大小排序
```

PowerShell 与 CMD 的本质区别：PowerShell 的 `ls` 返回的是**对象**（每个文件自带 Length、LastWriteTime 等属性），所以能直接 `Sort-Object Length`；CMD 只能吐纯文本。竖线 `|` 叫**管道**，把左边的输出喂给右边的命令。

> **试一试**：在练习目录里依次敲上面 6 条 `ls` 命令，观察差别。

---

## 3. 运行 .py 脚本

### 3.1 基本姿势

```powershell
cd E:\Dsk\PowerShell入门\练习    # 第一步：站到脚本旁边
python hello.py                  # 第二步：运行
python hello.py 小明             # 带参数：空格隔开
```

### 3.2 原理：谁去找谁

1. 你敲 `python`，PowerShell 去 **PATH 环境变量**登记的文件夹里挨个找 `python.exe`，找到就启动；
2. Python 收到 `hello.py` 这个**相对路径**，按**当前工作目录**解释——你 cd 到哪，它就去哪找文件。

所以两种正确姿势：
- 先 `cd` 到脚本目录再运行（推荐，学习期就用这个）；
- 或写全路径 `python E:\Dsk\PowerShell入门\练习\hello.py`（注意：脚本内部读数据文件仍以"当前目录"为准）。

### 3.3 交互模式（当计算器用）

直接敲 `python` 回车，出现 `>>>` 提示符，可以即时算东西，`exit()` 退出：

```python
>>> 2 ** 10
1024
>>> exit()
```

### 3.4 常见报错急救表

| 报错 | 原因 | 解法 |
|---|---|---|
| `'python' 不是内部或外部命令…` | 没装 Python 或没进 PATH | 重装勾选 "Add python.exe to PATH" |
| `can't open file 'hello.py'` | 站错目录 | `pwd` 看看在哪，`cd` 过去 |
| 脚本内 `FileNotFoundError` | 脚本里写的相对路径找不到 | 先 `cd` 到脚本所在目录再运行 |
| 中文乱码 | 老式控制台用 GBK 编码 | 用 Windows Terminal；或敲 `chcp 65001` |
| pip 装了包仍 `No module named xxx` | 装到了另一个 Python 里 | 用 `python -m pip` 保证装进同一个 Python |

> **试一试**：运行 `python where_am_i.py`，再故意站到别处运行 `python read_file.py` 看报错，然后 cd 回去运行成功。

---

## 4. pip：给 Python 安装第三方包

### 4.1 你机器上的特殊情况（已替你实测）

你的 Python 是 3.13.2（`C:\Users\a\AppData\Local\Programs\Python\Python313`），pip 24.3.1 **已经随 Python 装好了**，但单独敲 `pip` 会报"无法识别"——因为它没进 PATH。**最稳的写法永远是把它当模块调：**

```powershell
python -m pip install 包名
```

`python -m pip` 保证用的就是当前这个 python 的 pip，永远不会"装到别的 Python 里"。

### 4.2 常用命令

| 作用 | 命令 |
|---|---|
| 安装包 | `python -m pip install rich` |
| 查看已装包 | `python -m pip list` |
| 看某个包详情 | `python -m pip show rich` |
| 升级 pip 自身 | `python -m pip install --upgrade pip` |
| 卸载 | `python -m pip uninstall rich` |

### 4.3 下载源：官方源 vs 国内镜像（本机实测结论）

**你这台机器实测（2026-11-13）：官方源 pypi.org 直连完全正常；清华镜像反而连不上（403 / 连接中断）。** 所以先直接用官方源：

```powershell
python -m pip install rich
```

如果哪天官方源很慢或超时，再加 `-i` 换国内镜像试试（哪个能用，因网络环境而异，实测为准）：

```powershell
python -m pip install rich -i https://pypi.tuna.tsinghua.edu.cn/simple
```

想永久换源（写进配置，以后不用每次加 `-i`）：

```powershell
python -m pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple
```

### 4.4 装完怎么用

装完后在脚本里 `import 包名` 就能用。配套练习里的 `pip_demo.py` 会用 `rich` 库在终端画一张彩色表格。

> 进阶预告：不同项目要用不同版本的包会打架，正规做法是给每个项目建独立"虚拟环境"（venv）。学到 Python 官方教程第 12 章时再说。

> **试一试**：`python -m pip list` → 装 rich → 运行 `python pip_demo.py`。

---

## 5. PowerShell 自己的脚本（.ps1）——和你机器上的一个坑

PowerShell 脚本后缀是 `.ps1`。**你的机器执行策略是 Restricted**（Windows 默认），直接 `.\xx.ps1` 会被拒："**在此系统上禁止运行脚本**"。三种应对：

1. 临时放行跑一次：`powershell -ExecutionPolicy Bypass -File xx.ps1`
2. 只放开自己这个账号（推荐）：`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`——自己写的脚本随便跑，网上下载的必须有签名。想改回去：`Set-ExecutionPolicy -Scope CurrentUser Restricted`
3. 学习阶段不当脚本用，直接把命令敲进终端就好。

注意：**执行策略只管 .ps1，和 Python 完全无关**——今天碰到的这个坑是因为本机 automation 想运行 .ps1，不是 Python 的问题。

---

## 6. Windows Terminal 顺手技巧

| 快捷键 | 作用 |
|---|---|
| `Ctrl + Shift + T` | 新建标签页 |
| `Ctrl + Tab` / `Ctrl + Shift + Tab` | 切换标签页 |
| `Ctrl + Shift + C` / `Ctrl + Shift + V` | 复制 / 粘贴（注意多了 Shift） |
| `Ctrl + 鼠标滚轮` | 缩放字号 |
| `Ctrl + Shift + P` | 命令面板（终端的全功能搜索框） |
| `Ctrl + ,` | 打开设置（换配色方案、字体、默认 Shell） |

终端内小技巧：`↑` `↓` 翻历史命令；`F7` 弹出历史列表；输入时按 `Tab` 补全文件名。

---

## 7. 学习资源（链接已逐一验证可访问）

**教材 / 文档**
- 微软官方中文图文课《PowerShell 101》：https://learn.microsoft.com/zh-cn/powershell/scripting/learn/ps101/00-introduction
- Windows Terminal 官方文档（中文）：https://learn.microsoft.com/zh-cn/windows/terminal/
- Python 官方中文教程（第 2 章讲命令行运行 Python）：https://docs.python.org/zh-cn/3/tutorial/
- Python 教程第 12 章「虚拟环境和包」（进阶 venv）：https://docs.python.org/zh-cn/3/tutorial/venv.html
- pip 官方文档：https://pip.pypa.io/

**视频**
- B 站按关键词搜索，挑播放量高、时间近的看：https://search.bilibili.com/all?keyword=PowerShell%E5%85%A5%E9%97%A8%E6%95%99%E7%A8%8B
- 搜"Windows Terminal 教程"、"Python 入门 第一集 命令行"同样有效
- 微软官方也有一批英文视频课：https://learn.microsoft.com/zh-cn/shows/browse?terms=powershell

---

## 8. 速查卡（可打印）

```
我在哪          pwd            看内容          ls / ls *.py / ls 数据
去哪里          cd 目录        连子目录        ls -Recurse
回上一级        cd ..          回主目录        cd ~
新建目录        mkdir 名字     清屏            cls
跑脚本          python x.py    带参数          python x.py 参数1 参数2
装包            python -m pip install 包
看已装          python -m pip list      卸载    python -m pip uninstall 包
翻历史          ↑ / F7         补全            Tab         中断程序    Ctrl + C
```

---

*配套文件：`02-动手练习清单.md`（照着做就行）、`练习\`（全部练习脚本）。*
