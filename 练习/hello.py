# -*- coding: utf-8 -*-
"""练习 1：运行脚本 + 命令行参数。

用法：
    python hello.py
    python hello.py 你的名字 其他参数...
"""
import sys

print("你好，命令行！")
print(f"Python 版本：{sys.version.split()[0]}")

if len(sys.argv) > 1:
    print(f"我收到了 {len(sys.argv) - 1} 个参数：{' '.join(sys.argv[1:])}")
else:
    print("（这次没带参数。试试：python hello.py 小明）")
