# -*- coding: utf-8 -*-
"""练习 2：看清"当前工作目录"。

所有相对路径都从 getcwd() 显示的这个位置出发。
"""
import os
import sys

print("当前工作目录 :", os.getcwd())
print("Python 解释器:", sys.executable)
print("提示：相对路径都从上面的'当前工作目录'出发。")
