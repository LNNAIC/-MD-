# MD 文件日期筛选器

一个简洁的 Windows 桌面工具，用于在多个文件夹中递归扫描 `.md` 文件，并按**创建日期**或**修改日期**进行筛选。

## ✨ 功能特点

- **多文件夹扫描** — 支持最多 3 个文件夹路径，可单独勾选启用
- **日期筛选** — 按创建日期（Birth）或修改日期（Modify）匹配 `.md` 文件
- **内置日历** — 提供日历弹窗，点击即可选择日期
- **递归扫描** — 自动遍历所有子目录，无需手动展开
- **结果可复制** — 扫描结果展示在文本区域中，可直接选中复制
- **配置记忆** — 自动保存文件夹路径和勾选状态，下次打开无需重新设置
- **独立 EXE** — 已打包为单文件 `.exe`，无需安装 Python 即可运行

## 🖼️ 界面预览

![screenshot](readme_image/show_case.png)

## 📦 快速开始

### 方式一：直接运行 EXE（推荐）

从 [Releases](https://github.com/LNNAIC/MD_File_Date_Filter/releases) 页面下载最新版 EXE，双击运行即可。

### 方式二：从源码运行

**环境要求：**
- Python 3.10+
- PySide6

```bash
pip install pyside6
python md_date_filter.py
```

## 🔧 使用方法

1. 在三个输入框中填入（或通过「选择文件夹」按钮选择）要扫描的文件夹路径
2. 勾选需要扫描的文件夹前面的复选框
3. 通过日期输入框或日历按钮选择筛选日期
4. 点击「✓ 确定」按钮开始扫描
5. 扫描结果会显示在下方文本区域中，包含文件路径和匹配的时间戳

## 🛠️ 从源码构建

如果你想自行打包为 EXE：

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name "MD文件日期筛选器" md_date_filter.py
```

构建产物位于 `dist/` 目录。

## 📄 配置文件

程序会自动在 `Documents/md_date_filter_config.json` 保存配置，包括：
- 每个文件夹的路径
- 每个文件夹的勾选状态

## 🗂️ 项目结构

```
MD_get_local_file_info/
├── md_date_filter.py        # 主程序源码
├── note.md                  # 开发备忘
├── dist/
│   └── MD文件日期筛选器v1.exe  # 打包后的可执行文件
├── build/                   # PyInstaller 构建中间文件
└── README.md
```

## 💡 使用例子：写工作日记

每天工作结束后，用本工具快速找出今天创建/修改的所有 `.md` 文件，结合 LLM 自动生成工作日记。

### 操作流程

**1. 打开工具** → 勾选你的工作目录（如 `C:\work\project_1`），日期设为今天，点击「✓ 确定」

**2. 软件输出示例：**

```
找到 12 个文件（Birth 或 Modify = 2026-08-06）：

============================================================
📁 来源: C:\work\project_1\1_Knowledge_Base
============================================================

[001] C:\work\project_1\1_Knowledge_Base\Git常用命令.md
  ▶ Modify : 2026-08-06 14:30:52

[002] C:\work\project_1\1_Knowledge_Base\Docker网络原理.md
  ▶ Birth   : 2026-08-06 10:15:33

============================================================
📁 来源: C:\work\project_1\2_task
============================================================

[003] C:\work\project_1\2_task\3_task_3\方案设计.md
  ▶ Modify : 2026-08-06 16:42:08
...
```

**3. 复制全部输出**（Ctrl+A → Ctrl+C）

**4. 粘贴到 LLM 对话中，配合以下 prompt：**

```
这个是我今天（2026-08-06）的工作记录 （不用写周几）
帮我写一个工作日记 （最上面包括一个两三句话的总结）
md
放在C:\0_day_task
```

> 💡 将上面第 2 步的软件输出粘贴在这里，LLM 会根据文件列表自动推断今天的工作内容，生成结构化的日记。

**5. LLM 自动生成** → 包含总结 + 分类章节的完整工作日记，保存到指定目录。

---

## 📝 技术栈

- **Python 3** — 主语言
- **PySide6** — Qt for Python GUI 框架
- **PyInstaller** — 打包为独立 EXE

## 📃 开源协议

MIT License

Copyright (c) 2025

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
