#!/usr/bin/env python3
"""遍历文件夹中所有 .md 文件，筛选指定日期创建或修改的，显示在可复制的窗口中。
- 支持最多 3 个文件夹路径，勾选后生效
- 点击「确定」按钮开始扫描，日期/路径变更不会自动触发扫描
"""

import json
import sys
from datetime import datetime, date
from pathlib import Path

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QCheckBox,
    QLineEdit,
    QPushButton,
    QLabel,
    QPlainTextEdit,
    QDialog,
    QCalendarWidget,
    QDialogButtonBox,
    QGroupBox,
    QFileDialog,
    QMessageBox,
)
from PySide6.QtCore import Qt, QDate
from PySide6.QtGui import QFont, QTextCursor


# ---------------------------------------------------------------------------
# 日历弹窗
# ---------------------------------------------------------------------------
class CalendarDialog(QDialog):
    """内置日历选择弹窗（使用 QCalendarWidget）。"""

    def __init__(self, parent: QWidget, current_date: date):
        super().__init__(parent)
        self.setWindowTitle("选择日期")
        self.setModal(True)
        self.resize(350, 280)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)

        self.calendar = QCalendarWidget()
        self.calendar.setGridVisible(True)
        self.calendar.setSelectedDate(
            QDate(current_date.year, current_date.month, current_date.day)
        )
        # 点击日期直接确认
        self.calendar.clicked.connect(self._on_date_clicked)
        layout.addWidget(self.calendar)

        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

    def _on_date_clicked(self, _qdate: QDate):
        """单击日期直接返回。"""
        self.accept()

    def selected_date(self) -> date:
        qd = self.calendar.selectedDate()
        return date(qd.year(), qd.month(), qd.day())


# ---------------------------------------------------------------------------
# 单行文件夹选择组件
# ---------------------------------------------------------------------------
class FolderRow(QWidget):
    """一行：☑ 复选框 + 路径输入框 + [选择文件夹] 按钮。"""

    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 2, 0, 2)
        layout.setSpacing(6)

        self.checkbox = QCheckBox()
        self.checkbox.setToolTip("勾选后，「确定」时将扫描此文件夹")
        layout.addWidget(self.checkbox)

        self.path_edit = QLineEdit()
        self.path_edit.setPlaceholderText("请输入或选择文件夹路径…")
        self.path_edit.setClearButtonEnabled(True)
        layout.addWidget(self.path_edit, 1)  # stretch=1，占据剩余空间

        self.browse_btn = QPushButton("选择文件夹")
        self.browse_btn.setFixedWidth(90)
        self.browse_btn.clicked.connect(self._browse)
        layout.addWidget(self.browse_btn)

    def _browse(self) -> None:
        folder = QFileDialog.getExistingDirectory(self, "选择要扫描的文件夹")
        if folder:
            self.path_edit.setText(folder)

    def is_checked(self) -> bool:
        return self.checkbox.isChecked()

    def path(self) -> str:
        return self.path_edit.text().strip()


# ---------------------------------------------------------------------------
# 主窗口
# ---------------------------------------------------------------------------
class MdDateFilterWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MD 文件日期筛选器")
        self.resize(960, 660)

        self._filter_date = date.today()

        # ---- 配置文件路径 ----
        self._config_path = Path.home() / "Documents" / "md_date_filter_config.json"

        # ---- 中央部件 ----
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)
        main_layout.setSpacing(8)
        main_layout.setContentsMargins(12, 12, 12, 12)

        # ==================== 文件夹选择区域 ====================
        folder_group = QGroupBox("扫描文件夹（勾选后点击「确定」生效）")
        folder_layout = QVBoxLayout(folder_group)
        folder_layout.setSpacing(4)

        self.folder_rows: list[FolderRow] = []
        for _ in range(3):
            row = FolderRow()
            self.folder_rows.append(row)
            folder_layout.addWidget(row)

        main_layout.addWidget(folder_group)

        # 加载上次保存的配置
        self._load_config()

        # ==================== 日期 & 操作行 ====================
        date_layout = QHBoxLayout()
        date_layout.setSpacing(6)

        date_layout.addWidget(QLabel("筛选日期："))

        self.date_edit = QLineEdit(self._filter_date.isoformat())
        self.date_edit.setFixedWidth(120)
        self.date_edit.setAlignment(Qt.AlignCenter)
        self.date_edit.setFont(QFont("Consolas", 10))
        self.date_edit.returnPressed.connect(self._apply_date)
        date_layout.addWidget(self.date_edit)

        self.calendar_btn = QPushButton("📅")
        self.calendar_btn.setFixedWidth(35)
        self.calendar_btn.setToolTip("打开日历选择日期")
        self.calendar_btn.clicked.connect(self._open_calendar)
        date_layout.addWidget(self.calendar_btn)

        self.apply_btn = QPushButton("应用日期")
        self.apply_btn.setToolTip("将输入的日期设为筛选日期")
        self.apply_btn.clicked.connect(self._apply_date)
        date_layout.addWidget(self.apply_btn)

        self.today_btn = QPushButton("回到今天")
        self.today_btn.setToolTip("将筛选日期重置为今天")
        self.today_btn.clicked.connect(self._reset_today)
        date_layout.addWidget(self.today_btn)

        self.confirm_btn = QPushButton("✓ 确定")
        self.confirm_btn.setToolTip("开始扫描所有勾选的文件夹")
        self.confirm_btn.setStyleSheet(
            "QPushButton { font-weight: bold; padding: 2px 16px; }"
        )
        self.confirm_btn.clicked.connect(self._confirm_scan)
        date_layout.addWidget(self.confirm_btn)

        date_layout.addStretch()

        self.count_label = QLabel("")
        self.count_label.setStyleSheet("color: #2980b9; font-weight: bold;")
        date_layout.addWidget(self.count_label)

        main_layout.addLayout(date_layout)

        # ==================== 结果显示区 ====================
        self.text_area = QPlainTextEdit()
        self.text_area.setReadOnly(True)
        self.text_area.setFont(QFont("Consolas", 10))
        self.text_area.setPlaceholderText(
            "勾选文件夹并点击「✓ 确定」开始扫描…"
        )
        main_layout.addWidget(self.text_area, 1)  # stretch=1

    # ------------------------------------------------------------------
    # 日期控制
    # ------------------------------------------------------------------
    def _open_calendar(self) -> None:
        dlg = CalendarDialog(self, self._filter_date)
        if dlg.exec() == QDialog.Accepted:
            self._filter_date = dlg.selected_date()
            self.date_edit.setText(self._filter_date.isoformat())

    def _apply_date(self) -> None:
        raw = self.date_edit.text().strip()
        try:
            self._filter_date = datetime.strptime(raw, "%Y-%m-%d").date()
        except ValueError:
            QMessageBox.warning(
                self, "格式错误",
                f"无法解析日期：{raw}\n请使用 YYYY-MM-DD 格式。",
            )
            self.date_edit.setText(self._filter_date.isoformat())
            return
        self.date_edit.setText(self._filter_date.isoformat())

    def _reset_today(self) -> None:
        self._filter_date = date.today()
        self.date_edit.setText(self._filter_date.isoformat())

    # ------------------------------------------------------------------
    # 配置持久化
    # ------------------------------------------------------------------
    def _save_config(self) -> None:
        """将三行的路径和勾选状态保存到 JSON 文件。"""
        data = []
        for row in self.folder_rows:
            data.append({
                "path": row.path(),
                "checked": row.is_checked(),
            })
        try:
            self._config_path.parent.mkdir(parents=True, exist_ok=True)
            self._config_path.write_text(
                json.dumps(data, ensure_ascii=False, indent=2),
                encoding="utf-8",
            )
        except OSError:
            pass  # 保存失败静默忽略，不影响主流程

    def _load_config(self) -> None:
        """从 JSON 文件加载上次保存的路径和勾选状态。"""
        if not self._config_path.is_file():
            return
        try:
            data = json.loads(self._config_path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return

        if not isinstance(data, list):
            return

        for i, item in enumerate(data):
            if i >= len(self.folder_rows):
                break
            if isinstance(item, dict):
                if item.get("path"):
                    self.folder_rows[i].path_edit.setText(item["path"])
                self.folder_rows[i].checkbox.setChecked(bool(item.get("checked", False)))

    # ------------------------------------------------------------------
    # 扫描 & 显示
    # ------------------------------------------------------------------
    def _confirm_scan(self) -> None:
        """确定按钮：收集所有勾选且路径有效的文件夹，统一扫描。"""
        # 收集有效文件夹（去重）
        folders: list[str] = []
        seen: set[str] = set()
        for row in self.folder_rows:
            if not row.is_checked():
                continue
            p = row.path()
            if not p:
                continue
            if not Path(p).is_dir():
                QMessageBox.warning(self, "路径错误", f"文件夹不存在，已跳过：\n{p}")
                continue
            if p not in seen:
                seen.add(p)
                folders.append(p)

        if not folders:
            QMessageBox.information(
                self, "提示",
                "请至少勾选一个有效的文件夹路径。",
            )
            return

        # 扫描
        self.setCursor(Qt.WaitCursor)
        try:
            results: dict[str, list[dict]] = {}
            for folder in folders:
                results[folder] = self._scan_md_files(folder)
        finally:
            self.setCursor(Qt.ArrowCursor)

        self._display_result(results)
        # 保存当前配置（路径 + 选中状态）
        self._save_config()

    def _scan_md_files(self, folder: str) -> list[dict]:
        """遍历文件夹下所有 .md 文件，返回 Birth 或 Modify 匹配筛选日期的结果。"""
        target = self._filter_date
        matched: list[dict] = []

        for md_path in Path(folder).rglob("*.md"):
            try:
                stat = md_path.stat()
                birth_ts = getattr(stat, "st_birthtime", None)
                mtime_ts = stat.st_mtime

                birth_date = (
                    datetime.fromtimestamp(birth_ts).date() if birth_ts else None
                )
                modify_date = datetime.fromtimestamp(mtime_ts).date()

                if birth_date == target or modify_date == target:
                    matched.append({
                        "path": str(md_path),
                        "birth": datetime.fromtimestamp(birth_ts) if birth_ts else None,
                        "modify": datetime.fromtimestamp(mtime_ts),
                        "birth_match": birth_date == target,
                        "modify_match": modify_date == target,
                    })
            except OSError:
                continue

        # 按路径排序，保证输出稳定
        matched.sort(key=lambda x: x["path"])
        return matched

    def _display_result(self, results: dict[str, list[dict]]) -> None:
        """合并显示所有来源的结果，标注来源文件夹。"""
        self.text_area.clear()

        target_str = self._filter_date.isoformat()
        total = sum(len(v) for v in results.values())

        if total == 0:
            self.text_area.setPlainText(
                f"未找到 {target_str} 创建或修改的 .md 文件。"
            )
            self.count_label.setText("共 0 个文件")
            return

        lines: list[str] = [
            f"找到 {total} 个文件（Birth 或 Modify = {target_str}）：",
            "",
        ]

        file_index = 0
        for folder, files in results.items():
            if not files:
                continue
            lines.append("=" * 60)
            lines.append(f"📁 来源: {folder}")
            lines.append("=" * 60)
            lines.append("")

            for f in files:
                file_index += 1
                lines.append(f"[{file_index:03d}] {f['path']}")
                tags: list[str] = []
                if f["birth_match"]:
                    tags.append(
                        f"  ▶ Birth  : {f['birth'].strftime('%Y-%m-%d %H:%M:%S')}"
                    )
                if f["modify_match"]:
                    tags.append(
                        f"  ▶ Modify : {f['modify'].strftime('%Y-%m-%d %H:%M:%S')}"
                    )
                lines.extend(tags)
                lines.append("")

        self.text_area.setPlainText("\n".join(lines))
        # 滚动到顶部
        self.text_area.moveCursor(QTextCursor.Start)
        self.count_label.setText(f"共 {total} 个文件")


# ---------------------------------------------------------------------------
# 入口
# ---------------------------------------------------------------------------
def main() -> None:
    app = QApplication(sys.argv)
    window = MdDateFilterWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
