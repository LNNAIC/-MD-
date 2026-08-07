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

![screenshot](screenshot.png)

## 📦 快速开始

### 方式一：直接运行 EXE（推荐）

从 [Releases](https://github.com/yourname/MD_get_local_file_info/releases) 页面下载 `MD文件日期筛选器v1.exe`，双击运行即可。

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
