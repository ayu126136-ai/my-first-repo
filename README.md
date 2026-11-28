# my-first-repo · 我的命令行学习之旅

我的第一个 GitHub 仓库，收录 **Windows Terminal / PowerShell 阶段（阶段 0）** 的完整学习成果。

## 这是什么

- `01-教材-命令行与PowerShell基础.md` —— 路径、cd、ls、运行脚本、pip 入门教材
- `02-动手练习清单.md` —— E0～E10 打卡式练习
- `03-阶段复习-自测题.md` —— 复习提纲 + 10 道自测题
- `练习/` —— 5 个配套 Python 小脚本（含故意设计来演示"站错目录就报错"的示例）

## 怎么运行

需要 Windows + Python 3.13+（开发环境：Windows Terminal + PowerShell）：

```powershell
cd 练习
python hello.py 你的名字          # 脚本 + 命令行参数
python where_am_i.py             # 查看"当前工作目录"概念
python read_file.py              # 相对路径练习（站错目录会友好报错）
python -m pip install rich       # 第三方包
python pip_demo.py               # rich 渲染彩色表格
```

## 示例输出

```
$ python hello.py 小明 2026
你好，命令行！
Python 版本：3.13.2
我收到了 2 个参数：小明 2026
```

---

*阶段 1 里程碑「把自己的小脚本推上 GitHub」✅ 2026-11-28。下一步：clone 并跑通一个开源项目。*
