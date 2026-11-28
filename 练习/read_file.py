# -*- coding: utf-8 -*-
"""练习 3：相对路径读文件——站错地方就会失败。

故意用相对路径 数据/词表.txt：
你站的位置不对，它就找不到，并告诉你该去哪。
"""
from pathlib import Path

target = Path("数据") / "词表.txt"

try:
    lines = target.read_text(encoding="utf-8").splitlines()
except FileNotFoundError:
    print(f"找不到：{target}")
    print("你现在站在：", Path.cwd())
    print("解决办法：先 cd 到本脚本所在的'练习'文件夹，再运行我。")
else:
    print(f"成功读取 {target}，共 {len(lines)} 行：")
    for i, line in enumerate(lines, 1):
        print(f"  {i}. {line}")
