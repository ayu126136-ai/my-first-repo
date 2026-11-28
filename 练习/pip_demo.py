# -*- coding: utf-8 -*-
"""练习 5：使用 pip 安装的第三方库 rich。

如果没装，会友好提示你先安装：
    python -m pip install rich -i https://pypi.tuna.tsinghua.edu.cn/simple
"""
try:
    from rich.console import Console
    from rich.table import Table
except ImportError:
    print("还没装 rich。请先运行：")
    print("    python -m pip install rich")
    print("（如果下载很慢，改用国内镜像：）")
    print("    python -m pip install rich -i https://pypi.tuna.tsinghua.edu.cn/simple")
    raise SystemExit(1)

console = Console()
table = Table(title="常用命令速查（由 pip 安装的 rich 库渲染）")
table.add_column("命令", style="cyan", no_wrap=True)
table.add_column("作用", style="white")
table.add_row("cd 目录", "切换目录")
table.add_row("ls", "列出文件")
table.add_row("pwd", "显示当前目录")
table.add_row("python x.py", "运行脚本")
table.add_row("python -m pip install 包", "安装第三方包")
console.print(table)
console.print("[green]恭喜！pip 安装的库已经能用了。[/green]")
