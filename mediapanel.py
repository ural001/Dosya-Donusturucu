#!/usr/bin/env python3

import sys
import os
import subprocess
import shutil
from pathlib import Path
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QComboBox, QFileDialog, QListWidget, QSpinBox,
    QTextEdit, QCheckBox, QProgressBar, QMessageBox, QListWidgetItem,
    QStatusBar, QRadioButton, QButtonGroup, QToolButton,
    QFrame, QStackedWidget, QScrollArea
)
from PyQt6.QtCore import Qt, QThread, pyqtSignal, QSize
from PyQt6.QtGui import QDragEnterEvent, QDropEvent, QFontDatabase, QFont


# ============================================================
# THEME
# ============================================================
LIGHT_VARS = {
    "primary": "#ffffff",
    "secondary": "#000000",
    "gray": "#75757e",
    "blue": "#2f8af9",
    "button": "#f4f4f4",
    "button_hover": "#ededed",
    "button_press": "#e8e8e8",
    "button_text": "#282828",
    "button_elevated": "#e3e3e3",
    "button_elevated_hover": "#dadada",
    "button_elevated_press": "#d3d3d3",
    "popup_bg": "#f1f1f1",
    "popup_stroke": "rgba(0,0,0,0.08)",
    "sidebar_bg": "#ececec",
    "sidebar_stroke": "rgba(0,0,0,0.06)",
    "sidebar_tab_bg": "rgba(0,0,0,0.03)",
    "input_border": "#adadb7",
    "log_bg": "#f0f0f0",
    "log_text": "#75757e",
}

DARK_VARS = {
    "primary": "#1a1a1d",
    "secondary": "#e8e8e8",
    "gray": "#9a9a9a",
    "blue": "#2a7ce1",
    "button": "#252528",
    "button_hover": "#2e2e32",
    "button_press": "#36363a",
    "button_text": "#e1e1e1",
    "button_elevated": "#2e2e32",
    "button_elevated_hover": "#36363a",
    "button_elevated_press": "#3e3e42",
    "popup_bg": "#252528",
    "popup_stroke": "rgba(255,255,255,0.1)",
    "sidebar_bg": "#141416",
    "sidebar_stroke": "rgba(255,255,255,0.06)",
    "sidebar_tab_bg": "rgba(255,255,255,0.04)",
    "input_border": "#444448",
    "log_bg": "#111113",
    "log_text": "#9a9a9a",
}


def build_qss(v):
    return f"""
* {{
    font-family: "IBM Plex Mono", "JetBrains Mono", "Noto Sans Mono",
                 "DejaVu Sans Mono", monospace;
    color: {v['secondary']};
    font-size: 14px;
    font-weight: 500;
}}

QMainWindow, QWidget#root {{
    background: {v['primary']};
}}

QWidget {{
    background: transparent;
}}

/* ─── sidebar ─── */
QWidget#sidebar {{
    background: {v['sidebar_bg']};
    border-right: 1px solid {v['sidebar_stroke']};
}}

QPushButton#sidebarTab {{
    background: {v['sidebar_tab_bg']};
    color: {v['button_text']};
    border: none;
    border-radius: 11px;
    padding: 12px 4px;
    font-size: 13px;
    font-weight: 500;
    text-align: center;
    min-height: 64px;
}}
QPushButton#sidebarTab:hover {{
    background: {v['button_hover']};
}}
QPushButton#sidebarTab:checked {{
    background: {v['secondary']};
    color: {v['primary']};
}}

QPushButton#sidebarThemeBtn {{
    background: {v['sidebar_tab_bg']};
    color: {v['gray']};
    border: none;
    border-radius: 11px;
    padding: 8px;
    font-size: 12px;
    min-height: 40px;
}}
QPushButton#sidebarThemeBtn:hover {{
    background: {v['button_hover']};
    color: {v['secondary']};
}}

/* ─── main content ─── */
QWidget#content {{
    background: {v['primary']};
}}

QLabel#h1 {{
    font-size: 24px;
    font-weight: 500;
    letter-spacing: -1px;
    color: {v['secondary']};
}}
QLabel#subtext {{
    font-size: 12.5px;
    font-weight: 500;
    color: {v['gray']};
}}
QLabel#section {{
    font-size: 14.5px;
    font-weight: 500;
    color: {v['secondary']};
    padding-top: 6px;
}}

/* ─── buttons ─── */
QPushButton {{
    background: {v['button']};
    color: {v['button_text']};
    border: none;
    border-radius: 11px;
    padding: 8px 13px;
    font-size: 14.5px;
    font-weight: 500;
    min-height: 22px;
}}
QPushButton:hover {{
    background: {v['button_hover']};
}}
QPushButton:pressed {{
    background: {v['button_press']};
}}
QPushButton:focus {{
    outline: none;
}}

QPushButton#elevated {{
    background: {v['button_elevated']};
}}
QPushButton#elevated:hover {{
    background: {v['button_elevated_hover']};
}}
QPushButton#elevated:pressed {{
    background: {v['button_elevated_press']};
}}

QPushButton#primary {{
    background: {v['secondary']};
    color: {v['primary']};
    padding: 12px 18px;
    font-size: 14.5px;
    font-weight: 500;
    min-height: 28px;
}}

QPushButton#iconBtn {{
    background: {v['button']};
    color: {v['button_text']};
    border: none;
    border-radius: 8px;
    padding: 4px 8px;
    font-size: 13px;
    min-height: 22px;
    min-width: 28px;
    max-width: 32px;
}}
QPushButton#iconBtn:hover {{
    background: {v['button_hover']};
}}
QPushButton#iconBtn:disabled {{
    color: {v['gray']};
    background: {v['button']};
}}

/* ─── combobox ─── */
QComboBox {{
    background: {v['button']};
    color: {v['button_text']};
    border: none;
    border-radius: 11px;
    padding: 10px 13px;
    font-size: 14.5px;
    min-height: 24px;
}}
QComboBox:hover {{
    background: {v['button_hover']};
}}
QComboBox::drop-down {{
    border: none;
    width: 28px;
}}
QComboBox::down-arrow {{
    image: none;
    border-left: 4px solid transparent;
    border-right: 4px solid transparent;
    border-top: 5px solid {v['button_text']};
    margin-right: 12px;
}}
QComboBox QAbstractItemView {{
    background: {v['popup_bg']};
    color: {v['secondary']};
    border: 1px solid {v['popup_stroke']};
    border-radius: 11px;
    selection-background-color: {v['secondary']};
    selection-color: {v['primary']};
    padding: 4px;
    outline: none;
}}
QComboBox QAbstractItemView::item {{
    padding: 8px 10px;
    min-height: 22px;
    border-radius: 8px;
}}

/* ─── spinbox ─── */
QSpinBox {{
    background: {v['button']};
    color: {v['button_text']};
    border: none;
    border-radius: 11px;
    padding: 6px 10px;
    font-size: 14px;
    min-height: 22px;
}}

/* ─── radio ─── */
QRadioButton {{
    color: {v['secondary']};
    spacing: 8px;
    padding: 6px 4px;
    font-size: 14px;
    background: transparent;
}}
QRadioButton::indicator {{
    width: 14px;
    height: 14px;
    border: 1.5px solid {v['input_border']};
    border-radius: 8px;
    background: {v['primary']};
}}
QRadioButton::indicator:hover {{
    border-color: {v['secondary']};
}}
QRadioButton::indicator:checked {{
    background: {v['secondary']};
    border-color: {v['secondary']};
}}

/* ─── checkbox ─── */
QCheckBox {{
    color: {v['secondary']};
    spacing: 8px;
    padding: 6px 4px;
    font-size: 14px;
    background: transparent;
}}
QCheckBox::indicator {{
    width: 14px;
    height: 14px;
    border: 1.5px solid {v['input_border']};
    border-radius: 4px;
    background: {v['primary']};
}}
QCheckBox::indicator:hover {{
    border-color: {v['secondary']};
}}
QCheckBox::indicator:checked {{
    background: {v['secondary']};
    border-color: {v['secondary']};
}}

/* ─── list ─── */
QListWidget {{
    background: {v['button']};
    color: {v['button_text']};
    border: none;
    border-radius: 11px;
    padding: 6px;
    outline: none;
    font-size: 13px;
}}
QListWidget::item {{
    padding: 6px 8px;
    border-radius: 6px;
}}
QListWidget::item:hover {{
    background: {v['button_hover']};
}}
QListWidget::item:selected {{
    background: {v['secondary']};
    color: {v['primary']};
}}

/* ─── log ─── */
QTextEdit {{
    background: {v['log_bg']};
    color: {v['log_text']};
    border: none;
    border-radius: 11px;
    padding: 8px 10px;
    font-family: "IBM Plex Mono", "JetBrains Mono", monospace;
    font-size: 11px;
    font-weight: 400;
}}

/* ─── progress ─── */
QProgressBar {{
    background: {v['button']};
    border: none;
    border-radius: 6px;
    text-align: center;
    color: {v['button_text']};
    font-size: 11px;
    font-weight: 500;
    height: 14px;
    max-height: 14px;
}}
QProgressBar::chunk {{
    background: {v['secondary']};
    border-radius: 6px;
}}

/* ─── tool button ─── */
QToolButton {{
    background: transparent;
    color: {v['gray']};
    border: none;
    padding: 6px 4px;
    text-align: left;
    font-size: 12.5px;
    font-weight: 500;
}}
QToolButton:hover {{
    color: {v['secondary']};
}}

/* ─── status bar ─── */
QStatusBar {{
    background: {v['primary']};
    color: {v['gray']};
    border-top: 1px solid {v['sidebar_stroke']};
    font-size: 11px;
}}

/* ─── scrollbar ─── */
QScrollBar:vertical {{
    background: transparent;
    width: 6px;
    border: none;
}}
QScrollBar::handle:vertical {{
    background: {v['input_border']};
    border-radius: 3px;
    min-height: 24px;
}}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
    background: none;
    height: 0;
}}

QToolTip {{
    background: {v['popup_bg']};
    color: {v['secondary']};
    border: 1px solid {v['popup_stroke']};
    border-radius: 8px;
    padding: 6px 10px;
    font-size: 12px;
}}
"""


# ============================================================
# DISTRO DETECTION
# ============================================================
def detect_distro():
    try:
        with open("/etc/os-release") as f:
            data = f.read().lower()
        if any(x in data for x in ["arch", "manjaro", "endeavour", "garuda"]):
            return "arch"
        if any(x in data for x in ["debian", "ubuntu", "mint", "pop"]):
            return "debian"
        if any(x in data for x in ["fedora", "rhel", "centos", "rocky", "alma"]):
            return "fedora"
        if any(x in data for x in ["opensuse", "suse"]):
            return "suse"
    except Exception:
        pass
    return "unknown"


def install_command(distro):
    cmds = {
        "arch": "sudo pacman -S python-pyqt6 ttf-ibm-plex ffmpeg imagemagick "
                "libheif perl-image-exiftool poppler p7zip libreoffice-fresh "
                "ghostscript zip pandoc",
        "debian": "sudo apt install python3-pyqt6 fonts-ibm-plex ffmpeg "
                  "imagemagick libheif-examples libimage-exiftool-perl "
                  "poppler-utils p7zip-full libreoffice ghostscript zip pandoc",
        "fedora": "sudo dnf install python3-pyqt6 ibm-plex-mono-fonts ffmpeg "
                  "ImageMagick libheif perl-Image-ExifTool poppler-utils "
                  "p7zip libreoffice ghostscript zip pandoc",
        "suse": "sudo zypper install python3-qt6 ibm-plex-mono-fonts ffmpeg "
                "ImageMagick libheif1 exiftool poppler-tools p7zip "
                "libreoffice ghostscript zip pandoc",
    }
    return cmds.get(distro, cmds["arch"])


# ============================================================
# OUTPUT NAMING — eskidosya-islem.uzanti
# ============================================================
def safe_output(input_path: Path, suffix_label: str, new_ext: str,
                output_dir=None) -> Path:
    """
    eskidosya-islem.uzanti formatında çıktı yolu üret.
    aynı isim varsa _2, _3 ... ekler.
    """
    base = input_path.stem
    parent = Path(output_dir) if output_dir else input_path.parent
    name = f"{base}-{suffix_label}.{new_ext}"
    out = parent / name
    counter = 2
    while out.exists():
        out = parent / f"{base}-{suffix_label}_{counter}.{new_ext}"
        counter += 1
    return out


# ============================================================
# WORKER
# ============================================================
class ConvertWorker(QThread):
    progress = pyqtSignal(str)
    finished_one = pyqtSignal(str, bool)
    all_done = pyqtSignal()

    def __init__(self, commands, files):
        super().__init__()
        self.commands = commands
        self.files = files

    def run(self):
        for i, (cmd, fname) in enumerate(zip(self.commands, self.files)):
            self.progress.emit(f"[{i+1}/{len(self.commands)}] {Path(fname).name}")
            try:
                result = subprocess.run(cmd, capture_output=True,
                                        text=True, timeout=3600)
                ok = result.returncode == 0
                if not ok:
                    err = result.stderr[-200:] if result.stderr else "?"
                    self.progress.emit(f"  hata: {err}")
                self.finished_one.emit(fname, ok)
            except Exception as e:
                self.progress.emit(f"  {e}")
                self.finished_one.emit(fname, False)
        self.all_done.emit()


# ============================================================
# FILE LIST WIDGET — drag-drop + reorder + delete
# ============================================================
class FileListWidget(QWidget):
    """
    QListWidget wrap'i: dosya tam yolunu Qt.UserRole'da tutar,
    sadece dosya adını gösterir. Yan tarafta yukarı/aşağı/sil butonları.
    """
    def __init__(self):
        super().__init__()
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(6)

        self.list = QListWidget()
        self.list.setAcceptDrops(True)
        self.list.setDragEnabled(False)  # iç sürükleme yok, sadece dış drop
        self.list.setSelectionMode(QListWidget.SelectionMode.SingleSelection)
        self.list.setMinimumHeight(110)
        self.list.setMaximumHeight(170)
        self.list.itemSelectionChanged.connect(self._update_buttons)

        # drag-drop event'leri override
        self.list.dragEnterEvent = self._drag_enter
        self.list.dragMoveEvent = self._drag_move
        self.list.dropEvent = self._drop

        layout.addWidget(self.list, 1)

        # yan butonlar
        side = QVBoxLayout()
        side.setSpacing(4)

        self.up_btn = QPushButton("↑")
        self.up_btn.setObjectName("iconBtn")
        self.up_btn.setToolTip("yukarı taşı")
        self.up_btn.clicked.connect(self.move_up)

        self.down_btn = QPushButton("↓")
        self.down_btn.setObjectName("iconBtn")
        self.down_btn.setToolTip("aşağı taşı")
        self.down_btn.clicked.connect(self.move_down)

        self.del_btn = QPushButton("×")
        self.del_btn.setObjectName("iconBtn")
        self.del_btn.setToolTip("sil")
        self.del_btn.clicked.connect(self.delete_selected)

        side.addWidget(self.up_btn)
        side.addWidget(self.down_btn)
        side.addWidget(self.del_btn)
        side.addStretch()

        layout.addLayout(side)
        self._update_buttons()

    def _drag_enter(self, e: QDragEnterEvent):
        if e.mimeData().hasUrls():
            e.acceptProposedAction()

    def _drag_move(self, e):
        if e.mimeData().hasUrls():
            e.acceptProposedAction()

    def _drop(self, e: QDropEvent):
        for url in e.mimeData().urls():
            path = url.toLocalFile()
            if path:
                self.add_path(path)

    def add_path(self, path):
        if os.path.isdir(path):
            for root, _, files in os.walk(path):
                for f in files:
                    self.add_file(os.path.join(root, f))
        else:
            self.add_file(path)

    def add_file(self, full_path):
        item = QListWidgetItem(Path(full_path).name)
        item.setData(Qt.ItemDataRole.UserRole, full_path)
        item.setToolTip(full_path)  # hover'da tam yol görünür
        self.list.addItem(item)
        self._update_buttons()

    def get_files(self):
        files = []
        for i in range(self.list.count()):
            files.append(self.list.item(i).data(Qt.ItemDataRole.UserRole))
        return files

    def clear(self):
        self.list.clear()
        self._update_buttons()

    def move_up(self):
        row = self.list.currentRow()
        if row > 0:
            item = self.list.takeItem(row)
            self.list.insertItem(row - 1, item)
            self.list.setCurrentRow(row - 1)

    def move_down(self):
        row = self.list.currentRow()
        if 0 <= row < self.list.count() - 1:
            item = self.list.takeItem(row)
            self.list.insertItem(row + 1, item)
            self.list.setCurrentRow(row + 1)

    def delete_selected(self):
        row = self.list.currentRow()
        if row >= 0:
            self.list.takeItem(row)
        self._update_buttons()

    def _update_buttons(self):
        count = self.list.count()
        row = self.list.currentRow()
        has_selection = row >= 0
        self.up_btn.setEnabled(has_selection and row > 0)
        self.down_btn.setEnabled(has_selection and row < count - 1)
        self.del_btn.setEnabled(has_selection)


# ============================================================
# COLLAPSIBLE
# ============================================================
class Collapsible(QWidget):
    def __init__(self, title="ileri ayarlar"):
        super().__init__()
        self._title = title
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(4)

        self.toggle = QToolButton()
        self.toggle.setText(f"+ {title}")
        self.toggle.setCheckable(True)
        self.toggle.clicked.connect(self.on_toggle)
        layout.addWidget(self.toggle)

        self.content = QWidget()
        self.content_layout = QVBoxLayout(self.content)
        self.content_layout.setContentsMargins(4, 2, 4, 4)
        self.content_layout.setSpacing(8)
        self.content.setVisible(False)
        layout.addWidget(self.content)

    def on_toggle(self, checked):
        self.toggle.setText(f"{'−' if checked else '+'} {self._title}")
        self.content.setVisible(checked)

    def add(self, w):
        if isinstance(w, QWidget):
            self.content_layout.addWidget(w)
        else:
            self.content_layout.addLayout(w)


# ============================================================
# BASE PAGE
# ============================================================
class BasePage(QWidget):
    def __init__(self, title, subtitle):
        super().__init__()
        self.worker = None
        self.output_dir = None
        self._title = title
        self._subtitle = subtitle

    def make_header(self):
        wrap = QWidget()
        l = QVBoxLayout(wrap)
        l.setContentsMargins(0, 0, 0, 6)
        l.setSpacing(2)
        h = QLabel(self._title.lower())
        h.setObjectName("h1")
        l.addWidget(h)
        s = QLabel(self._subtitle.lower())
        s.setObjectName("subtext")
        l.addWidget(s)
        return wrap

    def make_file_section(self, hint_text="sürükle-bırak veya butonla ekle"):
        wrap = QWidget()
        l = QVBoxLayout(wrap)
        l.setContentsMargins(0, 0, 0, 0)
        l.setSpacing(6)

        title = QLabel("dosyalar")
        title.setObjectName("section")
        l.addWidget(title)

        hint = QLabel(hint_text)
        hint.setObjectName("subtext")
        l.addWidget(hint)

        self.file_list = FileListWidget()
        l.addWidget(self.file_list)

        row = QHBoxLayout()
        row.setSpacing(6)
        b1 = QPushButton("dosya ekle")
        b1.clicked.connect(self.add_files)
        b2 = QPushButton("klasör ekle")
        b2.clicked.connect(self.add_folder)
        b3 = QPushButton("temizle")
        b3.setObjectName("elevated")
        b3.clicked.connect(self.file_list.clear)
        row.addWidget(b1)
        row.addWidget(b2)
        row.addStretch()
        row.addWidget(b3)
        l.addLayout(row)
        return wrap

    def add_files(self):
        files, _ = QFileDialog.getOpenFileNames(self, "dosya seç")
        for f in files:
            self.file_list.add_path(f)

    def add_folder(self):
        folder = QFileDialog.getExistingDirectory(self, "klasör seç")
        if folder:
            self.file_list.add_path(folder)

    def make_output_row(self):
        row = QHBoxLayout()
        row.setSpacing(8)
        b = QPushButton("çıktı klasörü…")
        b.setObjectName("elevated")
        b.clicked.connect(self.choose_output)
        self.out_label = QLabel("kaynak ile aynı klasör")
        self.out_label.setObjectName("subtext")
        row.addWidget(b)
        row.addWidget(self.out_label, 1)
        return row

    def choose_output(self):
        d = QFileDialog.getExistingDirectory(self, "çıktı klasörü")
        if d:
            self.output_dir = d
            self.out_label.setText(d)

    def output_for(self, input_path: Path, label: str, ext: str) -> Path:
        return safe_output(input_path, label, ext, self.output_dir)

    def make_log_section(self):
        wrap = QWidget()
        l = QVBoxLayout(wrap)
        l.setContentsMargins(0, 0, 0, 0)
        l.setSpacing(4)

        self.progress_bar = QProgressBar()
        self.progress_bar.setTextVisible(False)
        l.addWidget(self.progress_bar)

        self.log = QTextEdit()
        self.log.setReadOnly(True)
        self.log.setMaximumHeight(70)
        self.log.setMinimumHeight(50)
        l.addWidget(self.log)
        return wrap

    def log_msg(self, msg):
        self.log.append(msg)
        self.log.verticalScrollBar().setValue(
            self.log.verticalScrollBar().maximum()
        )

    def make_run_button(self, text, slot):
        btn = QPushButton(text)
        btn.setObjectName("primary")
        btn.clicked.connect(slot)
        return btn

    def run_commands(self, commands, files):
        if not commands:
            self.log_msg("işlem yok")
            return
        self.progress_bar.setMaximum(len(commands))
        self.progress_bar.setValue(0)
        self.log_msg(f"— {len(commands)} işlem —")
        self.worker = ConvertWorker(commands, files)
        self.worker.progress.connect(self.log_msg)
        self.worker.finished_one.connect(self.on_one_done)
        self.worker.all_done.connect(self.on_all_done)
        self.worker.start()

    def on_one_done(self, fname, ok):
        self.progress_bar.setValue(self.progress_bar.value() + 1)
        self.log_msg(f"  {'✓' if ok else '✗'} {Path(fname).name}")

    def on_all_done(self):
        self.log_msg("— bitti —")


# ============================================================
# VIDEO
# ============================================================
class VideoPage(BasePage):
    QUALITY_MAP = {
        "fast":   ("ultrafast", 23),
        "normal": ("medium",    20),
        "best":   ("slow",      18),
    }

    def __init__(self):
        super().__init__("video", "video dönüştür, küçült, sesini al")
        layout = QVBoxLayout(self)
        layout.setSpacing(14)
        layout.setContentsMargins(0, 0, 0, 0)

        layout.addWidget(self.make_header())
        layout.addWidget(self.make_file_section())

        l1 = QLabel("ne yapayım?")
        l1.setObjectName("section")
        layout.addWidget(l1)

        self.op = QComboBox()
        self.op.addItems([
            "telefonumda açılmıyor — düzelt",
            "çok büyük — küçült (720p)",
            "çok büyük — daha çok küçült (480p)",
            "sadece sesini al (mp3)",
            "gif yap",
        ])
        layout.addWidget(self.op)

        l2 = QLabel("kalite")
        l2.setObjectName("section")
        layout.addWidget(l2)

        q_row = QHBoxLayout()
        q_row.setSpacing(16)
        self.q_group = QButtonGroup(self)
        self.q_buttons = {}
        for key, label in [("fast", "hızlı"), ("normal", "normal"), ("best", "en iyi")]:
            rb = QRadioButton(label)
            self.q_group.addButton(rb)
            self.q_buttons[key] = rb
            q_row.addWidget(rb)
        self.q_buttons["normal"].setChecked(True)
        q_row.addStretch()
        layout.addLayout(q_row)

        adv = Collapsible("ileri ayarlar")
        adv_row = QHBoxLayout()
        adv_row.addWidget(QLabel("crf:"))
        self.custom_crf = QSpinBox()
        self.custom_crf.setRange(0, 51)
        self.custom_crf.setValue(0)
        self.custom_crf.setSpecialValueText("kapalı")
        adv_row.addWidget(self.custom_crf)
        adv_row.addStretch()
        adv.add(adv_row)
        adv.add(self.make_output_row())
        layout.addWidget(adv)

        layout.addStretch()
        layout.addWidget(self.make_run_button("dönüştür", self.run))
        layout.addWidget(self.make_log_section())

    def run(self):
        files = self.file_list.get_files()
        if not files:
            self.log_msg("dosya yok")
            return

        op = self.op.currentText()
        for key, rb in self.q_buttons.items():
            if rb.isChecked():
                preset, crf = self.QUALITY_MAP[key]
                break
        if self.custom_crf.value() > 0:
            crf = self.custom_crf.value()

        commands = []
        for f in files:
            p = Path(f)

            if "telefon" in op:
                out = self.output_for(p, "telefon", "mp4")
                cmd = ["ffmpeg", "-y", "-i", f,
                       "-c:v", "libx264", "-profile:v", "high",
                       "-pix_fmt", "yuv420p", "-preset", preset,
                       "-crf", str(crf), "-c:a", "aac", "-b:a", "192k",
                       "-movflags", "+faststart", str(out)]
            elif "720p" in op:
                out = self.output_for(p, "720p", "mp4")
                cmd = ["ffmpeg", "-y", "-i", f,
                       "-vf", "scale=-2:720",
                       "-c:v", "libx264", "-pix_fmt", "yuv420p",
                       "-preset", preset, "-crf", str(crf),
                       "-c:a", "aac", "-b:a", "128k",
                       "-movflags", "+faststart", str(out)]
            elif "480p" in op:
                out = self.output_for(p, "480p", "mp4")
                cmd = ["ffmpeg", "-y", "-i", f,
                       "-vf", "scale=-2:480",
                       "-c:v", "libx264", "-pix_fmt", "yuv420p",
                       "-preset", preset, "-crf", str(crf),
                       "-c:a", "aac", "-b:a", "128k",
                       "-movflags", "+faststart", str(out)]
            elif "ses" in op:
                out = self.output_for(p, "ses", "mp3")
                cmd = ["ffmpeg", "-y", "-i", f, "-vn",
                       "-c:a", "libmp3lame", "-b:a", "192k", str(out)]
            elif "gif" in op:
                out = self.output_for(p, "gif", "gif")
                cmd = ["ffmpeg", "-y", "-i", f,
                       "-vf", "fps=15,scale=480:-1:flags=lanczos",
                       "-loop", "0", str(out)]
            else:
                continue
            commands.append(cmd)

        self.run_commands(commands, files)


# ============================================================
# AUDIO
# ============================================================
class AudioPage(BasePage):
    def __init__(self):
        super().__init__("ses", "format dönüşümü ve düzenleme")
        layout = QVBoxLayout(self)
        layout.setSpacing(14)
        layout.setContentsMargins(0, 0, 0, 0)

        layout.addWidget(self.make_header())
        layout.addWidget(self.make_file_section())

        l = QLabel("hangi formata?")
        l.setObjectName("section")
        layout.addWidget(l)

        self.fmt = QComboBox()
        self.fmt.addItems([
            "mp3 — her cihazda çalışır",
            "opus — daha küçük, kaliteli",
            "flac — kayıpsız",
            "wav — sıkıştırmasız",
            "m4a — apple cihazları için",
        ])
        layout.addWidget(self.fmt)

        l2 = QLabel("kalite")
        l2.setObjectName("section")
        layout.addWidget(l2)

        q_row = QHBoxLayout()
        q_row.setSpacing(16)
        self.q_group = QButtonGroup(self)
        self.q_low = QRadioButton("küçük dosya")
        self.q_normal = QRadioButton("normal")
        self.q_high = QRadioButton("yüksek")
        self.q_normal.setChecked(True)
        for rb in (self.q_low, self.q_normal, self.q_high):
            self.q_group.addButton(rb)
            q_row.addWidget(rb)
        q_row.addStretch()
        layout.addLayout(q_row)

        adv = Collapsible("ileri ayarlar")
        self.normalize = QCheckBox("ses seviyesini normalize et")
        adv.add(self.normalize)
        self.mono = QCheckBox("mono yap")
        adv.add(self.mono)
        adv.add(self.make_output_row())
        layout.addWidget(adv)

        layout.addStretch()
        layout.addWidget(self.make_run_button("dönüştür", self.run))
        layout.addWidget(self.make_log_section())

    def run(self):
        files = self.file_list.get_files()
        if not files:
            return
        ext = self.fmt.currentText().split()[0].lower()

        if self.q_low.isChecked():
            br = "128k"
        elif self.q_high.isChecked():
            br = "320k"
        else:
            br = "192k"

        commands = []
        for f in files:
            p = Path(f)
            out = self.output_for(p, ext, ext)
            cmd = ["ffmpeg", "-y", "-i", f, "-vn"]
            filters = []
            if self.normalize.isChecked():
                filters.append("loudnorm=I=-16:TP=-1.5:LRA=11")
            if self.mono.isChecked():
                cmd += ["-ac", "1"]
            if filters:
                cmd += ["-af", ",".join(filters)]

            if ext == "mp3":
                cmd += ["-c:a", "libmp3lame", "-b:a", br]
            elif ext == "opus":
                cmd += ["-c:a", "libopus", "-b:a", br]
            elif ext == "flac":
                cmd += ["-c:a", "flac"]
            elif ext == "wav":
                cmd += ["-c:a", "pcm_s16le"]
            elif ext == "m4a":
                cmd += ["-c:a", "aac", "-b:a", br]
            cmd.append(str(out))
            commands.append(cmd)

        self.run_commands(commands, files)


# ============================================================
# IMAGE
# ============================================================
class ImagePage(BasePage):
    def __init__(self):
        super().__init__("resim", "format ve boyut dönüşümü")
        layout = QVBoxLayout(self)
        layout.setSpacing(14)
        layout.setContentsMargins(0, 0, 0, 0)

        layout.addWidget(self.make_header())
        layout.addWidget(self.make_file_section())

        l = QLabel("hangi formata?")
        l.setObjectName("section")
        layout.addWidget(l)

        self.fmt = QComboBox()
        self.fmt.addItems([
            "jpg — fotoğraflar için",
            "png — şeffaflık ve grafik",
            "webp — daha küçük, modern",
            "avif — en küçük dosya",
        ])
        layout.addWidget(self.fmt)

        l2 = QLabel("kalite")
        l2.setObjectName("section")
        layout.addWidget(l2)

        q_row = QHBoxLayout()
        q_row.setSpacing(16)
        self.q_group = QButtonGroup(self)
        self.q_small = QRadioButton("küçük dosya")
        self.q_normal = QRadioButton("normal")
        self.q_high = QRadioButton("yüksek")
        self.q_normal.setChecked(True)
        for rb in (self.q_small, self.q_normal, self.q_high):
            self.q_group.addButton(rb)
            q_row.addWidget(rb)
        q_row.addStretch()
        layout.addLayout(q_row)

        self.resize_chk = QCheckBox("boyutu küçült (max 1920px)")
        layout.addWidget(self.resize_chk)
        self.strip_meta = QCheckBox("konum ve cihaz bilgilerini sil")
        layout.addWidget(self.strip_meta)

        adv = Collapsible("ileri ayarlar")
        size_row = QHBoxLayout()
        size_row.addWidget(QLabel("resize boyutu (px):"))
        self.resize_val = QSpinBox()
        self.resize_val.setRange(100, 8000)
        self.resize_val.setValue(1920)
        size_row.addWidget(self.resize_val)
        size_row.addStretch()
        adv.add(size_row)
        adv.add(self.make_output_row())
        layout.addWidget(adv)

        layout.addStretch()
        layout.addWidget(self.make_run_button("dönüştür", self.run))
        layout.addWidget(self.make_log_section())

    def run(self):
        files = self.file_list.get_files()
        if not files:
            return
        fmt = self.fmt.currentText().split()[0].lower()
        if self.q_small.isChecked():
            q = 65
        elif self.q_high.isChecked():
            q = 95
        else:
            q = 85

        magick_cmd = "magick" if shutil.which("magick") else "convert"

        commands = []
        for f in files:
            p = Path(f)
            out = self.output_for(p, fmt, fmt)
            cmd = [magick_cmd, f]
            if self.resize_chk.isChecked():
                size = self.resize_val.value()
                cmd += ["-resize", f"{size}x{size}>"]
            if self.strip_meta.isChecked():
                cmd += ["-strip"]
            cmd += ["-quality", str(q), str(out)]
            commands.append(cmd)

        self.run_commands(commands, files)


# ============================================================
# DOCUMENT
# ============================================================
class DocPage(BasePage):
    def __init__(self):
        super().__init__("döküman", "pdf, word ve diğer dökümanlar")
        layout = QVBoxLayout(self)
        layout.setSpacing(14)
        layout.setContentsMargins(0, 0, 0, 0)

        layout.addWidget(self.make_header())
        # birleştirme için sıralama önemli — özel hint
        layout.addWidget(self.make_file_section(
            "sürükle-bırak ile ekle. birleştirmede sıra önemli — yan oklarla düzenle"
        ))

        l = QLabel("ne yapayım?")
        l.setObjectName("section")
        layout.addWidget(l)

        self.op = QComboBox()
        self.op.addItems([
            "pdf'e çevir (word, excel, powerpoint…)",
            "word (docx) belgesine çevir",
            "pdf'leri tek dosyada birleştir",
            "pdf'i küçült (sıkıştır)",
            "pdf'in metnini al (.txt)",
            "pdf'i resimlere çevir (sayfa başına png)",
            "markdown → pdf",
            "markdown → word (docx)",
        ])
        layout.addWidget(self.op)

        adv = Collapsible("ileri ayarlar")
        adv.add(self.make_output_row())
        layout.addWidget(adv)

        layout.addStretch()
        layout.addWidget(self.make_run_button("dönüştür", self.run))
        layout.addWidget(self.make_log_section())

    def run(self):
        files = self.file_list.get_files()
        if not files:
            return
        op = self.op.currentText()
        commands = []

        if op.startswith("pdf'e çevir"):
            for f in files:
                p = Path(f)
                # libreoffice kendi adlandırır, ama önce eski varsa yedekle
                # workaround: libreoffice çıktıyı dosyaadi.pdf olarak yapar
                # bizim istediğimiz dosyaadi-pdf.pdf, sonra rename edeceğiz
                outdir = self.output_dir or str(p.parent)
                commands.append(["soffice", "--headless", "--convert-to", "pdf",
                                 "--outdir", outdir, f])
        elif op.startswith("word"):
            for f in files:
                p = Path(f)
                outdir = self.output_dir or str(p.parent)
                commands.append(["soffice", "--headless", "--convert-to", "docx",
                                 "--outdir", outdir, f])
        elif "birleştir" in op:
            # sırası file_list'teki sıraya göre
            out = safe_output(Path(files[0]), "birlesik", "pdf",
                              self.output_dir)
            commands.append(["pdfunite"] + files + [str(out)])
            files = ["birlesik.pdf"]
        elif "küçült" in op:
            for f in files:
                p = Path(f)
                out = self.output_for(p, "kucuk", "pdf")
                commands.append(["gs", "-sDEVICE=pdfwrite",
                                 "-dCompatibilityLevel=1.4",
                                 "-dPDFSETTINGS=/ebook",
                                 "-dNOPAUSE", "-dQUIET", "-dBATCH",
                                 f"-sOutputFile={out}", f])
        elif "metnini al" in op:
            for f in files:
                p = Path(f)
                out = self.output_for(p, "metin", "txt")
                commands.append(["pdftotext", f, str(out)])
        elif "resimlere" in op:
            for f in files:
                p = Path(f)
                # pdftoppm prefix alır, dosyaadi-resim-1.png yapacak
                base = Path(self.output_dir) if self.output_dir else p.parent
                prefix = base / f"{p.stem}-resim"
                commands.append(["pdftoppm", "-png", "-r", "150",
                                 f, str(prefix)])
        elif op == "markdown → pdf":
            for f in files:
                p = Path(f)
                out = self.output_for(p, "pdf", "pdf")
                commands.append(["pandoc", f, "-o", str(out)])
        elif op == "markdown → word (docx)":
            for f in files:
                p = Path(f)
                out = self.output_for(p, "docx", "docx")
                commands.append(["pandoc", f, "-o", str(out)])

        self.run_commands(commands, files)


# ============================================================
# ARCHIVE
# ============================================================
class ArchivePage(BasePage):
    def __init__(self):
        super().__init__("arşiv", "sıkıştırma ve açma")
        layout = QVBoxLayout(self)
        layout.setSpacing(14)
        layout.setContentsMargins(0, 0, 0, 0)

        layout.addWidget(self.make_header())
        layout.addWidget(self.make_file_section())

        l = QLabel("ne yapayım?")
        l.setObjectName("section")
        layout.addWidget(l)

        self.op = QComboBox()
        self.op.addItems([
            "aç (zip, rar, 7z, tar.gz… otomatik)",
            "zip olarak sıkıştır",
            "7z olarak sıkıştır (en iyi)",
            "tar.gz olarak sıkıştır",
        ])
        layout.addWidget(self.op)

        adv = Collapsible("ileri ayarlar")
        adv.add(self.make_output_row())
        layout.addWidget(adv)

        layout.addStretch()
        layout.addWidget(self.make_run_button("çalıştır", self.run))
        layout.addWidget(self.make_log_section())

    def run(self):
        files = self.file_list.get_files()
        if not files:
            return
        op = self.op.currentText()
        commands = []

        if op.startswith("aç"):
            for f in files:
                p = Path(f)
                base = Path(self.output_dir) if self.output_dir else p.parent
                out_dir = base / f"{p.stem}-acilan"
                # safe naming
                counter = 2
                while out_dir.exists():
                    out_dir = base / f"{p.stem}-acilan_{counter}"
                    counter += 1
                out_dir.mkdir()
                commands.append(["7z", "x", f, f"-o{out_dir}", "-y"])
        else:
            base = Path(self.output_dir) if self.output_dir else Path(files[0]).parent
            if op.startswith("zip"):
                out = base / "arsiv.zip"
                counter = 2
                while out.exists():
                    out = base / f"arsiv_{counter}.zip"
                    counter += 1
                cmd = ["zip", "-r", str(out)] + files
            elif op.startswith("7z"):
                out = base / "arsiv.7z"
                counter = 2
                while out.exists():
                    out = base / f"arsiv_{counter}.7z"
                    counter += 1
                cmd = ["7z", "a", str(out)] + files
            else:
                out = base / "arsiv.tar.gz"
                counter = 2
                while out.exists():
                    out = base / f"arsiv_{counter}.tar.gz"
                    counter += 1
                cmd = ["tar", "czf", str(out)] + files
            commands.append(cmd)
            files = [str(out)]

        self.run_commands(commands, files)


# ============================================================
# SIDEBAR
# ============================================================
class Sidebar(QWidget):
    tab_changed = pyqtSignal(int)
    theme_toggled = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.setObjectName("sidebar")
        self.setFixedWidth(96)  # biraz daha geniş, font büyüdü

        layout = QVBoxLayout(self)
        layout.setContentsMargins(8, 12, 8, 12)
        layout.setSpacing(6)

        self.buttons = []
        self.group = QButtonGroup(self)
        self.group.setExclusive(True)

        tabs = [
            ("▶", "video"),
            ("♪", "ses"),
            ("□", "resim"),
            ("≡", "döküman"),
            ("◊", "arşiv"),
        ]

        for i, (icon, label) in enumerate(tabs):
            btn = QPushButton(f"{icon}\n{label}")
            btn.setObjectName("sidebarTab")
            btn.setCheckable(True)
            btn.clicked.connect(lambda _, idx=i: self.tab_changed.emit(idx))
            self.group.addButton(btn, i)
            layout.addWidget(btn)
            self.buttons.append(btn)

        self.buttons[0].setChecked(True)
        layout.addStretch()

        self.theme_btn = QPushButton("◐\ntema")
        self.theme_btn.setObjectName("sidebarThemeBtn")
        self.theme_btn.clicked.connect(self.theme_toggled)
        layout.addWidget(self.theme_btn)


# ============================================================
# MAIN WINDOW
# ============================================================
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("dosya dönüştürücü")
        self.resize(960, 740)
        self.setMinimumSize(760, 600)
        self.is_dark = True

        root = QWidget()
        root.setObjectName("root")
        outer = QHBoxLayout(root)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(0)

        self.sidebar = Sidebar()
        self.sidebar.tab_changed.connect(self.on_tab_changed)
        self.sidebar.theme_toggled.connect(self.toggle_theme)
        outer.addWidget(self.sidebar)

        self.content_wrapper = QWidget()
        self.content_wrapper.setObjectName("content")
        wl = QHBoxLayout(self.content_wrapper)
        wl.setContentsMargins(0, 0, 0, 0)
        wl.addStretch(1)

        self.stack = QStackedWidget()
        self.stack.setMaximumWidth(640)
        self.stack.setMinimumWidth(440)
        self.stack.addWidget(self._wrap(VideoPage()))
        self.stack.addWidget(self._wrap(AudioPage()))
        self.stack.addWidget(self._wrap(ImagePage()))
        self.stack.addWidget(self._wrap(DocPage()))
        self.stack.addWidget(self._wrap(ArchivePage()))

        wl.addWidget(self.stack, 0)
        wl.addStretch(1)

        outer.addWidget(self.content_wrapper, 1)
        self.setCentralWidget(root)

        self.statusbar = QStatusBar()
        self.setStatusBar(self.statusbar)
        distro = detect_distro()
        self.statusbar.showMessage(f"  {distro} · python {sys.version.split()[0]}")

        self.apply_theme()
        self.check_deps(distro)

    def _wrap(self, widget):
        wrap = QWidget()
        outer = QVBoxLayout(wrap)
        outer.setContentsMargins(28, 22, 28, 18)
        outer.setSpacing(0)
        outer.addWidget(widget)

        scroll = QScrollArea()
        scroll.setWidget(wrap)
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        return scroll

    def on_tab_changed(self, idx):
        self.stack.setCurrentIndex(idx)

    def toggle_theme(self):
        self.is_dark = not self.is_dark
        self.apply_theme()

    def apply_theme(self):
        v = DARK_VARS if self.is_dark else LIGHT_VARS
        QApplication.instance().setStyleSheet(build_qss(v))

    def check_deps(self, distro):
        deps = {
            "ffmpeg": "video/ses",
            "pdftoppm": "pdf",
            "7z": "arşiv",
            "soffice": "döküman",
            "pandoc": "markdown",
            "gs": "pdf küçültme",
        }
        missing = {k: v for k, v in deps.items() if not shutil.which(k)}
        if not (shutil.which("magick") or shutil.which("convert")):
            missing["magick"] = "resim"

        if missing:
            msg = "eksik araçlar:\n\n"
            for k, v in missing.items():
                msg += f"  · {k} — {v}\n"
            msg += f"\nkurulum:\n\n{install_command(distro)}"
            QMessageBox.information(self, "bazı özellikler çalışmayacak", msg)


def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")

    available = QFontDatabase.families()
    preferred = ["IBM Plex Mono", "JetBrains Mono", "Noto Sans Mono",
                 "DejaVu Sans Mono"]
    chosen = next((f for f in preferred if f in available), "monospace")
    app.setFont(QFont(chosen, 10))

    w = MainWindow()
    w.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()