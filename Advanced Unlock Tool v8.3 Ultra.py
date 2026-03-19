#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════╗
║              ADVANCED UNLOCK TOOL v8.3 Ultra                         ║
║       Comprehensive Android Device Management Suite                  ║
║  ADB | Fastboot | MTK BROM | EDL | Flash | FRP | 300+ Functions      ║
║                                                                      ║
║ Requirements: Python 3.7+, platform-tools, mtkclient (optional-BETA) ║
╚══════════════════════════════════════════════════════════════════════╝
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext, simpledialog
import subprocess
import threading
import os
import sys
import json
import time
import re
import shutil
import queue
import zipfile
import hashlib
import struct
import signal
from datetime import datetime
from pathlib import Path

# ══════════════════════════════════════════════════════════════
#  CONFIGURATION & CONSTANTS
# ══════════════════════════════════════════════════════════════

APP_TITLE = "Advanced Unlock Tool v8.3 Ultra   By ╚Pr0stoStp╗ "
APP_VERSION = "8.3"
CONFIG_FILE = "aut_config.json"
LOG_FILE = "aut_log.txt"

PARTITIONS = [
    "boot",
    "recovery",
    "system",
    "vendor",
    "userdata",
    "cache",
    "dtbo",
    "vbmeta",
    "vbmeta_system",
    "vbmeta_vendor",
    "super",
    "product",
    "system_ext",
    "odm",
    "metadata",
    "modem",
    "radio",
    "tz",
    "hyp",
    "keymaster",
    "cmnlib",
    "cmnlib64",
    "devcfg",
    "abl",
    "xbl",
    "xbl_config",
    "aop",
    "qupfw",
    "storsec",
    "imagefv",
    "uefisecapp",
    "multiimgoem",
    "bluetooth",
    "dsp",
    "logo",
    "splash",
    "persist",
    "misc",
    "laf",
    "fsg",
    "fsc",
    "preloader",
    "lk",
    "lk2",
    "tee1",
    "tee2",
    "seccfg",
    "efuse",
    "md1img",
    "md1dsp",
    "md1arm7",
    "md3img",
    "nvram",
    "proinfo",
    "nvdata",
    "nvcfg",
    "protect1",
    "protect2",
    "scp1",
    "scp2",
    "sspm_1",
    "sspm_2",
    "gz1",
    "gz2",
    "opporeserve",
    "oem",
    "devinfo",
    "frp",
    "config",
]

MTK_PARTITIONS = [
    "preloader",
    "boot",
    "recovery",
    "lk",
    "lk2",
    "logo",
    "system",
    "vendor",
    "userdata",
    "cache",
    "dtbo",
    "vbmeta",
    "tee1",
    "tee2",
    "seccfg",
    "efuse",
    "md1img",
    "md1dsp",
    "nvram",
    "proinfo",
    "nvdata",
    "nvcfg",
    "protect1",
    "protect2",
    "scp1",
    "scp2",
    "sspm_1",
    "sspm_2",
    "super",
    "product",
    "system_ext",
    "odm",
    "metadata",
    "frp",
]

REBOOT_MODES_ADB = {
    "System": "",
    "Recovery": "recovery",
    "Bootloader/Fastboot": "bootloader",
    "Download (Samsung)": "download",
    "EDL (Qualcomm 9008)": "edl",
    "Sideload": "sideload",
    "Sideload Auto-Reboot": "sideload-auto-reboot",
    "Fastbootd": "fastboot",
}

REBOOT_MODES_FASTBOOT = {
    "System": "",
    "Bootloader": "bootloader",
    "Recovery": "recovery",
    "EDL": "edl",
    "Fastbootd": "fastboot",
}

KEY_EVENTS = {
    "Home": "3",
    "Back": "4",
    "Call": "5",
    "End Call": "6",
    "Volume Up": "24",
    "Volume Down": "25",
    "Power": "26",
    "Camera": "27",
    "Menu": "82",
    "Enter": "66",
    "Delete": "67",
    "Tab": "61",
    "Space": "62",
    "Escape": "111",
    "Media Play/Pause": "85",
    "Media Stop": "86",
    "Media Next": "87",
    "Media Previous": "88",
    "Mute": "164",
    "Screenshot": "120",
    "Brightness Down": "220",
    "Brightness Up": "221",
    "Sleep": "223",
    "Wakeup": "224",
    "App Switch": "187",
    "Assist": "219",
    "Search": "84",
    "Settings": "176",
    "Notification": "83",
    "Calculator": "210",
    "Calendar": "208",
    "Contacts": "207",
    "Music": "209",
    "Explorer": "64",
    "Focus": "80",
    "Bookmark": "174",
    "Forward": "125",
    "Profile Switch": "288",
}

SETTINGS_NAMESPACES = ["system", "secure", "global"]

COMMON_BLOATWARE = [
    "com.facebook.appmanager",
    "com.facebook.services",
    "com.facebook.system",
    "com.facebook.katana",
    "com.google.android.youtube",
    "com.google.android.music",
    "com.google.android.videos",
    "com.google.android.apps.magazines",
    "com.google.android.apps.books",
    "com.google.android.apps.docs",
    "com.google.android.apps.maps",
    "com.google.android.apps.photos",
    "com.google.android.apps.tachyon",
    "com.google.android.talk",
    "com.google.android.gm",
    "com.google.android.googlequicksearchbox",
    "com.samsung.android.app.spage",
    "com.samsung.android.bixby.agent",
    "com.samsung.android.bixby.service",
    "com.samsung.android.visionintelligence",
    "com.miui.analytics",
    "com.miui.msa.global",
    "com.miui.daemon",
    "com.miui.cloudservice",
    "com.xiaomi.glgm",
    "com.xiaomi.midrop",
    "com.coloros.assistantscreen",
    "com.heytap.browser",
    "com.nearme.gamecenter",
    "com.oppo.quicksearchbox",
]

# ── Theme Colors ──
DARK_BG = "#1a1b2e"
DARK_FG = "#cdd6f4"
DARK_ACCENT = "#89b4fa"
DARK_BTN = "#313244"
DARK_BTN_FG = "#cdd6f4"
DARK_ENTRY = "#45475a"
DARK_SUCCESS = "#a6e3a1"
DARK_ERROR = "#f38ba8"
DARK_WARNING = "#fab387"
DARK_FRAME = "#232436"
DARK_TAB = "#2a2a3d"
DARK_HIGHLIGHT = "#585b70"
DARK_PURPLE = "#cba6f7"
DARK_TEAL = "#94e2d5"
DARK_PINK = "#f5c2e7"
DARK_YELLOW = "#f9e2af"


# ══════════════════════════════════════════════════════════════
#  MAIN APPLICATION CLASS
# ══════════════════════════════════════════════════════════════


class AdvancedUnlockTool:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("1400x900")
        self.root.minsize(1100, 750)
        self.root.configure(bg=DARK_BG)

        # State
        self.platform_tools_path = tk.StringVar(value="")
        self.mtk_client_path = tk.StringVar(value="")
        self.edl_tool_path = tk.StringVar(value="")
        self.device_serial = tk.StringVar(value="No device")
        self.device_status = tk.StringVar(value="Disconnected")
        self.device_mode = tk.StringVar(value="—")
        self.active_slot = tk.StringVar(value="—")
        self.cmd_queue = queue.Queue()
        self.monitoring = True
        self.log_buffer = []
        self.logcat_proc = None
        self.func_count = 0

        self.load_config()
        self.setup_styles()
        self.build_ui()

        if not self.platform_tools_path.get():
            self.auto_detect_platform_tools()
        if not self.mtk_client_path.get():
            self.auto_detect_mtk_client()

        self.start_device_monitor()
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    # ──────────────────────────────────────────────────────
    #  CONFIG
    # ──────────────────────────────────────────────────────
    def load_config(self):
        try:
            if os.path.exists(CONFIG_FILE):
                with open(CONFIG_FILE, "r") as f:
                    cfg = json.load(f)
                self.platform_tools_path.set(cfg.get("platform_tools_path", ""))
                self.mtk_client_path.set(cfg.get("mtk_client_path", ""))
                self.edl_tool_path.set(cfg.get("edl_tool_path", ""))
        except Exception:
            pass

    def save_config(self):
        try:
            cfg = {
                "platform_tools_path": self.platform_tools_path.get(),
                "mtk_client_path": self.mtk_client_path.get(),
                "edl_tool_path": self.edl_tool_path.get(),
            }
            with open(CONFIG_FILE, "w") as f:
                json.dump(cfg, f, indent=2)
        except Exception:
            pass

    def auto_detect_platform_tools(self):
        search = [
            os.path.join(os.getcwd(), "platform-tools"),
            os.path.join(os.getcwd(), "platform_tools"),
            os.path.join(os.path.expanduser("~"), "platform-tools"),
            os.path.join(os.path.expanduser("~"), "Android", "Sdk", "platform-tools"),
            os.path.join(
                os.environ.get("LOCALAPPDATA", ""), "Android", "Sdk", "platform-tools"
            ),
            r"C:\platform-tools",
            r"C:\adb",
            "/usr/bin",
            "/usr/local/bin",
        ]
        adb_name = "adb.exe" if sys.platform == "win32" else "adb"
        for p in search:
            if os.path.isfile(os.path.join(p, adb_name)):
                self.platform_tools_path.set(p)
                self.save_config()
                self.log(f"[AUTO] Platform-tools: {p}", "success")
                return
        if shutil.which("adb"):
            self.platform_tools_path.set("")
            self.log("[AUTO] adb in system PATH", "success")
            return
        self.log("[WARN] Platform-tools not found. Set in Settings.", "warning")

    def auto_detect_mtk_client(self):
        search = [
            os.path.join(os.getcwd(), "mtkclient"),
            os.path.join(os.getcwd(), "mtk_client"),
            os.path.join(os.path.expanduser("~"), "mtkclient"),
            os.path.join(os.path.expanduser("~"), "Documents", "mtkclient"),
            r"C:\mtkclient",
            r"C:\tools\mtkclient",
            "/usr/local/lib/python3/dist-packages/mtkclient",
            os.path.join(os.path.expanduser("~"), ".local", "lib", "mtkclient"),
        ]
        for p in search:
            mtk_script = os.path.join(p, "mtk")
            mtk_py = os.path.join(p, "mtk.py")
            if os.path.isfile(mtk_script) or os.path.isfile(mtk_py) or os.path.isdir(p):
                if os.path.exists(os.path.join(p, "mtk.py")) or os.path.exists(
                    os.path.join(p, "mtk")
                ):
                    self.mtk_client_path.set(p)
                    self.save_config()
                    self.log(f"[AUTO] MTK Client: {p}", "success")
                    return
        if shutil.which("mtk"):
            self.mtk_client_path.set("")
            self.log("[AUTO] mtk in system PATH", "success")
            return

    # ──────────────────────────────────────────────────────
    #  COMMAND EXECUTION
    # ──────────────────────────────────────────────────────
    def get_adb(self):
        p = self.platform_tools_path.get()
        name = "adb.exe" if sys.platform == "win32" else "adb"
        if p and os.path.isfile(os.path.join(p, name)):
            return os.path.join(p, name)
        return "adb"

    def get_fastboot(self):
        p = self.platform_tools_path.get()
        name = "fastboot.exe" if sys.platform == "win32" else "fastboot"
        if p and os.path.isfile(os.path.join(p, name)):
            return os.path.join(p, name)
        return "fastboot"

    def get_mtk(self):
        p = self.mtk_client_path.get()
        if p:
            mtk_py = os.path.join(p, "mtk.py")
            mtk_bin = os.path.join(p, "mtk")
            if os.path.isfile(mtk_py):
                return [sys.executable, mtk_py]
            if os.path.isfile(mtk_bin):
                return [mtk_bin]
            if os.path.isfile(os.path.join(p, "mtk.exe")):
                return [os.path.join(p, "mtk.exe")]
        if shutil.which("mtk"):
            return ["mtk"]
        return [sys.executable, "-m", "mtkclient.mtk"]

    def get_edl(self):
        p = self.edl_tool_path.get()
        if p:
            edl_py = os.path.join(p, "edl.py")
            if os.path.isfile(edl_py):
                return [sys.executable, edl_py]
            edl_bin = os.path.join(p, "edl")
            if os.path.isfile(edl_bin):
                return [edl_bin]
        if shutil.which("edl"):
            return ["edl"]
        return [sys.executable, "-m", "edlclient.edl"]

    def run_cmd(self, cmd, timeout=60, shell=False):
        try:
            self.log(f"[CMD] {' '.join(cmd) if isinstance(cmd, list) else cmd}", "cmd")
            kwargs = {
                "stdout": subprocess.PIPE,
                "stderr": subprocess.PIPE,
                "timeout": timeout,
                "shell": shell,
            }
            if sys.platform == "win32":
                kwargs["creationflags"] = subprocess.CREATE_NO_WINDOW
            result = subprocess.run(cmd, **kwargs)
            out = result.stdout.decode("utf-8", errors="replace").strip()
            err = result.stderr.decode("utf-8", errors="replace").strip()
            if result.returncode == 0:
                if out:
                    self.log(out, "output")
                return True, out
            else:
                full = f"{out}\n{err}".strip()
                if full:
                    self.log(f"[ERR] {full}", "error")
                return False, full
        except subprocess.TimeoutExpired:
            self.log("[ERROR] Command timed out", "error")
            return False, "Timeout"
        except FileNotFoundError:
            self.log("[ERROR] Executable not found. Check paths.", "error")
            return False, "Not found"
        except Exception as e:
            self.log(f"[ERROR] {str(e)}", "error")
            return False, str(e)

    def run_cmd_live(self, cmd, callback=None):
        def _run():
            try:
                self.log(f"[CMD] {' '.join(cmd)}", "cmd")
                kwargs = {
                    "stdout": subprocess.PIPE,
                    "stderr": subprocess.STDOUT,
                    "bufsize": 1,
                    "universal_newlines": True,
                }
                if sys.platform == "win32":
                    kwargs["creationflags"] = subprocess.CREATE_NO_WINDOW
                proc = subprocess.Popen(cmd, **kwargs)
                for line in proc.stdout:
                    self.log(line.rstrip(), "output")
                proc.wait()
                if callback:
                    callback(proc.returncode == 0)
            except Exception as e:
                self.log(f"[ERROR] {e}", "error")
                if callback:
                    callback(False)

        threading.Thread(target=_run, daemon=True).start()

    def adb(self, *args, timeout=30):
        cmd = [self.get_adb()] + list(args)
        return self.run_cmd(cmd, timeout=timeout)

    def adb_serial(self, *args, timeout=30):
        serial = self.device_serial.get()
        cmd = [self.get_adb()]
        if serial and serial != "No device":
            cmd += ["-s", serial]
        cmd += list(args)
        return self.run_cmd(cmd, timeout=timeout)

    def fastboot(self, *args, timeout=60):
        cmd = [self.get_fastboot()] + list(args)
        return self.run_cmd(cmd, timeout=timeout)

    def fastboot_serial(self, *args, timeout=60):
        serial = self.device_serial.get()
        cmd = [self.get_fastboot()]
        if serial and serial != "No device":
            cmd += ["-s", serial]
        cmd += list(args)
        return self.run_cmd(cmd, timeout=timeout)

    def mtk_cmd(self, *args, timeout=120):
        cmd = self.get_mtk() + list(args)
        return self.run_cmd(cmd, timeout=timeout)

    def mtk_cmd_live(self, *args, callback=None):
        cmd = self.get_mtk() + list(args)
        self.run_cmd_live(cmd, callback)

    def edl_cmd(self, *args, timeout=120):
        cmd = self.get_edl() + list(args)
        return self.run_cmd(cmd, timeout=timeout)

    def threaded(self, func, *args, **kwargs):
        threading.Thread(target=func, args=args, kwargs=kwargs, daemon=True).start()

    # ──────────────────────────────────────────────────────
    #  LOGGING
    # ──────────────────────────────────────────────────────
    def log(self, message, level="info"):
        timestamp = datetime.now().strftime("%H:%M:%S")
        entry = f"[{timestamp}] {message}"
        self.log_buffer.append((entry, level))
        try:
            self.console.configure(state="normal")
            self.console.insert(tk.END, entry + "\n", level)
            self.console.see(tk.END)
            self.console.configure(state="disabled")
        except Exception:
            pass

    def clear_log(self):
        try:
            self.console.configure(state="normal")
            self.console.delete("1.0", tk.END)
            self.console.configure(state="disabled")
            self.log_buffer.clear()
        except Exception:
            pass

    def save_log(self):
        path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text", "*.txt"), ("All", "*.*")],
            initialfile=f"aut_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
        )
        if path:
            try:
                with open(path, "w", encoding="utf-8") as f:
                    for entry, _ in self.log_buffer:
                        f.write(entry + "\n")
                self.log(f"Log saved: {path}", "success")
            except Exception as e:
                self.log(f"Save failed: {e}", "error")

    # ──────────────────────────────────────────────────────
    #  STYLES
    # ──────────────────────────────────────────────────────
    def setup_styles(self):
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.style.configure(
            ".",
            background=DARK_BG,
            foreground=DARK_FG,
            fieldbackground=DARK_ENTRY,
            borderwidth=0,
        )
        self.style.configure("TFrame", background=DARK_BG)
        self.style.configure(
            "TLabel", background=DARK_BG, foreground=DARK_FG, font=("Segoe UI", 10)
        )
        self.style.configure(
            "TButton",
            background=DARK_BTN,
            foreground=DARK_BTN_FG,
            font=("Segoe UI", 9),
            padding=(10, 5),
            borderwidth=0,
        )
        self.style.map(
            "TButton",
            background=[("active", DARK_HIGHLIGHT), ("pressed", DARK_ACCENT)],
            foreground=[("active", DARK_FG)],
        )
        self.style.configure(
            "Accent.TButton",
            background=DARK_ACCENT,
            foreground="#1e1e2e",
            font=("Segoe UI", 10, "bold"),
        )
        self.style.map(
            "Accent.TButton", background=[("active", "#74c7ec"), ("pressed", "#89dceb")]
        )
        self.style.configure(
            "Danger.TButton",
            background=DARK_ERROR,
            foreground="#1e1e2e",
            font=("Segoe UI", 9, "bold"),
        )
        self.style.map("Danger.TButton", background=[("active", "#eba0ac")])
        self.style.configure(
            "Success.TButton",
            background=DARK_SUCCESS,
            foreground="#1e1e2e",
            font=("Segoe UI", 9, "bold"),
        )
        self.style.map("Success.TButton", background=[("active", "#94e2d5")])
        self.style.configure(
            "Warning.TButton",
            background=DARK_WARNING,
            foreground="#1e1e2e",
            font=("Segoe UI", 9),
        )
        self.style.configure(
            "Purple.TButton",
            background=DARK_PURPLE,
            foreground="#1e1e2e",
            font=("Segoe UI", 9, "bold"),
        )
        self.style.map("Purple.TButton", background=[("active", "#b4befe")])
        self.style.configure(
            "Teal.TButton",
            background=DARK_TEAL,
            foreground="#1e1e2e",
            font=("Segoe UI", 9, "bold"),
        )
        self.style.configure("TNotebook", background=DARK_BG, borderwidth=0)
        self.style.configure(
            "TNotebook.Tab",
            background=DARK_TAB,
            foreground=DARK_FG,
            font=("Segoe UI", 9),
            padding=(10, 5),
        )
        self.style.map(
            "TNotebook.Tab",
            background=[("selected", DARK_ACCENT)],
            foreground=[("selected", "#1e1e2e")],
        )
        self.style.configure(
            "TEntry",
            fieldbackground=DARK_ENTRY,
            foreground=DARK_FG,
            insertcolor=DARK_FG,
            borderwidth=1,
        )
        self.style.configure(
            "TCombobox",
            fieldbackground=DARK_ENTRY,
            foreground=DARK_FG,
            selectbackground=DARK_ACCENT,
        )
        self.style.configure(
            "TLabelframe",
            background=DARK_FRAME,
            foreground=DARK_ACCENT,
            font=("Segoe UI", 10, "bold"),
        )
        self.style.configure(
            "TLabelframe.Label", background=DARK_FRAME, foreground=DARK_ACCENT
        )
        self.style.configure("TCheckbutton", background=DARK_BG, foreground=DARK_FG)
        self.style.configure("TRadiobutton", background=DARK_BG, foreground=DARK_FG)
        self.style.configure(
            "Treeview",
            background=DARK_ENTRY,
            foreground=DARK_FG,
            fieldbackground=DARK_ENTRY,
            borderwidth=0,
            font=("Consolas", 9),
        )
        self.style.configure(
            "Treeview.Heading",
            background=DARK_BTN,
            foreground=DARK_FG,
            font=("Segoe UI", 9, "bold"),
        )
        self.style.map(
            "Treeview",
            background=[("selected", DARK_ACCENT)],
            foreground=[("selected", "#1e1e2e")],
        )
        self.style.configure(
            "TProgressbar", background=DARK_ACCENT, troughcolor=DARK_ENTRY
        )
        self.style.configure(
            "Header.TLabel",
            font=("Segoe UI", 12, "bold"),
            foreground=DARK_ACCENT,
            background=DARK_BG,
        )
        self.style.configure(
            "Status.TLabel",
            font=("Consolas", 9),
            foreground=DARK_SUCCESS,
            background=DARK_FRAME,
        )
        self.style.configure("Small.TButton", font=("Segoe UI", 8), padding=(6, 3))
        self.style.configure("Card.TFrame", background=DARK_FRAME)

    # ──────────────────────────────────────────────────────
    #  BUILD UI
    # ──────────────────────────────────────────────────────
    def build_ui(self):
        self.build_top_bar()
        self.paned = ttk.PanedWindow(self.root, orient=tk.VERTICAL)
        self.paned.pack(fill=tk.BOTH, expand=True, padx=5, pady=(0, 5))

        nb_frame = ttk.Frame(self.paned)
        self.paned.add(nb_frame, weight=3)
        self.notebook = ttk.Notebook(nb_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)

        console_frame = ttk.Frame(self.paned)
        self.paned.add(console_frame, weight=1)
        self.build_console(console_frame)

        # All tabs
        self.build_tab_device()  # 📱 Device Info
        self.build_tab_adb()  # 🔧 ADB
        self.build_tab_fastboot()  # ⚡ Fastboot
        self.build_tab_flash()  # 💾 Flash
        self.build_tab_bootloader()  # 🔓 Bootloader
        self.build_tab_frp()  # 🛡️ FRP
        self.build_tab_apps()  # 📦 Apps
        self.build_tab_files()  # 📁 Files
        self.build_tab_mtk()  # 🔧 MTK BROM
        self.build_tab_edl()  # ⚡ Qualcomm EDL
        self.build_tab_samsung()  # 📱 Samsung
        self.build_tab_xiaomi()  # 📱 Xiaomi
        self.build_tab_logcat()  # 📋 Logcat
        self.build_tab_partitions()  # 💿 Partitions
        self.build_tab_security()  # 🔐 Security
        self.build_tab_advanced()  # 🔧 Advanced
        self.build_tab_network()  # 🌐 Network
        self.build_tab_performance()  # ⚙️ Performance
        self.build_tab_backup()  # 💾 Backup
        self.build_tab_toolkit()  # 🧰 Toolkit
        self.build_tab_settings()  # ⚙️ Settings

        self.log(f"[INIT] {APP_TITLE} loaded — {self.func_count}+ functions", "success")

    def build_top_bar(self):
        bar = ttk.Frame(self.root, style="Card.TFrame")
        bar.pack(fill=tk.X, padx=5, pady=5)
        bar.configure(padding=8)

        ttk.Label(
            bar,
            text="🔓 ADVANCED UNLOCK TOOL v8.3 Ultra",
            font=("Segoe UI", 13, "bold"),
            foreground=DARK_ACCENT,
            background=DARK_FRAME,
        ).pack(side=tk.LEFT, padx=(5, 20))

        sf = ttk.Frame(bar, style="Card.TFrame")
        sf.pack(side=tk.LEFT, padx=10)
        for i, (lbl, var, clr) in enumerate(
            [
                ("Device:", self.device_serial, DARK_ACCENT),
                ("Status:", self.device_status, DARK_SUCCESS),
                ("Mode:", self.device_mode, DARK_WARNING),
            ]
        ):
            ttk.Label(sf, text=lbl, background=DARK_FRAME, foreground=DARK_FG).grid(
                row=0, column=i * 2, sticky="w"
            )
            l = ttk.Label(
                sf,
                textvariable=var,
                font=("Consolas", 10, "bold"),
                foreground=clr,
                background=DARK_FRAME,
            )
            l.grid(row=0, column=i * 2 + 1, padx=(3, 12), sticky="w")
            if lbl == "Status:":
                self.lbl_status = l
            elif lbl == "Mode:":
                self.lbl_mode = l

        bf = ttk.Frame(bar, style="Card.TFrame")
        bf.pack(side=tk.RIGHT)
        ttk.Button(
            bf,
            text="🔄 Refresh",
            command=lambda: self.threaded(self.refresh_device),
            style="Small.TButton",
        ).pack(side=tk.LEFT, padx=2)
        ttk.Button(
            bf, text="🗑 Clear", command=self.clear_log, style="Small.TButton"
        ).pack(side=tk.LEFT, padx=2)
        ttk.Button(
            bf, text="💾 Save Log", command=self.save_log, style="Small.TButton"
        ).pack(side=tk.LEFT, padx=2)

    def build_console(self, parent):
        ttk.Label(parent, text="📋 Console Output", style="Header.TLabel").pack(
            anchor="w", padx=5, pady=(5, 2)
        )
        self.console = scrolledtext.ScrolledText(
            parent,
            height=10,
            bg="#11111b",
            fg=DARK_FG,
            font=("Consolas", 9),
            insertbackground=DARK_FG,
            selectbackground=DARK_ACCENT,
            wrap=tk.WORD,
            state="disabled",
            borderwidth=0,
            relief="flat",
        )
        self.console.pack(fill=tk.BOTH, expand=True, padx=5, pady=(0, 5))
        for tag, color in [
            ("info", DARK_FG),
            ("success", DARK_SUCCESS),
            ("error", DARK_ERROR),
            ("warning", DARK_WARNING),
            ("output", "#b4befe"),
            ("cmd", DARK_ACCENT),
            ("mtk", DARK_PURPLE),
            ("edl", DARK_TEAL),
        ]:
            self.console.tag_configure(tag, foreground=color)

    def make_scrollable(self, parent):
        canvas = tk.Canvas(parent, bg=DARK_BG, highlightthickness=0)
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        frame = ttk.Frame(canvas)
        frame.bind(
            "<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        canvas.create_window((0, 0), window=frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        def _wheel(event):
            canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

        canvas.bind_all("<MouseWheel>", _wheel, add="+")
        return frame

    def make_group(self, parent, title, row=0, col=0, colspan=1, rowspan=1):
        lf = ttk.LabelFrame(parent, text=f" {title} ", padding=8)
        lf.grid(
            row=row,
            column=col,
            columnspan=colspan,
            rowspan=rowspan,
            padx=5,
            pady=5,
            sticky="nsew",
        )
        return lf

    def _fc(self):
        """Function counter"""
        self.func_count += 1

    def _btn(self, parent, text, command, style=None, width=None, **grid):
        """Create button and count function"""
        self._fc()
        kw = {}
        if style:
            kw["style"] = style
        if width:
            kw["width"] = width
        btn = ttk.Button(parent, text=text, command=command, **kw)
        if grid:
            btn.grid(**grid)
        return btn

    # ──────────────────────────────────────────────────────
    #  TAB: DEVICE INFO
    # ──────────────────────────────────────────────────────
    def build_tab_device(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=" 📱 Device ")
        c = self.make_scrollable(tab)
        c.columnconfigure((0, 1), weight=1)

        g = self.make_group(c, "📋 Device Properties", 0, 0, 2)
        self.device_tree = ttk.Treeview(
            g, columns=("Property", "Value"), show="headings", height=12
        )
        self.device_tree.heading("Property", text="Property")
        self.device_tree.heading("Value", text="Value")
        self.device_tree.column("Property", width=250)
        self.device_tree.column("Value", width=500)
        self.device_tree.pack(fill=tk.BOTH, expand=True, pady=(0, 5))

        bf = ttk.Frame(g)
        bf.pack(fill=tk.X)
        for txt, cmd in [
            ("🔄 Full Info", lambda: self.threaded(self.get_device_info)),
            ("📱 Basic", lambda: self.threaded(self.get_basic_info)),
            ("🔋 Battery", lambda: self.threaded(self.get_battery_info)),
            ("💾 Storage", lambda: self.threaded(self.get_storage_info)),
            ("🖥 Display", lambda: self.threaded(self.get_display_info)),
            ("📡 CPU/Mem", lambda: self.threaded(self.get_cpu_mem_info)),
            ("🔑 Security", lambda: self.threaded(self.get_security_info)),
            ("📄 All Props", lambda: self.threaded(self.get_all_props)),
            ("📶 Radio", lambda: self.threaded(self.get_radio_info)),
            ("🌡 Thermal", lambda: self.threaded(self.get_thermal_info)),
        ]:
            self._btn(bf, txt, cmd).pack(side=tk.LEFT, padx=2)

        g2 = self.make_group(c, "⚡ Quick Getprop", 1, 0, 2)
        qf = ttk.Frame(g2)
        qf.pack(fill=tk.X)
        quick_props = [
            ("Serial", "ro.serialno"),
            ("Android Ver", "ro.build.version.release"),
            ("SDK", "ro.build.version.sdk"),
            ("Build", "ro.build.display.id"),
            ("Model", "ro.product.model"),
            ("Manufacturer", "ro.product.manufacturer"),
            ("Hardware", "ro.hardware"),
            ("Bootloader", "ro.bootloader"),
            ("Baseband", "gsm.version.baseband"),
            ("Kernel", lambda: self.adb_serial("shell", "cat", "/proc/version")),
            ("Uptime", lambda: self.adb_serial("shell", "uptime")),
            (
                "MAC",
                lambda: self.adb_serial("shell", "cat", "/sys/class/net/wlan0/address"),
            ),
            (
                "IMEI",
                lambda: self.adb_serial(
                    "shell", "service", "call", "iphonesubinfo", "1"
                ),
            ),
            ("IP", lambda: self.adb_serial("shell", "ip", "route")),
            ("SELinux", lambda: self.adb_serial("shell", "getenforce")),
            ("Crypto", "ro.crypto.state"),
            ("Treble", "ro.treble.enabled"),
            ("A/B", "ro.build.ab_update"),
            ("Chipset", "ro.board.platform"),
            ("Dynamic Parts", "ro.boot.dynamic_partitions"),
        ]
        for i, item in enumerate(quick_props):
            txt = item[0]
            if isinstance(item[1], str):
                prop = item[1]
                cmd = lambda p=prop: self.threaded(
                    lambda: self.adb_serial("shell", "getprop", p)
                )
            else:
                cmd = lambda f=item[1]: self.threaded(f)
            self._btn(qf, txt, cmd, width=14).grid(
                row=i // 5, column=i % 5, padx=2, pady=1, sticky="ew"
            )
        for col in range(5):
            qf.columnconfigure(col, weight=1)

    def get_device_info(self):
        self.device_tree.delete(*self.device_tree.get_children())
        props = [
            ("Model", "ro.product.model"),
            ("Brand", "ro.product.brand"),
            ("Manufacturer", "ro.product.manufacturer"),
            ("Device", "ro.product.device"),
            ("Board", "ro.product.board"),
            ("Hardware", "ro.hardware"),
            ("Platform", "ro.board.platform"),
            ("Android Version", "ro.build.version.release"),
            ("SDK Level", "ro.build.version.sdk"),
            ("Security Patch", "ro.build.version.security_patch"),
            ("Build ID", "ro.build.id"),
            ("Build Display", "ro.build.display.id"),
            ("Build Type", "ro.build.type"),
            ("Build Fingerprint", "ro.build.fingerprint"),
            ("Bootloader", "ro.bootloader"),
            ("Baseband", "gsm.version.baseband"),
            ("Serial", "ro.serialno"),
            ("Encryption", "ro.crypto.state"),
            ("USB Config", "sys.usb.config"),
            ("Timezone", "persist.sys.timezone"),
            ("AB Update", "ro.build.ab_update"),
            ("Treble", "ro.treble.enabled"),
            ("Dynamic Parts", "ro.boot.dynamic_partitions"),
            ("SAR", "ro.build.system_root_image"),
            ("First API", "ro.product.first_api_level"),
            ("VNDK", "ro.vndk.version"),
        ]
        for name, prop in props:
            ok, val = self.adb_serial("shell", "getprop", prop)
            if ok and val:
                self.device_tree.insert("", tk.END, values=(name, val))
        for cmd_name, shell_cmd in [
            ("Kernel", ["cat", "/proc/version"]),
            ("SELinux", ["getenforce"]),
            ("Uptime", ["uptime"]),
        ]:
            ok, val = self.adb_serial("shell", *shell_cmd)
            if ok and val:
                self.device_tree.insert("", tk.END, values=(cmd_name, val[:120]))
        self.log("Device info loaded", "success")

    def get_basic_info(self):
        for p in [
            "ro.product.model",
            "ro.product.brand",
            "ro.build.version.release",
            "ro.build.version.sdk",
            "ro.serialno",
            "ro.bootloader",
        ]:
            self.adb_serial("shell", "getprop", p)

    def get_battery_info(self):
        self.adb_serial("shell", "dumpsys", "battery")

    def get_storage_info(self):
        self.adb_serial("shell", "df", "-h")

    def get_display_info(self):
        self.adb_serial("shell", "wm", "size")
        self.adb_serial("shell", "wm", "density")

    def get_cpu_mem_info(self):
        self.adb_serial("shell", "cat", "/proc/cpuinfo")
        self.adb_serial("shell", "cat", "/proc/meminfo")

    def get_security_info(self):
        for p in ["ro.build.version.security_patch", "ro.crypto.state"]:
            self.adb_serial("shell", "getprop", p)
        self.adb_serial("shell", "getenforce")

    def get_all_props(self):
        self.adb_serial("shell", "getprop", timeout=15)

    def get_radio_info(self):
        self.adb_serial("shell", "dumpsys", "telephony.registry", timeout=15)

    def get_thermal_info(self):
        self.adb_serial("shell", "dumpsys", "thermalservice", timeout=10)

    # ──────────────────────────────────────────────────────
    #  TAB: ADB
    # ──────────────────────────────────────────────────────
    def build_tab_adb(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=" 🔧 ADB ")
        c = self.make_scrollable(tab)
        c.columnconfigure((0, 1), weight=1)

        # Reboot
        g = self.make_group(c, "🔄 Reboot Options", 0, 0)
        for i, (name, mode) in enumerate(REBOOT_MODES_ADB.items()):
            cmd = lambda m=mode: self.threaded(self._adb_reboot, m)
            self._btn(g, name, cmd, width=24).grid(
                row=i // 2, column=i % 2, padx=3, pady=2, sticky="ew"
            )

        # Server
        g2 = self.make_group(c, "⚙️ ADB Server", 0, 1)
        for i, (txt, cmd) in enumerate(
            [
                (
                    "Start Server",
                    lambda: self.threaded(lambda: self.adb("start-server")),
                ),
                ("Kill Server", lambda: self.threaded(lambda: self.adb("kill-server"))),
                ("Reconnect", lambda: self.threaded(lambda: self.adb("reconnect"))),
                (
                    "Devices -l",
                    lambda: self.threaded(lambda: self.adb("devices", "-l")),
                ),
                ("Version", lambda: self.threaded(lambda: self.adb("version"))),
                (
                    "Reconnect Offline",
                    lambda: self.threaded(lambda: self.adb("reconnect", "offline")),
                ),
            ]
        ):
            self._btn(g2, txt, cmd, width=20).grid(
                row=i // 2, column=i % 2, padx=3, pady=2, sticky="ew"
            )

        # Shell
        g3 = self.make_group(c, "💻 ADB Shell", 1, 0, 2)
        sf = ttk.Frame(g3)
        sf.pack(fill=tk.X, pady=3)
        ttk.Label(sf, text="$").pack(side=tk.LEFT, padx=5)
        self.adb_shell_entry = ttk.Entry(sf, width=70, font=("Consolas", 10))
        self.adb_shell_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self.adb_shell_entry.bind(
            "<Return>", lambda e: self.threaded(self.run_adb_shell)
        )
        self._btn(
            sf,
            "▶ Run",
            lambda: self.threaded(self.run_adb_shell),
            style="Accent.TButton",
        ).pack(side=tk.LEFT, padx=3)
        self._btn(
            sf,
            "▶ Root",
            lambda: self.threaded(self.run_adb_shell_root),
            style="Warning.TButton",
        ).pack(side=tk.LEFT, padx=3)

        # Common
        g4 = self.make_group(c, "📌 Common Commands", 2, 0, 2)
        cmds = [
            ("Remount", lambda: self.adb_serial("remount")),
            ("Root", lambda: self.adb_serial("root")),
            ("Unroot", lambda: self.adb_serial("unroot")),
            ("Disable Verity", lambda: self.adb_serial("disable-verity")),
            ("Enable Verity", lambda: self.adb_serial("enable-verity")),
            ("Wait Device", lambda: self.adb_serial("wait-for-device")),
            ("Get State", lambda: self.adb_serial("get-state")),
            ("Get Devpath", lambda: self.adb_serial("get-devpath")),
            ("Get Serial", lambda: self.adb_serial("get-serialno")),
            ("USB Mode", lambda: self.adb_serial("usb")),
            ("Jdwp", lambda: self.adb_serial("jdwp")),
            ("Bugreport", self.generate_bugreport),
            ("Logcat 5s", self.quick_logcat),
            ("Dmesg", lambda: self.adb_serial("shell", "dmesg", timeout=10)),
            (
                "List Parts",
                lambda: self.adb_serial("shell", "ls", "-la", "/dev/block/by-name/"),
            ),
            ("Mount", lambda: self.adb_serial("shell", "mount")),
            ("PS", lambda: self.adb_serial("shell", "ps", "-A")),
            ("Top", lambda: self.adb_serial("shell", "top", "-bn1", "-n5")),
            ("Free", lambda: self.adb_serial("shell", "free", "-h")),
            ("ID (whoami)", lambda: self.adb_serial("shell", "id")),
            ("Date", lambda: self.adb_serial("shell", "date")),
            ("Uname", lambda: self.adb_serial("shell", "uname", "-a")),
            ("Env", lambda: self.adb_serial("shell", "env")),
            ("Lsmod", lambda: self.adb_serial("shell", "lsmod")),
            ("Lsusb", lambda: self.adb_serial("shell", "lsusb")),
        ]
        for i, (txt, cmd) in enumerate(cmds):
            self._btn(g4, txt, lambda c=cmd: self.threaded(c), width=15).grid(
                row=i // 5, column=i % 5, padx=2, pady=2, sticky="ew"
            )
        for col in range(5):
            g4.columnconfigure(col, weight=1)

        # Key Events
        g5 = self.make_group(c, "🎮 Key Events", 3, 0, 2)
        kf = ttk.Frame(g5)
        kf.pack(fill=tk.X)
        for i, (name, code) in enumerate(KEY_EVENTS.items()):
            self._btn(
                kf,
                name,
                lambda c=code: self.threaded(
                    lambda: self.adb_serial("shell", "input", "keyevent", c)
                ),
                style="Small.TButton",
                width=14,
            ).grid(row=i // 7, column=i % 7, padx=1, pady=1)
        for col in range(7):
            kf.columnconfigure(col, weight=1)

        # Input
        g6 = self.make_group(c, "⌨️ Input", 4, 0, 2)
        inf = ttk.Frame(g6)
        inf.pack(fill=tk.X)
        ttk.Label(inf, text="Text:").pack(side=tk.LEFT)
        self.input_text_entry = ttk.Entry(inf, width=40)
        self.input_text_entry.pack(side=tk.LEFT, padx=5)
        self._btn(inf, "Send", lambda: self.threaded(self.send_input_text)).pack(
            side=tk.LEFT, padx=2
        )
        self._btn(inf, "Tap", self.input_tap).pack(side=tk.LEFT, padx=2)
        self._btn(inf, "Swipe", self.input_swipe).pack(side=tk.LEFT, padx=2)
        self._btn(inf, "Long Press", self.input_long_press).pack(side=tk.LEFT, padx=2)
        self._btn(inf, "Pinch", self.input_pinch).pack(side=tk.LEFT, padx=2)

    def _adb_reboot(self, mode):
        if mode:
            self.adb_serial("reboot", mode)
        else:
            self.adb_serial("reboot")

    def run_adb_shell(self):
        cmd = self.adb_shell_entry.get().strip()
        if cmd:
            self.adb_serial("shell", *cmd.split(), timeout=30)

    def run_adb_shell_root(self):
        cmd = self.adb_shell_entry.get().strip()
        if cmd:
            self.adb_serial("shell", "su", "-c", cmd, timeout=30)

    def generate_bugreport(self):
        path = filedialog.askdirectory(title="Save bugreport to...")
        if path:
            self.adb_serial("bugreport", path, timeout=120)

    def quick_logcat(self):
        self.adb_serial("logcat", "-d", "-t", "100", timeout=15)

    def send_input_text(self):
        text = self.input_text_entry.get()
        if text:
            safe = text.replace(" ", "%s").replace("'", "\\'")
            self.adb_serial("shell", "input", "text", safe)

    def input_tap(self):
        coords = simpledialog.askstring("Tap", "x y:", parent=self.root)
        if coords:
            p = coords.strip().split()
            if len(p) == 2:
                self.threaded(
                    lambda: self.adb_serial("shell", "input", "tap", p[0], p[1])
                )

    def input_swipe(self):
        coords = simpledialog.askstring("Swipe", "x1 y1 x2 y2 [ms]:", parent=self.root)
        if coords:
            p = coords.strip().split()
            if len(p) >= 4:
                self.threaded(lambda: self.adb_serial("shell", "input", "swipe", *p))

    def input_long_press(self):
        coords = simpledialog.askstring("Long Press", "x y [ms]:", parent=self.root)
        if coords:
            p = coords.strip().split()
            if len(p) >= 2:
                dur = p[2] if len(p) > 2 else "1500"
                self.threaded(
                    lambda: self.adb_serial(
                        "shell", "input", "swipe", p[0], p[1], p[0], p[1], dur
                    )
                )

    def input_pinch(self):
        self.log("Pinch requires 2-finger gesture via 'input motionevent'", "info")

    # ──────────────────────────────────────────────────────
    #  TAB: FASTBOOT
    # ──────────────────────────────────────────────────────
    def build_tab_fastboot(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=" ⚡ Fastboot ")
        c = self.make_scrollable(tab)
        c.columnconfigure((0, 1), weight=1)

        g = self.make_group(c, "🔄 Reboot", 0, 0)
        for i, (name, mode) in enumerate(REBOOT_MODES_FASTBOOT.items()):
            cmd = lambda m=mode: self.threaded(self._fb_reboot, m)
            self._btn(g, name, cmd, width=18).grid(
                row=i // 2, column=i % 2, padx=3, pady=2, sticky="ew"
            )

        g2 = self.make_group(c, "ℹ️ Info / Getvar", 0, 1)
        for i, (txt, cmd) in enumerate(
            [
                ("Devices", lambda: self.fastboot("devices")),
                ("All Vars", lambda: self.fastboot_serial("getvar", "all")),
                ("Serial", lambda: self.fastboot_serial("getvar", "serialno")),
                ("Product", lambda: self.fastboot_serial("getvar", "product")),
                ("Slot", lambda: self.fastboot_serial("getvar", "current-slot")),
                ("Unlocked", lambda: self.fastboot_serial("getvar", "unlocked")),
                ("Secure", lambda: self.fastboot_serial("getvar", "secure")),
                ("Battery", lambda: self.fastboot_serial("getvar", "battery-voltage")),
                ("Max DL", lambda: self.fastboot_serial("getvar", "max-download-size")),
                ("Anti-RB", lambda: self.fastboot_serial("getvar", "anti-rollback")),
                ("Version", lambda: self.fastboot_serial("getvar", "version")),
                ("Variant", lambda: self.fastboot_serial("getvar", "variant")),
            ]
        ):
            self._btn(g2, txt, lambda c=cmd: self.threaded(c), width=16).grid(
                row=i // 3, column=i % 3, padx=2, pady=2, sticky="ew"
            )

        g3 = self.make_group(c, "💾 Flash Partition", 1, 0, 2)
        ff = ttk.Frame(g3)
        ff.pack(fill=tk.X, pady=3)
        ttk.Label(ff, text="Partition:").pack(side=tk.LEFT, padx=5)
        self.fb_partition = ttk.Combobox(ff, values=PARTITIONS, width=15)
        self.fb_partition.pack(side=tk.LEFT, padx=5)
        self.fb_partition.set("boot")
        ttk.Label(ff, text="Image:").pack(side=tk.LEFT, padx=5)
        self.fb_image_path = ttk.Entry(ff, width=40)
        self.fb_image_path.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        self._btn(ff, "📂", self.browse_fb_image, width=3).pack(side=tk.LEFT)
        self._btn(
            ff, "⚡Flash", lambda: self.threaded(self.fb_flash), style="Danger.TButton"
        ).pack(side=tk.LEFT, padx=5)

        ff2 = ttk.Frame(g3)
        ff2.pack(fill=tk.X, pady=3)
        self.fb_slot_var = tk.StringVar(value="current")
        for slot in ["current", "a", "b"]:
            ttk.Radiobutton(
                ff2, text=f"Slot {slot}", variable=self.fb_slot_var, value=slot
            ).pack(side=tk.LEFT, padx=10)
        self.fb_disable_verity = tk.BooleanVar()
        ttk.Checkbutton(
            ff2, text="--disable-verity", variable=self.fb_disable_verity
        ).pack(side=tk.LEFT, padx=10)
        self.fb_disable_verification = tk.BooleanVar()
        ttk.Checkbutton(
            ff2, text="--disable-verification", variable=self.fb_disable_verification
        ).pack(side=tk.LEFT, padx=10)

        g4 = self.make_group(c, "🗑 Erase / Format", 2, 0)
        ef = ttk.Frame(g4)
        ef.pack(fill=tk.X, pady=3)
        ttk.Label(ef, text="Part:").pack(side=tk.LEFT, padx=5)
        self.fb_erase_partition = ttk.Combobox(ef, values=PARTITIONS, width=15)
        self.fb_erase_partition.pack(side=tk.LEFT, padx=5)
        self.fb_erase_partition.set("cache")
        self._btn(
            ef, "🗑 Erase", lambda: self.threaded(self.fb_erase), style="Danger.TButton"
        ).pack(side=tk.LEFT, padx=3)
        self._btn(
            ef,
            "📝 Format",
            lambda: self.threaded(self.fb_format),
            style="Danger.TButton",
        ).pack(side=tk.LEFT, padx=3)
        self._btn(
            ef,
            "🗑 Wipe All (-w)",
            lambda: self.threaded(self.fb_wipe_all),
            style="Danger.TButton",
        ).pack(side=tk.LEFT, padx=3)

        g5 = self.make_group(c, "📌 Commands", 2, 1)
        for i, (txt, cmd) in enumerate(
            [
                ("Active A", lambda: self.fastboot_serial("set_active", "a")),
                ("Active B", lambda: self.fastboot_serial("set_active", "b")),
                ("Continue", lambda: self.fastboot_serial("continue")),
                ("OEM Info", lambda: self.fastboot_serial("oem", "device-info")),
                ("OEM Unlock", lambda: self.fastboot_serial("oem", "unlock")),
                ("OEM Lock", lambda: self.fastboot_serial("oem", "lock")),
                (
                    "Fetch GPT",
                    lambda: self.fastboot_serial("getvar", "partition-size:boot"),
                ),
                ("Flash Raw", self.fb_flash_raw_boot),
            ]
        ):
            self._btn(g5, txt, lambda c=cmd: self.threaded(c), width=14).grid(
                row=i // 2, column=i % 2, padx=2, pady=2, sticky="ew"
            )

        g6 = self.make_group(c, "🚀 Boot Image (Temp)", 3, 0, 2)
        bf = ttk.Frame(g6)
        bf.pack(fill=tk.X)
        ttk.Label(bf, text="Image:").pack(side=tk.LEFT, padx=5)
        self.fb_boot_image = ttk.Entry(bf, width=50)
        self.fb_boot_image.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        self._btn(bf, "📂", lambda: self.browse_file(self.fb_boot_image), width=3).pack(
            side=tk.LEFT
        )
        self._btn(
            bf,
            "🚀 Boot",
            lambda: self.threaded(self.fb_boot_temp),
            style="Success.TButton",
        ).pack(side=tk.LEFT, padx=5)

        g7 = self.make_group(c, "💻 Custom Fastboot", 4, 0, 2)
        cf = ttk.Frame(g7)
        cf.pack(fill=tk.X)
        ttk.Label(cf, text="Args:").pack(side=tk.LEFT, padx=5)
        self.fb_custom_entry = ttk.Entry(cf, width=60, font=("Consolas", 10))
        self.fb_custom_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self._btn(
            cf,
            "▶ Run",
            lambda: self.threaded(self.fb_custom_cmd),
            style="Accent.TButton",
        ).pack(side=tk.LEFT, padx=5)

    def _fb_reboot(self, mode):
        if not mode:
            self.fastboot_serial("reboot")
        elif mode == "edl":
            self.fastboot_serial("oem", "edl")
        elif mode == "fastboot":
            self.fastboot_serial("reboot", "fastboot")
        else:
            self.fastboot_serial("reboot-" + mode)

    def browse_fb_image(self):
        f = filedialog.askopenfilename(
            filetypes=[("Image", "*.img *.bin *.mbn *.elf"), ("All", "*.*")]
        )
        if f:
            self.fb_image_path.delete(0, tk.END)
            self.fb_image_path.insert(0, f)

    def browse_file(self, entry):
        f = filedialog.askopenfilename(filetypes=[("All", "*.*")])
        if f:
            entry.delete(0, tk.END)
            entry.insert(0, f)

    def fb_flash(self):
        part = self.fb_partition.get()
        img = self.fb_image_path.get()
        if not part or not img or not os.path.isfile(img):
            self.log("Select partition and valid image", "error")
            return
        if not messagebox.askyesno("Confirm", f"Flash {img} → {part}?"):
            return
        args = []
        if self.fb_disable_verity.get():
            args.append("--disable-verity")
        if self.fb_disable_verification.get():
            args.append("--disable-verification")
        args.append("flash")
        slot = self.fb_slot_var.get()
        if slot != "current":
            args[-1] = "flash"
            args.append(f"--slot={slot}")
        args += [part, img]
        self.fastboot_serial(*args, timeout=300)

    def fb_erase(self):
        part = self.fb_erase_partition.get()
        if part and messagebox.askyesno("Confirm", f"Erase {part}?"):
            self.fastboot_serial("erase", part)

    def fb_format(self):
        part = self.fb_erase_partition.get()
        if part and messagebox.askyesno("Confirm", f"Format {part}?"):
            self.fastboot_serial("format", part)

    def fb_wipe_all(self):
        if messagebox.askyesno("⚠️ DANGER", "Wipe ALL data? This erases userdata!"):
            self.fastboot_serial("-w")

    def fb_flash_raw_boot(self):
        f = filedialog.askopenfilename(filetypes=[("Image", "*.img")])
        if f:
            self.fastboot_serial("flash:raw", "boot", f, timeout=120)

    def fb_boot_temp(self):
        img = self.fb_boot_image.get()
        if img and os.path.isfile(img):
            self.fastboot_serial("boot", img, timeout=120)
        else:
            self.log("Select valid boot image", "error")

    def fb_custom_cmd(self):
        args = self.fb_custom_entry.get().strip().split()
        if args:
            self.fastboot_serial(*args, timeout=120)

    # ──────────────────────────────────────────────────────
    #  TAB: FLASH
    # ──────────────────────────────────────────────────────
    def build_tab_flash(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=" 💾 Flash ")
        c = self.make_scrollable(tab)
        c.columnconfigure((0, 1), weight=1)

        g = self.make_group(c, "📦 Batch Flash (Fastboot)", 0, 0, 2)
        ttk.Label(g, text="Directory with .img files:").pack(anchor="w")
        ff = ttk.Frame(g)
        ff.pack(fill=tk.X, pady=5)
        self.flash_dir_entry = ttk.Entry(ff, width=60)
        self.flash_dir_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self._btn(ff, "📂 Browse", self.browse_flash_dir).pack(side=tk.LEFT, padx=5)
        self.flash_files_frame = ttk.Frame(g)
        self.flash_files_frame.pack(fill=tk.BOTH, expand=True)
        self.flash_checkvars = {}
        bf = ttk.Frame(g)
        bf.pack(fill=tk.X, pady=5)
        self._btn(bf, "✅ All", self.flash_select_all).pack(side=tk.LEFT, padx=3)
        self._btn(bf, "❌ None", self.flash_deselect_all).pack(side=tk.LEFT, padx=3)
        self._btn(bf, "🔄 Scan", self.scan_flash_dir).pack(side=tk.LEFT, padx=3)
        self._btn(
            bf,
            "⚡ FLASH SELECTED",
            lambda: self.threaded(self.batch_flash),
            style="Danger.TButton",
        ).pack(side=tk.RIGHT, padx=5)
        self._btn(
            bf,
            "⚡ Flash + Reboot",
            lambda: self.threaded(self.batch_flash_reboot),
            style="Danger.TButton",
        ).pack(side=tk.RIGHT, padx=5)

        g2 = self.make_group(c, "📥 ADB Sideload", 1, 0)
        sf = ttk.Frame(g2)
        sf.pack(fill=tk.X, pady=3)
        ttk.Label(sf, text="ZIP:").pack(side=tk.LEFT, padx=5)
        self.sideload_path = ttk.Entry(sf, width=35)
        self.sideload_path.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self._btn(sf, "📂", lambda: self.browse_file(self.sideload_path), width=3).pack(
            side=tk.LEFT
        )
        self._btn(
            sf,
            "📥 Sideload",
            lambda: self.threaded(self.adb_sideload),
            style="Accent.TButton",
        ).pack(side=tk.LEFT, padx=5)

        g3 = self.make_group(c, "📦 Fastboot Update", 1, 1)
        uf = ttk.Frame(g3)
        uf.pack(fill=tk.X, pady=3)
        ttk.Label(uf, text="ZIP:").pack(side=tk.LEFT, padx=5)
        self.update_path = ttk.Entry(uf, width=35)
        self.update_path.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self._btn(uf, "📂", lambda: self.browse_file(self.update_path), width=3).pack(
            side=tk.LEFT
        )
        self._btn(
            uf,
            "📦 Update",
            lambda: self.threaded(self.fb_update),
            style="Accent.TButton",
        ).pack(side=tk.LEFT, padx=5)

        g4 = self.make_group(c, "🔧 Flash Recovery", 2, 0)
        rf = ttk.Frame(g4)
        rf.pack(fill=tk.X, pady=3)
        self.recovery_path = ttk.Entry(rf, width=35)
        self.recovery_path.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self._btn(rf, "📂", lambda: self.browse_file(self.recovery_path), width=3).pack(
            side=tk.LEFT
        )
        rf2 = ttk.Frame(g4)
        rf2.pack(fill=tk.X, pady=3)
        self._btn(
            rf2,
            "Flash Recovery",
            lambda: self.threaded(self.flash_recovery),
            style="Accent.TButton",
        ).pack(side=tk.LEFT, padx=3)
        self._btn(
            rf2,
            "Boot (temp)",
            lambda: self.threaded(self.boot_recovery_temp),
            style="Success.TButton",
        ).pack(side=tk.LEFT, padx=3)

        g5 = self.make_group(c, "🔓 vbmeta", 2, 1)
        vf = ttk.Frame(g5)
        vf.pack(fill=tk.X, pady=3)
        self.vbmeta_path = ttk.Entry(vf, width=35)
        self.vbmeta_path.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self._btn(vf, "📂", lambda: self.browse_file(self.vbmeta_path), width=3).pack(
            side=tk.LEFT
        )
        self._btn(
            g5,
            "Flash vbmeta (patched)",
            lambda: self.threaded(self.flash_vbmeta_patched),
            style="Warning.TButton",
        ).pack(fill=tk.X, pady=3)
        self._btn(
            g5,
            "Flash empty vbmeta",
            lambda: self.threaded(self.flash_vbmeta_empty),
            style="Warning.TButton",
        ).pack(fill=tk.X, pady=3)

        g6 = self.make_group(c, "🌐 Flash GSI", 3, 0, 2)
        ttk.Label(g6, text="Requires: unlocked BL, treble, fastbootd").pack(anchor="w")
        gf = ttk.Frame(g6)
        gf.pack(fill=tk.X, pady=3)
        ttk.Label(gf, text="GSI:").pack(side=tk.LEFT, padx=5)
        self.gsi_path = ttk.Entry(gf, width=50)
        self.gsi_path.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self._btn(gf, "📂", lambda: self.browse_file(self.gsi_path), width=3).pack(
            side=tk.LEFT
        )
        gf2 = ttk.Frame(g6)
        gf2.pack(fill=tk.X, pady=3)
        for txt, cmd in [
            ("1.Fastbootd", lambda: self.fastboot_serial("reboot", "fastboot")),
            (
                "2.Del product",
                lambda: self.fastboot_serial("delete-logical-partition", "product_a"),
            ),
            ("3.Erase sys", lambda: self.fastboot_serial("erase", "system")),
            ("4.Flash GSI", self.flash_gsi),
            ("5.Wipe", lambda: self.fastboot_serial("-w")),
        ]:
            self._btn(
                gf2, txt, lambda c=cmd: self.threaded(c), style="Danger.TButton"
            ).pack(side=tk.LEFT, padx=3)

    def browse_flash_dir(self):
        d = filedialog.askdirectory()
        if d:
            self.flash_dir_entry.delete(0, tk.END)
            self.flash_dir_entry.insert(0, d)
            self.scan_flash_dir()

    def scan_flash_dir(self):
        for w in self.flash_files_frame.winfo_children():
            w.destroy()
        self.flash_checkvars.clear()
        d = self.flash_dir_entry.get()
        if not d or not os.path.isdir(d):
            return
        files = sorted([f for f in os.listdir(d) if f.endswith(".img")])
        for i, f in enumerate(files):
            var = tk.BooleanVar(value=True)
            name = f.replace(".img", "")
            self.flash_checkvars[name] = (var, os.path.join(d, f))
            ttk.Checkbutton(self.flash_files_frame, text=f, variable=var).grid(
                row=i // 4, column=i % 4, sticky="w", padx=5
            )

    def flash_select_all(self):
        for v, _ in self.flash_checkvars.values():
            v.set(True)

    def flash_deselect_all(self):
        for v, _ in self.flash_checkvars.values():
            v.set(False)

    def batch_flash(self):
        selected = [(n, p) for n, (v, p) in self.flash_checkvars.items() if v.get()]
        if not selected:
            self.log("No files selected", "error")
            return
        if not messagebox.askyesno("Confirm", f"Flash {len(selected)} partitions?"):
            return
        self.log(f"=== BATCH FLASH: {len(selected)} ===", "warning")
        for name, path in selected:
            self.log(f"Flashing {name}...", "info")
            ok, _ = self.fastboot_serial("flash", name, path, timeout=300)
            self.log(f"{'✓' if ok else '✗'} {name}", "success" if ok else "error")
            if not ok and not messagebox.askyesno("Error", f"{name} failed. Continue?"):
                break
        self.log("=== BATCH FLASH DONE ===", "success")

    def batch_flash_reboot(self):
        self.batch_flash()
        self.fastboot_serial("reboot")

    def adb_sideload(self):
        path = self.sideload_path.get()
        if path and os.path.isfile(path):
            self.adb_serial("sideload", path, timeout=600)
        else:
            self.log("Select ZIP", "error")

    def fb_update(self):
        path = self.update_path.get()
        if path and os.path.isfile(path):
            if messagebox.askyesno("Confirm", "Flash update package?"):
                self.fastboot_serial("update", path, timeout=600)

    def flash_recovery(self):
        path = self.recovery_path.get()
        if path and os.path.isfile(path):
            self.fastboot_serial("flash", "recovery", path, timeout=120)

    def boot_recovery_temp(self):
        path = self.recovery_path.get()
        if path and os.path.isfile(path):
            self.fastboot_serial("boot", path, timeout=120)

    def flash_vbmeta_patched(self):
        path = self.vbmeta_path.get()
        if path and os.path.isfile(path):
            self.fastboot_serial(
                "--disable-verity", "--disable-verification", "flash", "vbmeta", path
            )

    def flash_vbmeta_empty(self):
        if messagebox.askyesno("Confirm", "Flash empty vbmeta with flags?"):
            # Create a minimal vbmeta with disabled flags
            self.log("Flash empty vbmeta — supply your own image", "warning")

    def flash_gsi(self):
        path = self.gsi_path.get()
        if path and os.path.isfile(path):
            self.fastboot_serial("flash", "system", path, timeout=600)

    # ──────────────────────────────────────────────────────
    #  TAB: BOOTLOADER
    # ──────────────────────────────────────────────────────
    def build_tab_bootloader(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=" 🔓 Bootloader ")
        c = self.make_scrollable(tab)
        c.columnconfigure((0, 1), weight=1)

        g = self.make_group(c, "🔓 Unlock Bootloader", 0, 0)
        ttk.Label(
            g,
            text="⚠️ UNLOCKING WIPES ALL DATA!",
            foreground=DARK_ERROR,
            background=DARK_FRAME,
            font=("Segoe UI", 10, "bold"),
        ).pack(pady=5)
        for txt, args in [
            ("fastboot flashing unlock", ["flashing", "unlock"]),
            ("fastboot oem unlock", ["oem", "unlock"]),
            ("fastboot flashing unlock_critical", ["flashing", "unlock_critical"]),
            ("fastboot oem unlock-go", ["oem", "unlock-go"]),
            ("fastboot oem unlock (token)", ["oem", "unlock"]),
        ]:
            self._btn(
                g,
                txt,
                lambda a=args: self.threaded(
                    lambda: self.fastboot_serial(*a) if self._confirm_unlock() else None
                ),
                style="Danger.TButton",
            ).pack(fill=tk.X, padx=5, pady=2)

        # Unlock with token
        tf = ttk.Frame(g)
        tf.pack(fill=tk.X, pady=3)
        ttk.Label(tf, text="Token file:").pack(side=tk.LEFT, padx=5)
        self.unlock_token_path = ttk.Entry(tf, width=30)
        self.unlock_token_path.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self._btn(
            tf, "📂", lambda: self.browse_file(self.unlock_token_path), width=3
        ).pack(side=tk.LEFT)
        self._btn(
            tf,
            "Unlock w/Token",
            lambda: self.threaded(self.unlock_with_token),
            style="Danger.TButton",
        ).pack(side=tk.LEFT, padx=5)

        g2 = self.make_group(c, "🔒 Lock Bootloader", 0, 1)
        ttk.Label(
            g2,
            text="⚠️ LOCKING WIPES ALL DATA!",
            foreground=DARK_WARNING,
            background=DARK_FRAME,
            font=("Segoe UI", 10, "bold"),
        ).pack(pady=5)
        for txt, args in [
            ("fastboot flashing lock", ["flashing", "lock"]),
            ("fastboot oem lock", ["oem", "lock"]),
            ("fastboot flashing lock_critical", ["flashing", "lock_critical"]),
        ]:
            self._btn(
                g2,
                txt,
                lambda a=args: self.threaded(
                    lambda: self.fastboot_serial(*a) if self._confirm_lock() else None
                ),
                style="Warning.TButton",
            ).pack(fill=tk.X, padx=5, pady=2)

        g3 = self.make_group(c, "ℹ️ Status", 1, 0)
        for txt, cmd in [
            ("Unlock Status", lambda: self.fastboot_serial("getvar", "unlocked")),
            ("OEM Device Info", lambda: self.fastboot_serial("oem", "device-info")),
            ("Secure Boot", lambda: self.fastboot_serial("getvar", "secure")),
            ("Anti-Rollback", lambda: self.fastboot_serial("getvar", "anti-rollback")),
            (
                "Warranty Bit",
                lambda: self.adb_serial("shell", "getprop", "ro.boot.warranty_bit"),
            ),
            (
                "Verified Boot State",
                lambda: self.adb_serial(
                    "shell", "getprop", "ro.boot.verifiedbootstate"
                ),
            ),
        ]:
            self._btn(g3, txt, lambda c=cmd: self.threaded(c)).pack(
                fill=tk.X, padx=5, pady=2
            )

        g4 = self.make_group(c, "📱 OEM Unlock via ADB", 1, 1)
        ttk.Label(
            g4,
            text="Enable OEM unlocking in Dev Options first!",
            foreground=DARK_WARNING,
            background=DARK_FRAME,
        ).pack(pady=3)
        for txt, cmd in [
            (
                "Check OEM Setting",
                lambda: self.adb_serial(
                    "shell", "settings", "get", "global", "oem_unlock_allowed"
                ),
            ),
            (
                "Enable OEM (root)",
                lambda: self.adb_serial(
                    "shell", "settings", "put", "global", "oem_unlock_allowed", "1"
                ),
            ),
            ("Reboot Bootloader", lambda: self.adb_serial("reboot", "bootloader")),
            (
                "Dev Options Check",
                lambda: self.adb_serial(
                    "shell", "settings", "get", "global", "development_settings_enabled"
                ),
            ),
            (
                "Get Unlock Token",
                lambda: self.fastboot_serial("oem", "get_unlock_data"),
            ),
        ]:
            self._btn(g4, txt, lambda c=cmd: self.threaded(c)).pack(
                fill=tk.X, padx=5, pady=2
            )

        g5 = self.make_group(c, "📱 Samsung Specific", 2, 0, 2)
        sf = ttk.Frame(g5)
        sf.pack(fill=tk.X)
        for txt, cmd in [
            ("Reboot Download", lambda: self.adb_serial("reboot", "download")),
            (
                "Knox Status",
                lambda: self.adb_serial("shell", "getprop", "ro.boot.warranty_bit"),
            ),
            (
                "Knox Counter",
                lambda: self.adb_serial("shell", "getprop", "ro.boot.flash.locked"),
            ),
            (
                "Bootloader Info",
                lambda: self.adb_serial("shell", "getprop", "ro.bootloader"),
            ),
        ]:
            self._btn(sf, txt, lambda c=cmd: self.threaded(c)).pack(
                side=tk.LEFT, padx=3, pady=3
            )

    def _confirm_unlock(self):
        return messagebox.askyesno(
            "⚠️ CONFIRM UNLOCK",
            "UNLOCKING WILL:\n• WIPE ALL DATA\n" "• May void warranty\n\nAre you SURE?",
        )

    def _confirm_lock(self):
        return messagebox.askyesno(
            "⚠️ CONFIRM LOCK",
            "LOCKING WILL:\n• WIPE ALL DATA\n"
            "• May brick with custom ROM\n\nAre you SURE?",
        )

    def unlock_with_token(self):
        path = self.unlock_token_path.get()
        if path and os.path.isfile(path):
            self.fastboot_serial("oem", "unlock", path)

    # ──────────────────────────────────────────────────────
    #  TAB: FRP
    # ──────────────────────────────────────────────────────
    def build_tab_frp(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=" 🛡️ FRP ")
        c = self.make_scrollable(tab)
        c.columnconfigure((0, 1), weight=1)

        ttk.Label(
            c,
            text="⚠️ FRP Bypass — Use ONLY on YOUR OWN devices!",
            style="Header.TLabel",
        ).grid(row=0, column=0, columnspan=2, pady=5, padx=10, sticky="w")

        g = self.make_group(c, "📱 ADB Methods", 1, 0)
        methods = [
            (
                "Skip Setup Wizard",
                ["shell", "settings", "put", "global", "device_provisioned", "1"],
            ),
            (
                "User Setup Complete",
                ["shell", "settings", "put", "secure", "user_setup_complete", "1"],
            ),
            (
                "Disable Setup Wizard",
                [
                    "shell",
                    "pm",
                    "disable-user",
                    "--user",
                    "0",
                    "com.google.android.setupwizard",
                ],
            ),
            ("Clear GMS", ["shell", "pm", "clear", "com.google.android.gms"]),
            ("Clear GSF", ["shell", "pm", "clear", "com.google.android.gsf"]),
            (
                "Clear GSF Login",
                ["shell", "pm", "clear", "com.google.android.gsf.login"],
            ),
            (
                "Delete Accounts DB",
                ["shell", "rm", "-f", "/data/system/users/0/accounts_ce.db"],
            ),
            ("Enable ADB", ["shell", "settings", "put", "global", "adb_enabled", "1"]),
            (
                "Open Settings",
                ["shell", "am", "start", "-n", "com.android.settings/.Settings"],
            ),
            (
                "Open Browser",
                [
                    "shell",
                    "am",
                    "start",
                    "-a",
                    "android.intent.action.VIEW",
                    "-d",
                    "https://google.com",
                ],
            ),
            ("Remove Lock Files", None),
            (
                "Open Accounts",
                [
                    "shell",
                    "am",
                    "start",
                    "-n",
                    "com.android.settings/.accounts.AccountSyncSettings",
                ],
            ),
            (
                "Open WiFi",
                [
                    "shell",
                    "am",
                    "start",
                    "-n",
                    "com.android.settings/.wifi.WifiSettings",
                ],
            ),
            (
                "Open Dev Options",
                [
                    "shell",
                    "am",
                    "start",
                    "-n",
                    "com.android.settings/.DevelopmentSettings",
                ],
            ),
        ]
        for i, (txt, args) in enumerate(methods):
            if args is None:
                cmd = lambda: self.threaded(self.remove_screen_lock)
            else:
                cmd = lambda a=args: self.threaded(lambda: self.adb_serial(*a))
            self._btn(g, txt, cmd, width=28).grid(
                row=i // 2, column=i % 2, padx=3, pady=2, sticky="ew"
            )
        g.columnconfigure((0, 1), weight=1)

        g2 = self.make_group(c, "⚡ Fastboot Methods", 1, 1)
        for txt, cmd in [
            ("Erase FRP", lambda: self.fastboot_serial("erase", "frp")),
            ("Erase Config", lambda: self.fastboot_serial("erase", "config")),
            ("Erase Persistent", lambda: self.fastboot_serial("erase", "persistent")),
            ("Erase Userdata", lambda: self.fastboot_serial("erase", "userdata")),
            ("Erase Metadata", lambda: self.fastboot_serial("erase", "metadata")),
            ("Erase Cache", lambda: self.fastboot_serial("erase", "cache")),
            ("Format Userdata", lambda: self.fastboot_serial("format", "userdata")),
        ]:
            self._btn(
                g2,
                txt,
                lambda c=cmd: self.threaded(
                    lambda: c() if messagebox.askyesno("Confirm", f"{txt}?") else None
                ),
                style="Warning.TButton",
            ).pack(fill=tk.X, padx=5, pady=2)

        g3 = self.make_group(c, "🔧 Full Bypass Sequences", 2, 0, 2)
        self._btn(
            g3,
            "🔄 Full FRP Bypass (ADB)",
            lambda: self.threaded(self.full_frp_bypass_adb),
            style="Danger.TButton",
        ).pack(fill=tk.X, padx=5, pady=3)
        self._btn(
            g3,
            "🔄 Full FRP Bypass (Fastboot)",
            lambda: self.threaded(self.full_frp_bypass_fastboot),
            style="Danger.TButton",
        ).pack(fill=tk.X, padx=5, pady=3)
        self._btn(
            g3,
            "🔄 FRP via MTK BROM",
            lambda: self.threaded(self.frp_via_mtk),
            style="Purple.TButton",
        ).pack(fill=tk.X, padx=5, pady=3)

    def remove_screen_lock(self):
        files = [
            "/data/system/locksettings.db",
            "/data/system/locksettings.db-wal",
            "/data/system/locksettings.db-shm",
            "/data/system/gatekeeper.password.key",
            "/data/system/gatekeeper.pattern.key",
            "/data/system/gesture.key",
            "/data/system/password.key",
        ]
        for f in files:
            self.adb_serial("shell", "rm", "-f", f)
        self.log("Lock files removed. Reboot.", "success")

    def full_frp_bypass_adb(self):
        if not messagebox.askyesno("Confirm", "Full FRP bypass via ADB?"):
            return
        self.log("=== FRP BYPASS (ADB) ===", "warning")
        steps = [
            (
                "Disable setup wizard",
                [
                    "shell",
                    "pm",
                    "disable-user",
                    "--user",
                    "0",
                    "com.google.android.setupwizard",
                ],
            ),
            (
                "Device provisioned",
                ["shell", "settings", "put", "global", "device_provisioned", "1"],
            ),
            (
                "User setup complete",
                ["shell", "settings", "put", "secure", "user_setup_complete", "1"],
            ),
            ("Clear GMS", ["shell", "pm", "clear", "com.google.android.gms"]),
            ("Clear GSF", ["shell", "pm", "clear", "com.google.android.gsf"]),
            (
                "Clear GSF login",
                ["shell", "pm", "clear", "com.google.android.gsf.login"],
            ),
        ]
        for name, args in steps:
            self.log(f"Step: {name}", "info")
            self.adb_serial(*args)
            time.sleep(1)
        self.log("FRP bypass complete. Reboot.", "success")

    def full_frp_bypass_fastboot(self):
        if not messagebox.askyesno("Confirm", "Full FRP bypass via Fastboot?"):
            return
        self.log("=== FRP BYPASS (Fastboot) ===", "warning")
        for part in ["frp", "config", "persistent"]:
            self.fastboot_serial("erase", part)
        if messagebox.askyesno("Wipe", "Also wipe userdata?"):
            self.fastboot_serial("erase", "userdata")
            self.fastboot_serial("erase", "cache")
        self.log("FRP bypass done. Reboot.", "success")

    def frp_via_mtk(self):
        if not messagebox.askyesno("MTK", "FRP bypass via MTK BROM?"):
            return
        self.log("=== FRP via MTK BROM ===", "mtk")
        self.mtk_cmd("e", "frp", timeout=60)
        self.mtk_cmd("e", "seccfg", timeout=60)
        self.log("MTK FRP erase done", "success")

    # ──────────────────────────────────────────────────────
    #  TAB: APPS
    # ──────────────────────────────────────────────────────
    def build_tab_apps(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=" 📦 Apps ")
        c = self.make_scrollable(tab)
        c.columnconfigure(0, weight=1)

        g = self.make_group(c, "📥 Install / Uninstall", 0, 0)
        if1 = ttk.Frame(g)
        if1.pack(fill=tk.X, pady=3)
        ttk.Label(if1, text="APK:").pack(side=tk.LEFT, padx=5)
        self.apk_path = ttk.Entry(if1, width=50)
        self.apk_path.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self._btn(if1, "📂", lambda: self.browse_file(self.apk_path), width=3).pack(
            side=tk.LEFT
        )
        if2 = ttk.Frame(g)
        if2.pack(fill=tk.X, pady=3)
        self.install_flags = {
            "-r": tk.BooleanVar(value=True),
            "-d": tk.BooleanVar(),
            "-g": tk.BooleanVar(),
            "-t": tk.BooleanVar(),
        }
        for flag, var in self.install_flags.items():
            ttk.Checkbutton(if2, text=flag, variable=var).pack(side=tk.LEFT, padx=5)
        self._btn(
            if2,
            "📥 Install",
            lambda: self.threaded(self.install_apk),
            style="Accent.TButton",
        ).pack(side=tk.RIGHT, padx=5)
        self._btn(
            if2, "📦 Install Multi", lambda: self.threaded(self.install_multiple_apks)
        ).pack(side=tk.RIGHT, padx=5)
        self._btn(
            if2, "📂 Install Folder", lambda: self.threaded(self.install_folder_apks)
        ).pack(side=tk.RIGHT, padx=5)

        if3 = ttk.Frame(g)
        if3.pack(fill=tk.X, pady=3)
        ttk.Label(if3, text="Package:").pack(side=tk.LEFT, padx=5)
        self.uninstall_pkg = ttk.Entry(if3, width=40)
        self.uninstall_pkg.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self._btn(
            if3,
            "🗑 Uninstall",
            lambda: self.threaded(self.uninstall_app),
            style="Danger.TButton",
        ).pack(side=tk.LEFT, padx=2)
        self._btn(
            if3,
            "🗑 Keep Data",
            lambda: self.threaded(self.uninstall_keep_data),
            style="Warning.TButton",
        ).pack(side=tk.LEFT, padx=2)

        g2 = self.make_group(c, "📋 Package Manager", 1, 0)
        pf = ttk.Frame(g2)
        pf.pack(fill=tk.X, pady=3)
        self.pkg_filter = tk.StringVar(value="all")
        for txt, val in [
            ("All", "all"),
            ("User", "3"),
            ("System", "s"),
            ("Disabled", "d"),
            ("Enabled", "e"),
        ]:
            ttk.Radiobutton(pf, text=txt, variable=self.pkg_filter, value=val).pack(
                side=tk.LEFT, padx=5
            )
        self._btn(
            pf,
            "🔄 List",
            lambda: self.threaded(self.list_packages),
            style="Accent.TButton",
        ).pack(side=tk.RIGHT, padx=5)

        sf = ttk.Frame(g2)
        sf.pack(fill=tk.X, pady=3)
        ttk.Label(sf, text="Search:").pack(side=tk.LEFT, padx=5)
        self.pkg_search = ttk.Entry(sf, width=30)
        self.pkg_search.pack(side=tk.LEFT, padx=5)
        self.pkg_search.bind("<KeyRelease>", self.filter_packages)

        self.pkg_tree = ttk.Treeview(
            g2, columns=("Package",), show="headings", height=10
        )
        self.pkg_tree.heading("Package", text="Package Name")
        self.pkg_tree.pack(fill=tk.BOTH, expand=True, pady=3)
        self.pkg_tree.bind("<Double-1>", self.on_pkg_double_click)
        self.all_packages = []

        paf = ttk.Frame(g2)
        paf.pack(fill=tk.X, pady=3)
        for txt, cmd in [
            ("ℹ️ Info", self.pkg_info),
            ("🗑 Uninstall", self.pkg_uninstall),
            ("⏸ Disable", self.pkg_disable),
            ("▶ Enable", self.pkg_enable),
            ("🧹 Clear", self.pkg_clear),
            ("⏹ Stop", self.pkg_force_stop),
            ("📤 Extract", self.pkg_extract),
            ("🚀 Launch", self.pkg_launch),
            ("🔑 Perms", self.pkg_grant_all),
            ("📏 Size", self.pkg_size),
        ]:
            self._btn(
                paf, txt, lambda c=cmd: self.threaded(c), style="Small.TButton"
            ).pack(side=tk.LEFT, padx=2)

        g3 = self.make_group(c, "🧹 Debloat", 2, 0)
        df = ttk.Frame(g3)
        df.pack(fill=tk.X, pady=3)
        ttk.Label(df, text="Package:").pack(side=tk.LEFT, padx=5)
        self.debloat_entry = ttk.Entry(df, width=40)
        self.debloat_entry.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        self._btn(
            df,
            "🗑 Debloat",
            lambda: self.threaded(self.debloat_pkg),
            style="Warning.TButton",
        ).pack(side=tk.LEFT, padx=3)
        self._btn(
            df,
            "🔄 Restore",
            lambda: self.threaded(self.restore_debloat),
            style="Success.TButton",
        ).pack(side=tk.LEFT, padx=3)

        g4 = self.make_group(c, "🧹 Common Bloatware", 3, 0)
        bf = ttk.Frame(g4)
        bf.pack(fill=tk.X)
        self._btn(
            bf,
            "🗑 Remove ALL Listed Bloatware",
            lambda: self.threaded(self.remove_all_bloatware),
            style="Danger.TButton",
        ).pack(fill=tk.X, pady=3)
        blf = ttk.Frame(g4)
        blf.pack(fill=tk.X)
        self.bloat_vars = {}
        for i, pkg in enumerate(COMMON_BLOATWARE):
            var = tk.BooleanVar(value=False)
            self.bloat_vars[pkg] = var
            short = pkg.split(".")[-1][:16]
            ttk.Checkbutton(blf, text=short, variable=var).grid(
                row=i // 6, column=i % 6, sticky="w", padx=2
            )

    def install_apk(self):
        path = self.apk_path.get()
        if not path or not os.path.isfile(path):
            self.log("Select APK", "error")
            return
        args = ["install"]
        for flag, var in self.install_flags.items():
            if var.get():
                args.append(flag)
        args.append(path)
        self.adb_serial(*args, timeout=120)

    def uninstall_app(self):
        pkg = self.uninstall_pkg.get() or self.get_selected_pkg()
        if pkg:
            self.adb_serial("uninstall", pkg)

    def uninstall_keep_data(self):
        pkg = self.uninstall_pkg.get() or self.get_selected_pkg()
        if pkg:
            self.adb_serial("shell", "pm", "uninstall", "-k", "--user", "0", pkg)

    def install_multiple_apks(self):
        files = filedialog.askopenfilenames(filetypes=[("APK", "*.apk")])
        if files:
            self.adb_serial("install-multiple", "-r", *files, timeout=300)

    def install_folder_apks(self):
        d = filedialog.askdirectory()
        if d:
            for f in os.listdir(d):
                if f.endswith(".apk"):
                    self.adb_serial("install", "-r", os.path.join(d, f), timeout=120)

    def list_packages(self):
        filt = self.pkg_filter.get()
        args = ["shell", "pm", "list", "packages"]
        flag_map = {"3": "-3", "s": "-s", "d": "-d", "e": "-e"}
        if filt in flag_map:
            args.append(flag_map[filt])
        ok, out = self.adb_serial(*args)
        if ok:
            self.pkg_tree.delete(*self.pkg_tree.get_children())
            self.all_packages = []
            for line in out.strip().split("\n"):
                pkg = line.replace("package:", "").strip()
                if pkg:
                    self.all_packages.append(pkg)
                    self.pkg_tree.insert("", tk.END, values=(pkg,))
            self.log(f"{len(self.all_packages)} packages", "success")

    def filter_packages(self, event=None):
        q = self.pkg_search.get().lower()
        self.pkg_tree.delete(*self.pkg_tree.get_children())
        for pkg in self.all_packages:
            if q in pkg.lower():
                self.pkg_tree.insert("", tk.END, values=(pkg,))

    def get_selected_pkg(self):
        sel = self.pkg_tree.selection()
        return self.pkg_tree.item(sel[0])["values"][0] if sel else ""

    def on_pkg_double_click(self, event):
        pkg = self.get_selected_pkg()
        if pkg:
            self.uninstall_pkg.delete(0, tk.END)
            self.uninstall_pkg.insert(0, pkg)
            self.debloat_entry.delete(0, tk.END)
            self.debloat_entry.insert(0, pkg)

    def pkg_info(self):
        pkg = self.get_selected_pkg()
        if pkg:
            self.adb_serial("shell", "dumpsys", "package", pkg)

    def pkg_uninstall(self):
        pkg = self.get_selected_pkg()
        if pkg and messagebox.askyesno("Confirm", f"Uninstall {pkg}?"):
            self.adb_serial("shell", "pm", "uninstall", "-k", "--user", "0", pkg)

    def pkg_disable(self):
        pkg = self.get_selected_pkg()
        if pkg:
            self.adb_serial("shell", "pm", "disable-user", "--user", "0", pkg)

    def pkg_enable(self):
        pkg = self.get_selected_pkg()
        if pkg:
            self.adb_serial("shell", "pm", "enable", pkg)

    def pkg_clear(self):
        pkg = self.get_selected_pkg()
        if pkg:
            self.adb_serial("shell", "pm", "clear", pkg)

    def pkg_force_stop(self):
        pkg = self.get_selected_pkg()
        if pkg:
            self.adb_serial("shell", "am", "force-stop", pkg)

    def pkg_extract(self):
        pkg = self.get_selected_pkg()
        if pkg:
            ok, out = self.adb_serial("shell", "pm", "path", pkg)
            if ok:
                apk = out.replace("package:", "").strip().split("\n")[0]
                save = filedialog.asksaveasfilename(
                    defaultextension=".apk", initialfile=f"{pkg}.apk"
                )
                if save:
                    self.adb_serial("pull", apk, save, timeout=120)

    def pkg_launch(self):
        pkg = self.get_selected_pkg()
        if pkg:
            self.adb_serial(
                "shell",
                "monkey",
                "-p",
                pkg,
                "-c",
                "android.intent.category.LAUNCHER",
                "1",
            )

    def pkg_grant_all(self):
        pkg = self.get_selected_pkg()
        if pkg:
            ok, out = self.adb_serial("shell", "dumpsys", "package", pkg)
            if ok:
                perms = set(re.findall(r"android\.permission\.\w+", out))
                for p in perms:
                    self.adb_serial("shell", "pm", "grant", pkg, p)

    def pkg_size(self):
        pkg = self.get_selected_pkg()
        if pkg:
            self.adb_serial(
                "shell", "du", "-sh", f"/data/data/{pkg}", f"/data/app/*{pkg}*"
            )

    def debloat_pkg(self):
        pkg = self.debloat_entry.get().strip()
        if pkg:
            self.adb_serial("shell", "pm", "uninstall", "-k", "--user", "0", pkg)

    def restore_debloat(self):
        pkg = self.debloat_entry.get().strip()
        if pkg:
            self.adb_serial("shell", "cmd", "package", "install-existing", pkg)

    def remove_all_bloatware(self):
        selected = [p for p, v in self.bloat_vars.items() if v.get()]
        if not selected:
            self.log("Select bloatware to remove", "warning")
            return
        if not messagebox.askyesno("Confirm", f"Remove {len(selected)} packages?"):
            return
        for pkg in selected:
            self.adb_serial("shell", "pm", "uninstall", "-k", "--user", "0", pkg)

    # ──────────────────────────────────────────────────────
    #  TAB: FILES
    # ──────────────────────────────────────────────────────
    def build_tab_files(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=" 📁 Files ")
        c = self.make_scrollable(tab)
        c.columnconfigure(0, weight=1)

        g = self.make_group(c, "📤 Push / 📥 Pull", 0, 0)
        pf = ttk.Frame(g)
        pf.pack(fill=tk.X, pady=3)
        ttk.Label(pf, text="Local:").pack(side=tk.LEFT, padx=5)
        self.push_local = ttk.Entry(pf, width=40)
        self.push_local.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self._btn(pf, "📂", lambda: self.browse_file(self.push_local), width=3).pack(
            side=tk.LEFT
        )
        pf2 = ttk.Frame(g)
        pf2.pack(fill=tk.X, pady=3)
        ttk.Label(pf2, text="Remote:").pack(side=tk.LEFT, padx=5)
        self.push_remote = ttk.Entry(pf2, width=40)
        self.push_remote.insert(0, "/sdcard/")
        self.push_remote.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self._btn(
            pf2,
            "📤 Push",
            lambda: self.threaded(self.push_file),
            style="Accent.TButton",
        ).pack(side=tk.LEFT, padx=3)
        self._btn(
            pf2,
            "📥 Pull",
            lambda: self.threaded(self.pull_file),
            style="Accent.TButton",
        ).pack(side=tk.LEFT, padx=3)

        g2 = self.make_group(c, "📂 File Browser", 1, 0)
        nbf = ttk.Frame(g2)
        nbf.pack(fill=tk.X, pady=3)
        ttk.Label(nbf, text="Path:").pack(side=tk.LEFT, padx=5)
        self.browse_path = ttk.Entry(nbf, width=50)
        self.browse_path.insert(0, "/sdcard/")
        self.browse_path.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self.browse_path.bind("<Return>", lambda e: self.threaded(self.browse_device))
        self._btn(nbf, "📂 Go", lambda: self.threaded(self.browse_device)).pack(
            side=tk.LEFT, padx=2
        )
        self._btn(nbf, "⬆", self.browse_up, width=3).pack(side=tk.LEFT, padx=2)

        self.file_tree = ttk.Treeview(
            g2, columns=("Perms", "Size", "Date", "Name"), show="headings", height=12
        )
        for col, w in [("Perms", 100), ("Size", 80), ("Date", 120), ("Name", 400)]:
            self.file_tree.heading(col, text=col)
            self.file_tree.column(col, width=w)
        self.file_tree.pack(fill=tk.BOTH, expand=True, pady=3)
        self.file_tree.bind("<Double-1>", self.on_file_double_click)

        fbf = ttk.Frame(g2)
        fbf.pack(fill=tk.X, pady=3)
        for txt, cmd in [
            ("🗑 Delete", self.file_delete),
            ("📁 Mkdir", self.file_mkdir),
            ("📥 Pull", self.file_pull_selected),
            ("🔒 Chmod", self.file_chmod),
            ("📋 Stat", self.file_stat),
            ("📸 Screenshot", self.take_screenshot),
            ("🎬 Record 10s", lambda: self.screen_record(10)),
            ("🎬 Record 30s", lambda: self.screen_record(30)),
            ("📋 MD5", self.file_md5),
        ]:
            self._btn(
                fbf, txt, lambda c=cmd: self.threaded(c), style="Small.TButton"
            ).pack(side=tk.LEFT, padx=2)

    def push_file(self):
        local = self.push_local.get()
        remote = self.push_remote.get()
        if local and remote:
            self.adb_serial("push", local, remote, timeout=300)

    def pull_file(self):
        remote = self.push_remote.get()
        local = filedialog.askdirectory() or "."
        if remote:
            self.adb_serial("pull", remote, local, timeout=300)

    def browse_device(self):
        path = self.browse_path.get().strip()
        ok, out = self.adb_serial("shell", "ls", "-la", path)
        if ok:
            self.file_tree.delete(*self.file_tree.get_children())
            for line in out.strip().split("\n"):
                parts = line.split(None, 7)
                if len(parts) >= 7:
                    name = parts[-1] if len(parts) > 7 else parts[6]
                    self.file_tree.insert(
                        "",
                        tk.END,
                        values=(
                            parts[0],
                            parts[3] if len(parts) > 5 else "",
                            f"{parts[-3]} {parts[-2]}" if len(parts) > 6 else "",
                            name,
                        ),
                    )

    def browse_up(self):
        path = self.browse_path.get().rstrip("/")
        parent = "/".join(path.split("/")[:-1]) or "/"
        self.browse_path.delete(0, tk.END)
        self.browse_path.insert(0, parent)
        self.threaded(self.browse_device)

    def on_file_double_click(self, event):
        sel = self.file_tree.selection()
        if sel:
            vals = self.file_tree.item(sel[0])["values"]
            if str(vals[0]).startswith("d"):
                cur = self.browse_path.get().rstrip("/")
                self.browse_path.delete(0, tk.END)
                self.browse_path.insert(0, f"{cur}/{vals[3]}")
                self.threaded(self.browse_device)

    def _get_sel_file_path(self):
        sel = self.file_tree.selection()
        if sel:
            name = self.file_tree.item(sel[0])["values"][3]
            return f"{self.browse_path.get().rstrip('/')}/{name}"
        return None

    def file_delete(self):
        p = self._get_sel_file_path()
        if p and messagebox.askyesno("Confirm", f"Delete {p}?"):
            self.adb_serial("shell", "rm", "-rf", p)
            self.browse_device()

    def file_mkdir(self):
        name = simpledialog.askstring("Mkdir", "Name:", parent=self.root)
        if name:
            self.adb_serial(
                "shell", "mkdir", "-p", f"{self.browse_path.get().rstrip('/')}/{name}"
            )
            self.browse_device()

    def file_pull_selected(self):
        p = self._get_sel_file_path()
        if p:
            local = filedialog.askdirectory()
            if local:
                self.adb_serial("pull", p, local, timeout=300)

    def file_chmod(self):
        p = self._get_sel_file_path()
        if p:
            mode = simpledialog.askstring("Chmod", "Mode (755):", parent=self.root)
            if mode:
                self.adb_serial("shell", "chmod", mode, p)

    def file_stat(self):
        p = self._get_sel_file_path()
        if p:
            self.adb_serial("shell", "stat", p)

    def file_md5(self):
        p = self._get_sel_file_path()
        if p:
            self.adb_serial("shell", "md5sum", p)

    def take_screenshot(self):
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        remote = f"/sdcard/screen_{ts}.png"
        self.adb_serial("shell", "screencap", "-p", remote)
        save = filedialog.asksaveasfilename(
            defaultextension=".png", initialfile=f"screen_{ts}.png"
        )
        if save:
            self.adb_serial("pull", remote, save)
            self.adb_serial("shell", "rm", remote)

    def screen_record(self, dur=10):
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        remote = f"/sdcard/rec_{ts}.mp4"
        self.log(f"Recording {dur}s...", "warning")
        self.adb_serial(
            "shell", "screenrecord", "--time-limit", str(dur), remote, timeout=dur + 10
        )
        save = filedialog.asksaveasfilename(
            defaultextension=".mp4", initialfile=f"rec_{ts}.mp4"
        )
        if save:
            time.sleep(1)
            self.adb_serial("pull", remote, save, timeout=60)
            self.adb_serial("shell", "rm", remote)

    # ──────────────────────────────────────────────────────
    #  TAB: MTK CLIENT (BROM)
    # ──────────────────────────────────────────────────────
    def build_tab_mtk(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=" 🔧 MTK BROM ")
        c = self.make_scrollable(tab)
        c.columnconfigure((0, 1), weight=1)

        ttk.Label(
            c,
            text="🔧 MediaTek BROM / Preloader Exploit (mtkclient)",
            style="Header.TLabel",
        ).grid(row=0, column=0, columnspan=2, padx=10, pady=5, sticky="w")
        ttk.Label(
            c,
            text="Power OFF device → Connect USB → Wait for BROM detection",
            foreground=DARK_WARNING,
            background=DARK_BG,
        ).grid(row=1, column=0, columnspan=2, padx=10, sticky="w")

        # Read partitions
        g = self.make_group(c, "📖 Read Partitions", 2, 0)
        rf = ttk.Frame(g)
        rf.pack(fill=tk.X, pady=3)
        ttk.Label(rf, text="Partition:").pack(side=tk.LEFT, padx=5)
        self.mtk_read_part = ttk.Combobox(rf, values=MTK_PARTITIONS, width=15)
        self.mtk_read_part.pack(side=tk.LEFT, padx=5)
        self.mtk_read_part.set("boot")
        ttk.Label(rf, text="Output:").pack(side=tk.LEFT, padx=5)
        self.mtk_read_out = ttk.Entry(rf, width=25)
        self.mtk_read_out.insert(0, "boot.img")
        self.mtk_read_out.pack(side=tk.LEFT, padx=5)
        self._btn(
            rf,
            "📖 Read",
            lambda: self.threaded(self.mtk_read_partition),
            style="Purple.TButton",
        ).pack(side=tk.LEFT, padx=5)

        self._btn(
            g,
            "📖 Read All Partitions (Full Dump)",
            lambda: self.threaded(self.mtk_read_all),
            style="Purple.TButton",
        ).pack(fill=tk.X, padx=5, pady=3)
        self._btn(
            g,
            "📖 Read Boot",
            lambda: self.threaded(lambda: self.mtk_cmd("r", "boot", "boot_backup.img")),
            style="Purple.TButton",
        ).pack(fill=tk.X, padx=5, pady=2)
        self._btn(
            g,
            "📖 Read Recovery",
            lambda: self.threaded(
                lambda: self.mtk_cmd("r", "recovery", "recovery_backup.img")
            ),
            style="Purple.TButton",
        ).pack(fill=tk.X, padx=5, pady=2)
        self._btn(
            g,
            "📖 Read Preloader",
            lambda: self.threaded(
                lambda: self.mtk_cmd("r", "preloader", "preloader_backup.bin")
            ),
            style="Purple.TButton",
        ).pack(fill=tk.X, padx=5, pady=2)

        # Write partitions
        g2 = self.make_group(c, "📝 Write Partitions", 2, 1)
        wf = ttk.Frame(g2)
        wf.pack(fill=tk.X, pady=3)
        ttk.Label(wf, text="Partition:").pack(side=tk.LEFT, padx=5)
        self.mtk_write_part = ttk.Combobox(wf, values=MTK_PARTITIONS, width=15)
        self.mtk_write_part.pack(side=tk.LEFT, padx=5)
        self.mtk_write_part.set("boot")
        ttk.Label(wf, text="Image:").pack(side=tk.LEFT, padx=5)
        self.mtk_write_img = ttk.Entry(wf, width=25)
        self.mtk_write_img.pack(side=tk.LEFT, padx=5)
        self._btn(wf, "📂", lambda: self.browse_file(self.mtk_write_img), width=3).pack(
            side=tk.LEFT
        )
        self._btn(
            wf,
            "📝 Write",
            lambda: self.threaded(self.mtk_write_partition),
            style="Danger.TButton",
        ).pack(side=tk.LEFT, padx=5)

        self._btn(
            g2,
            "📝 Flash Boot Image",
            lambda: self.threaded(self.mtk_flash_boot),
            style="Danger.TButton",
        ).pack(fill=tk.X, padx=5, pady=3)
        self._btn(
            g2,
            "📝 Flash Recovery Image",
            lambda: self.threaded(self.mtk_flash_recovery),
            style="Danger.TButton",
        ).pack(fill=tk.X, padx=5, pady=2)

        # Erase
        g3 = self.make_group(c, "🗑 Erase Partitions", 3, 0)
        ef = ttk.Frame(g3)
        ef.pack(fill=tk.X, pady=3)
        ttk.Label(ef, text="Partition:").pack(side=tk.LEFT, padx=5)
        self.mtk_erase_part = ttk.Combobox(ef, values=MTK_PARTITIONS, width=15)
        self.mtk_erase_part.pack(side=tk.LEFT, padx=5)
        self.mtk_erase_part.set("frp")
        self._btn(
            ef,
            "🗑 Erase",
            lambda: self.threaded(self.mtk_erase_partition),
            style="Danger.TButton",
        ).pack(side=tk.LEFT, padx=5)

        for txt, cmd in [
            ("🗑 Erase FRP", lambda: self.mtk_cmd("e", "frp")),
            ("🗑 Erase Seccfg", lambda: self.mtk_cmd("e", "seccfg")),
            ("🗑 Erase Nvram", lambda: self.mtk_cmd("e", "nvram")),
            ("🗑 Erase Userdata", lambda: self.mtk_cmd("e", "userdata")),
            ("🗑 Erase Metadata", lambda: self.mtk_cmd("e", "metadata")),
        ]:
            self._btn(
                g3, txt, lambda c=cmd: self.threaded(c), style="Warning.TButton"
            ).pack(fill=tk.X, padx=5, pady=1)

        # Unlock / Security
        g4 = self.make_group(c, "🔓 Unlock / Security", 3, 1)
        for txt, cmd in [
            (
                "🔓 Unlock Bootloader (seccfg)",
                lambda: self.mtk_cmd("da", "seccfg", "unlock"),
            ),
            (
                "🔒 Lock Bootloader (seccfg)",
                lambda: self.mtk_cmd("da", "seccfg", "lock"),
            ),
            ("🔓 Bypass SLA/DAA Auth", lambda: self.mtk_cmd("payload")),
            ("🔓 Bypass SBC", lambda: self.mtk_cmd("da", "seccfg", "unlock", "--sw")),
            ("📋 Dump BROM", lambda: self.mtk_cmd("dumpbrom", "--ptype", "amonet")),
            ("📋 Dump Preloader", lambda: self.mtk_cmd("dumppreloader")),
            ("📋 Dump seccfg", lambda: self.mtk_cmd("r", "seccfg", "seccfg.bin")),
            ("🔑 Generate Keys", lambda: self.mtk_cmd("da", "generatekeys")),
        ]:
            self._btn(
                g4,
                txt,
                lambda c=cmd: self.threaded(
                    lambda: (
                        c() if messagebox.askyesno("MTK", f"Execute: {txt}?") else None
                    )
                ),
                style="Purple.TButton",
            ).pack(fill=tk.X, padx=5, pady=2)

        # GPT / Flash Info
        g5 = self.make_group(c, "📊 Info & GPT", 4, 0)
        for txt, cmd in [
            ("📊 Print GPT", lambda: self.mtk_cmd("printgpt")),
            ("📊 Dump GPT", lambda: self.mtk_cmd("gpt")),
            ("📊 Flash Info", lambda: self.mtk_cmd("da", "efuse")),
            (
                "📊 Read EMMC CID",
                lambda: self.mtk_cmd("da", "peek", "0x11230000", "16", "emmc_cid.bin"),
            ),
            ("📊 RPMB Info", lambda: self.mtk_cmd("da", "rpmb", "r")),
            ("💣 Crash Preloader", lambda: self.mtk_cmd("crash")),
        ]:
            self._btn(g5, txt, lambda c=cmd: self.threaded(c)).pack(
                fill=tk.X, padx=5, pady=2
            )

        # Custom MTK Command
        g6 = self.make_group(c, "💻 Custom MTK Command", 4, 1)
        cf = ttk.Frame(g6)
        cf.pack(fill=tk.X, pady=3)
        ttk.Label(cf, text="mtk").pack(side=tk.LEFT, padx=5)
        self.mtk_custom_entry = ttk.Entry(cf, width=40, font=("Consolas", 10))
        self.mtk_custom_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self._btn(
            cf,
            "▶ Run",
            lambda: self.threaded(self.mtk_custom_run),
            style="Accent.TButton",
        ).pack(side=tk.LEFT, padx=5)

        # Scatter File Flash
        g7 = self.make_group(c, "📦 Scatter File Flash", 5, 0, 2)
        scf = ttk.Frame(g7)
        scf.pack(fill=tk.X, pady=3)
        ttk.Label(scf, text="Scatter:").pack(side=tk.LEFT, padx=5)
        self.mtk_scatter_path = ttk.Entry(scf, width=40)
        self.mtk_scatter_path.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self._btn(
            scf, "📂", lambda: self.browse_file(self.mtk_scatter_path), width=3
        ).pack(side=tk.LEFT)
        ttk.Label(scf, text="Dir:").pack(side=tk.LEFT, padx=5)
        self.mtk_scatter_dir = ttk.Entry(scf, width=20)
        self.mtk_scatter_dir.pack(side=tk.LEFT, padx=5)
        self._btn(
            scf, "📂", lambda: self._browse_dir_entry(self.mtk_scatter_dir), width=3
        ).pack(side=tk.LEFT)
        self._btn(
            g7,
            "📦 Flash via Scatter",
            lambda: self.threaded(self.mtk_scatter_flash),
            style="Danger.TButton",
        ).pack(fill=tk.X, padx=5, pady=3)

    def _browse_dir_entry(self, entry):
        d = filedialog.askdirectory()
        if d:
            entry.delete(0, tk.END)
            entry.insert(0, d)

    def mtk_read_partition(self):
        part = self.mtk_read_part.get()
        out = self.mtk_read_out.get() or f"{part}.img"
        if part:
            self.mtk_cmd("r", part, out, timeout=300)

    def mtk_read_all(self):
        out_dir = filedialog.askdirectory(title="Save all partitions to...")
        if out_dir:
            self.mtk_cmd("rl", out_dir, timeout=600)

    def mtk_write_partition(self):
        part = self.mtk_write_part.get()
        img = self.mtk_write_img.get()
        if part and img and os.path.isfile(img):
            if messagebox.askyesno("MTK", f"Write {img} → {part}?"):
                self.mtk_cmd("w", part, img, timeout=300)

    def mtk_flash_boot(self):
        f = filedialog.askopenfilename(filetypes=[("IMG", "*.img")])
        if f:
            self.mtk_cmd("w", "boot", f, timeout=300)

    def mtk_flash_recovery(self):
        f = filedialog.askopenfilename(filetypes=[("IMG", "*.img")])
        if f:
            self.mtk_cmd("w", "recovery", f, timeout=300)

    def mtk_erase_partition(self):
        part = self.mtk_erase_part.get()
        if part and messagebox.askyesno("MTK", f"Erase {part}?"):
            self.mtk_cmd("e", part, timeout=120)

    def mtk_custom_run(self):
        args = self.mtk_custom_entry.get().strip().split()
        if args:
            self.mtk_cmd(*args, timeout=120)

    def mtk_scatter_flash(self):
        scatter = self.mtk_scatter_path.get()
        d = self.mtk_scatter_dir.get()
        if scatter and d:
            self.mtk_cmd("wl", d, timeout=600)

    # ──────────────────────────────────────────────────────
    #  TAB: QUALCOMM EDL
    # ──────────────────────────────────────────────────────
    def build_tab_edl(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=" ⚡ Qualcomm EDL ")
        c = self.make_scrollable(tab)
        c.columnconfigure((0, 1), weight=1)

        ttk.Label(
            c, text="⚡ Qualcomm EDL / 9008 / Sahara / Firehose", style="Header.TLabel"
        ).grid(row=0, column=0, columnspan=2, padx=10, pady=5, sticky="w")

        g = self.make_group(c, "🚀 Enter EDL Mode", 1, 0)
        for txt, cmd in [
            ("ADB → EDL", lambda: self.adb_serial("reboot", "edl")),
            ("Fastboot → EDL", lambda: self.fastboot_serial("oem", "edl")),
            (
                "ADB Root → EDL",
                lambda: self.adb_serial("shell", "su", "-c", "reboot edl"),
            ),
            ("Fastboot Reboot EDL", lambda: self.fastboot_serial("reboot-edl")),
        ]:
            self._btn(
                g, txt, lambda c=cmd: self.threaded(c), style="Teal.TButton"
            ).pack(fill=tk.X, padx=5, pady=2)

        g2 = self.make_group(c, "📂 Firehose Programmer", 1, 1)
        ff = ttk.Frame(g2)
        ff.pack(fill=tk.X, pady=3)
        ttk.Label(ff, text="Loader:").pack(side=tk.LEFT, padx=5)
        self.edl_loader = ttk.Entry(ff, width=35)
        self.edl_loader.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self._btn(ff, "📂", lambda: self.browse_file(self.edl_loader), width=3).pack(
            side=tk.LEFT
        )

        g3 = self.make_group(c, "📖 Read", 2, 0)
        for txt, cmd in [
            ("Read GPT", lambda: self.edl_cmd("printgpt")),
            ("Read Partition Table", lambda: self.edl_cmd("gpt")),
            ("Read Boot", lambda: self.edl_read_part("boot")),
            ("Read Recovery", lambda: self.edl_read_part("recovery")),
            ("Read System", lambda: self.edl_read_part("system")),
            ("Read All Partitions", self.edl_read_all),
        ]:
            self._btn(
                g3, txt, lambda c=cmd: self.threaded(c), style="Teal.TButton"
            ).pack(fill=tk.X, padx=5, pady=2)

        g4 = self.make_group(c, "📝 Write / Erase", 2, 1)
        wf = ttk.Frame(g4)
        wf.pack(fill=tk.X, pady=3)
        ttk.Label(wf, text="Part:").pack(side=tk.LEFT, padx=5)
        self.edl_part = ttk.Combobox(wf, values=PARTITIONS[:20], width=12)
        self.edl_part.pack(side=tk.LEFT, padx=5)
        self.edl_part.set("boot")
        self.edl_img = ttk.Entry(wf, width=25)
        self.edl_img.pack(side=tk.LEFT, padx=5)
        self._btn(wf, "📂", lambda: self.browse_file(self.edl_img), width=3).pack(
            side=tk.LEFT
        )
        wf2 = ttk.Frame(g4)
        wf2.pack(fill=tk.X, pady=3)
        self._btn(
            wf2,
            "📝 Write",
            lambda: self.threaded(self.edl_write_part),
            style="Danger.TButton",
        ).pack(side=tk.LEFT, padx=5)
        self._btn(
            wf2,
            "🗑 Erase",
            lambda: self.threaded(self.edl_erase_part),
            style="Danger.TButton",
        ).pack(side=tk.LEFT, padx=5)
        self._btn(
            wf2,
            "🗑 Erase FRP",
            lambda: self.threaded(lambda: self.edl_cmd("e", "frp")),
            style="Warning.TButton",
        ).pack(side=tk.LEFT, padx=5)
        self._btn(
            wf2,
            "🔄 Reset",
            lambda: self.threaded(lambda: self.edl_cmd("reset")),
            style="Success.TButton",
        ).pack(side=tk.LEFT, padx=5)

        g5 = self.make_group(c, "💻 Custom EDL Command", 3, 0, 2)
        ef = ttk.Frame(g5)
        ef.pack(fill=tk.X)
        ttk.Label(ef, text="edl").pack(side=tk.LEFT, padx=5)
        self.edl_custom = ttk.Entry(ef, width=50, font=("Consolas", 10))
        self.edl_custom.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self._btn(
            ef,
            "▶ Run",
            lambda: self.threaded(
                lambda: self.edl_cmd(*self.edl_custom.get().strip().split())
            ),
            style="Accent.TButton",
        ).pack(side=tk.LEFT, padx=5)

        g6 = self.make_group(c, "🔧 Memory Peek/Poke (Advanced)", 4, 0, 2)
        mf = ttk.Frame(g6)
        mf.pack(fill=tk.X, pady=3)
        ttk.Label(mf, text="Addr:").pack(side=tk.LEFT, padx=5)
        self.edl_addr = ttk.Entry(mf, width=15)
        self.edl_addr.insert(0, "0x00000000")
        self.edl_addr.pack(side=tk.LEFT, padx=5)
        ttk.Label(mf, text="Length:").pack(side=tk.LEFT, padx=5)
        self.edl_len = ttk.Entry(mf, width=10)
        self.edl_len.insert(0, "256")
        self.edl_len.pack(side=tk.LEFT, padx=5)
        self._btn(mf, "Peek", lambda: self.threaded(self.edl_peek)).pack(
            side=tk.LEFT, padx=5
        )
        self._btn(mf, "Poke", lambda: self.threaded(self.edl_poke)).pack(
            side=tk.LEFT, padx=5
        )

    def edl_read_part(self, part):
        out = filedialog.asksaveasfilename(
            defaultextension=".img", initialfile=f"{part}.img"
        )
        if out:
            self.edl_cmd("r", part, out, timeout=300)

    def edl_read_all(self):
        d = filedialog.askdirectory(title="Save all to...")
        if d:
            self.edl_cmd("rl", d, timeout=600)

    def edl_write_part(self):
        part = self.edl_part.get()
        img = self.edl_img.get()
        if part and img and os.path.isfile(img):
            if messagebox.askyesno("EDL", f"Write {img} → {part}?"):
                self.edl_cmd("w", part, img, timeout=300)

    def edl_erase_part(self):
        part = self.edl_part.get()
        if part and messagebox.askyesno("EDL", f"Erase {part}?"):
            self.edl_cmd("e", part, timeout=120)

    def edl_peek(self):
        addr = self.edl_addr.get().strip()
        length = self.edl_len.get().strip()
        self.edl_cmd("peek", addr, length, "peek_dump.bin", timeout=30)

    def edl_poke(self):
        self.log("Poke requires data file input", "warning")

    # ──────────────────────────────────────────────────────
    #  TAB: SAMSUNG
    # ──────────────────────────────────────────────────────
    def build_tab_samsung(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=" 📱 Samsung ")
        c = self.make_scrollable(tab)
        c.columnconfigure((0, 1), weight=1)

        g = self.make_group(c, "📱 Samsung Device Info", 0, 0, 2)
        for i, (txt, cmd) in enumerate(
            [
                ("Reboot Download", lambda: self.adb_serial("reboot", "download")),
                (
                    "Knox Warranty",
                    lambda: self.adb_serial("shell", "getprop", "ro.boot.warranty_bit"),
                ),
                (
                    "Knox Counter",
                    lambda: self.adb_serial("shell", "getprop", "ro.boot.flash.locked"),
                ),
                (
                    "Bootloader",
                    lambda: self.adb_serial("shell", "getprop", "ro.bootloader"),
                ),
                (
                    "CSC Sales Code",
                    lambda: self.adb_serial("shell", "getprop", "ro.csc.sales_code"),
                ),
                (
                    "Country Code",
                    lambda: self.adb_serial("shell", "getprop", "ro.csc.country_code"),
                ),
                (
                    "Model Number",
                    lambda: self.adb_serial("shell", "getprop", "ro.product.model"),
                ),
                (
                    "Build Date",
                    lambda: self.adb_serial("shell", "getprop", "ro.build.date"),
                ),
                (
                    "Binary Version",
                    lambda: self.adb_serial("shell", "getprop", "ro.build.PDA"),
                ),
                (
                    "Samsung Security",
                    lambda: self.adb_serial(
                        "shell", "getprop", "ro.build.version.security_patch"
                    ),
                ),
                (
                    "IMEI",
                    lambda: self.adb_serial(
                        "shell", "service", "call", "iphonesubinfo", "1"
                    ),
                ),
                ("Serial", lambda: self.adb_serial("shell", "getprop", "ro.serialno")),
            ]
        ):
            self._btn(g, txt, lambda c=cmd: self.threaded(c), width=20).grid(
                row=i // 4, column=i % 4, padx=2, pady=2, sticky="ew"
            )

        g2 = self.make_group(c, "🔓 Samsung FRP/Lock", 1, 0)
        for txt, cmd in [
            (
                "ADB FRP Bypass",
                lambda: [
                    self.adb_serial(
                        "shell", "settings", "put", "global", "device_provisioned", "1"
                    ),
                    self.adb_serial(
                        "shell", "settings", "put", "secure", "user_setup_complete", "1"
                    ),
                    self.adb_serial(
                        "shell",
                        "pm",
                        "disable-user",
                        "--user",
                        "0",
                        "com.google.android.setupwizard",
                    ),
                ],
            ),
            (
                "Content Delete FRP",
                lambda: self.adb_serial(
                    "shell",
                    "content",
                    "delete",
                    "--uri",
                    "content://settings/secure",
                    "--where",
                    "\"name='lock_screen_lock_after_timeout'\"",
                ),
            ),
            ("Delete Lock Files", self.remove_screen_lock),
            (
                "Open Samsung Account",
                lambda: self.adb_serial(
                    "shell", "am", "start", "-n", "com.osp.app.signin/.SignInActivity"
                ),
            ),
        ]:
            self._btn(
                g2, txt, lambda c=cmd: self.threaded(c), style="Warning.TButton"
            ).pack(fill=tk.X, padx=5, pady=2)

        g3 = self.make_group(c, "⚙️ Samsung Specific", 1, 1)
        for txt, cmd in [
            (
                "Disable Knox",
                lambda: self.adb_serial(
                    "shell",
                    "pm",
                    "disable-user",
                    "--user",
                    "0",
                    "com.samsung.android.knox.containercore",
                ),
            ),
            (
                "Disable Bixby",
                lambda: self.adb_serial(
                    "shell",
                    "pm",
                    "disable-user",
                    "--user",
                    "0",
                    "com.samsung.android.bixby.agent",
                ),
            ),
            (
                "Disable Samsung Pass",
                lambda: self.adb_serial(
                    "shell",
                    "pm",
                    "disable-user",
                    "--user",
                    "0",
                    "com.samsung.android.samsungpass",
                ),
            ),
            (
                "Disable Samsung Pay",
                lambda: self.adb_serial(
                    "shell",
                    "pm",
                    "disable-user",
                    "--user",
                    "0",
                    "com.samsung.android.spay",
                ),
            ),
            (
                "Open Service Mode (*#0*#)",
                lambda: self.adb_serial(
                    "shell",
                    "am",
                    "start",
                    "-n",
                    "com.sec.android.app.servicemodeapp/.SysDump",
                ),
            ),
        ]:
            self._btn(g3, txt, lambda c=cmd: self.threaded(c)).pack(
                fill=tk.X, padx=5, pady=2
            )

    # ──────────────────────────────────────────────────────
    #  TAB: XIAOMI
    # ──────────────────────────────────────────────────────
    def build_tab_xiaomi(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=" 📱 Xiaomi ")
        c = self.make_scrollable(tab)
        c.columnconfigure((0, 1), weight=1)

        g = self.make_group(c, "📱 Xiaomi Device Info", 0, 0, 2)
        for i, (txt, prop) in enumerate(
            [
                ("MIUI Version", "ro.build.version.incremental"),
                ("MIUI Internal", "ro.miui.ui.version.name"),
                ("Region", "ro.miui.region"),
                ("Xiaomi Model", "ro.product.vendor.model"),
                ("Anti Version", "ro.build.version.incremental"),
                ("Bootloader Status", "ro.secureboot.lockstate"),
                ("Mi Account", "ro.miui.has_real_blur"),
                ("Fastboot Serial", "ro.boot.serialno"),
            ]
        ):
            self._btn(
                g,
                txt,
                lambda p=prop: self.threaded(
                    lambda: self.adb_serial("shell", "getprop", p)
                ),
                width=20,
            ).grid(row=i // 4, column=i % 4, padx=2, pady=2, sticky="ew")

        g2 = self.make_group(c, "🔓 Xiaomi Unlock", 1, 0)
        for txt, cmd in [
            ("Check Unlock Status", lambda: self.fastboot_serial("getvar", "unlocked")),
            ("Check Anti-Rollback", lambda: self.fastboot_serial("getvar", "anti")),
            ("Get Unlock Data", lambda: self.fastboot_serial("oem", "get_unlock_data")),
            ("Get Device Token", lambda: self.fastboot_serial("oem", "device-info")),
            ("Reboot Fastboot", lambda: self.adb_serial("reboot", "bootloader")),
            (
                "OEM Unlock",
                lambda: (
                    self.fastboot_serial("oem", "unlock")
                    if self._confirm_unlock()
                    else None
                ),
            ),
        ]:
            self._btn(g2, txt, lambda c=cmd: self.threaded(c)).pack(
                fill=tk.X, padx=5, pady=2
            )

        g3 = self.make_group(c, "🧹 Xiaomi Debloat", 1, 1)
        miui_bloat = [
            "com.miui.analytics",
            "com.miui.msa.global",
            "com.miui.daemon",
            "com.miui.cloudservice",
            "com.xiaomi.glgm",
            "com.xiaomi.midrop",
            "com.miui.cloudbackup",
            "com.miui.gallery",
            "com.miui.player",
            "com.miui.weather2",
            "com.miui.yellowpage",
            "com.miui.bugreport",
        ]
        for pkg in miui_bloat:
            short = pkg.split(".")[-1]
            self._btn(
                g3,
                f"🗑 {short}",
                lambda p=pkg: self.threaded(
                    lambda: self.adb_serial(
                        "shell", "pm", "uninstall", "-k", "--user", "0", p
                    )
                ),
                style="Small.TButton",
            ).pack(fill=tk.X, padx=5, pady=1)

        g4 = self.make_group(c, "⚙️ MIUI Settings", 2, 0, 2)
        mf = ttk.Frame(g4)
        mf.pack(fill=tk.X)
        for txt, cmd in [
            (
                "Enable Dev Options",
                lambda: self.adb_serial(
                    "shell",
                    "settings",
                    "put",
                    "global",
                    "development_settings_enabled",
                    "1",
                ),
            ),
            (
                "USB Debugging ON",
                lambda: self.adb_serial(
                    "shell", "settings", "put", "global", "adb_enabled", "1"
                ),
            ),
            (
                "Disable MIUI Optimize",
                lambda: self.adb_serial(
                    "shell", "settings", "put", "secure", "miui_optimization", "0"
                ),
            ),
            (
                "Show Developer",
                lambda: self.adb_serial(
                    "shell",
                    "am",
                    "start",
                    "-n",
                    "com.android.settings/.DevelopmentSettings",
                ),
            ),
        ]:
            self._btn(mf, txt, lambda c=cmd: self.threaded(c)).pack(
                side=tk.LEFT, padx=3, pady=3
            )

    # ──────────────────────────────────────────────────────
    #  TAB: LOGCAT
    # ──────────────────────────────────────────────────────
    def build_tab_logcat(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=" 📋 Logcat ")
        c = ttk.Frame(tab)
        c.pack(fill=tk.BOTH, expand=True)

        cf = ttk.Frame(c)
        cf.pack(fill=tk.X, padx=5, pady=5)

        ttk.Label(cf, text="Tag Filter:").pack(side=tk.LEFT, padx=5)
        self.logcat_tag = ttk.Entry(cf, width=15)
        self.logcat_tag.pack(side=tk.LEFT, padx=5)

        ttk.Label(cf, text="Priority:").pack(side=tk.LEFT, padx=5)
        self.logcat_prio = ttk.Combobox(
            cf, values=["V", "D", "I", "W", "E", "F"], width=5
        )
        self.logcat_prio.set("V")
        self.logcat_prio.pack(side=tk.LEFT, padx=5)

        self._btn(
            cf,
            "▶ Start",
            lambda: self.threaded(self.start_logcat),
            style="Success.TButton",
        ).pack(side=tk.LEFT, padx=3)
        self._btn(cf, "⏹ Stop", self.stop_logcat, style="Danger.TButton").pack(
            side=tk.LEFT, padx=3
        )
        self._btn(
            cf,
            "🗑 Clear Buffer",
            lambda: self.threaded(lambda: self.adb_serial("logcat", "-c")),
            style="Warning.TButton",
        ).pack(side=tk.LEFT, padx=3)
        self._btn(
            cf,
            "📋 Dump Once",
            lambda: self.threaded(
                lambda: self.adb_serial("logcat", "-d", "-t", "200", timeout=15)
            ),
        ).pack(side=tk.LEFT, padx=3)
        self._btn(
            cf,
            "📋 Kernel Log",
            lambda: self.threaded(
                lambda: self.adb_serial("shell", "dmesg", timeout=10)
            ),
        ).pack(side=tk.LEFT, padx=3)
        self._btn(cf, "💾 Save Logcat", self.save_logcat).pack(side=tk.LEFT, padx=3)

        self.logcat_text = scrolledtext.ScrolledText(
            c,
            bg="#11111b",
            fg="#a6e3a1",
            font=("Consolas", 9),
            wrap=tk.WORD,
            state="disabled",
        )
        self.logcat_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        for tag, color in [
            ("V", "#89b4fa"),
            ("D", "#a6e3a1"),
            ("I", "#cdd6f4"),
            ("W", "#fab387"),
            ("E", "#f38ba8"),
            ("F", "#f38ba8"),
        ]:
            self.logcat_text.tag_configure(tag, foreground=color)

    def start_logcat(self):
        self.stop_logcat()
        tag = self.logcat_tag.get().strip()
        prio = self.logcat_prio.get()

        cmd = [self.get_adb()]
        serial = self.device_serial.get()
        if serial and serial != "No device":
            cmd += ["-s", serial]
        cmd += ["logcat"]
        if tag:
            cmd += ["-s", f"{tag}:{prio}"]
        else:
            cmd += [f"*:{prio}"]

        def _run():
            try:
                kwargs = {
                    "stdout": subprocess.PIPE,
                    "stderr": subprocess.STDOUT,
                    "bufsize": 1,
                    "universal_newlines": True,
                }
                if sys.platform == "win32":
                    kwargs["creationflags"] = subprocess.CREATE_NO_WINDOW
                self.logcat_proc = subprocess.Popen(cmd, **kwargs)
                for line in self.logcat_proc.stdout:
                    self.logcat_text.configure(state="normal")
                    # Color by priority
                    tag_c = "I"
                    if " V " in line or "/V " in line:
                        tag_c = "V"
                    elif " D " in line or "/D " in line:
                        tag_c = "D"
                    elif " W " in line or "/W " in line:
                        tag_c = "W"
                    elif " E " in line or "/E " in line:
                        tag_c = "E"
                    elif " F " in line or "/F " in line:
                        tag_c = "F"
                    self.logcat_text.insert(tk.END, line, tag_c)
                    self.logcat_text.see(tk.END)
                    self.logcat_text.configure(state="disabled")
            except Exception:
                pass

        threading.Thread(target=_run, daemon=True).start()

    def stop_logcat(self):
        if self.logcat_proc:
            try:
                self.logcat_proc.kill()
            except Exception:
                pass
            self.logcat_proc = None

    def save_logcat(self):
        save = filedialog.asksaveasfilename(
            defaultextension=".txt", initialfile="logcat.txt"
        )
        if save:
            self.logcat_text.configure(state="normal")
            text = self.logcat_text.get("1.0", tk.END)
            self.logcat_text.configure(state="disabled")
            with open(save, "w", encoding="utf-8") as f:
                f.write(text)
            self.log(f"Logcat saved: {save}", "success")

    # ──────────────────────────────────────────────────────
    #  TAB: PARTITION MANAGER
    # ──────────────────────────────────────────────────────
    def build_tab_partitions(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=" 💿 Partitions ")
        c = self.make_scrollable(tab)
        c.columnconfigure(0, weight=1)

        g = self.make_group(c, "📊 Partition Table", 0, 0)
        self.part_tree = ttk.Treeview(
            g, columns=("Name", "Link", "Size"), show="headings", height=15
        )
        self.part_tree.heading("Name", text="Name")
        self.part_tree.heading("Link", text="Block Device")
        self.part_tree.heading("Size", text="Info")
        self.part_tree.column("Name", width=200)
        self.part_tree.column("Link", width=400)
        self.part_tree.column("Size", width=150)
        self.part_tree.pack(fill=tk.BOTH, expand=True, pady=3)

        bf = ttk.Frame(g)
        bf.pack(fill=tk.X, pady=3)
        self._btn(
            bf,
            "🔄 Load Partitions (ADB)",
            lambda: self.threaded(self.load_partitions_adb),
            style="Accent.TButton",
        ).pack(side=tk.LEFT, padx=3)
        self._btn(
            bf,
            "🔄 Load Partitions (Fastboot)",
            lambda: self.threaded(self.load_partitions_fb),
        ).pack(side=tk.LEFT, padx=3)
        self._btn(
            bf,
            "📋 Print GPT (MTK)",
            lambda: self.threaded(lambda: self.mtk_cmd("printgpt")),
            style="Purple.TButton",
        ).pack(side=tk.LEFT, padx=3)
        self._btn(
            bf,
            "📊 /proc/partitions",
            lambda: self.threaded(
                lambda: self.adb_serial("shell", "cat", "/proc/partitions")
            ),
        ).pack(side=tk.LEFT, padx=3)
        self._btn(
            bf,
            "📊 Mount Points",
            lambda: self.threaded(lambda: self.adb_serial("shell", "mount")),
        ).pack(side=tk.LEFT, padx=3)
        self._btn(
            bf,
            "📊 Disk Free",
            lambda: self.threaded(lambda: self.adb_serial("shell", "df", "-h")),
        ).pack(side=tk.LEFT, padx=3)

        g2 = self.make_group(c, "🔧 Partition Operations", 1, 0)
        pf = ttk.Frame(g2)
        pf.pack(fill=tk.X, pady=3)
        ttk.Label(pf, text="Partition:").pack(side=tk.LEFT, padx=5)
        self.part_sel = ttk.Combobox(pf, values=PARTITIONS, width=15)
        self.part_sel.set("boot")
        self.part_sel.pack(side=tk.LEFT, padx=5)
        for txt, cmd in [
            ("Backup (dd)", self.part_backup_dd),
            ("Restore (dd)", self.part_restore_dd),
            ("Verify MD5", self.part_verify),
            ("Get Size", self.part_get_size),
        ]:
            self._btn(pf, txt, lambda c=cmd: self.threaded(c)).pack(
                side=tk.LEFT, padx=3
            )

        g3 = self.make_group(c, "📊 A/B Slot Management", 2, 0)
        sf = ttk.Frame(g3)
        sf.pack(fill=tk.X)
        for txt, cmd in [
            ("Current Slot", lambda: self.fastboot_serial("getvar", "current-slot")),
            ("Set Slot A", lambda: self.fastboot_serial("set_active", "a")),
            ("Set Slot B", lambda: self.fastboot_serial("set_active", "b")),
            ("Slot Count", lambda: self.fastboot_serial("getvar", "slot-count")),
            (
                "Slot A Unbootable",
                lambda: self.fastboot_serial("getvar", "slot-unbootable:a"),
            ),
            (
                "Slot B Unbootable",
                lambda: self.fastboot_serial("getvar", "slot-unbootable:b"),
            ),
            (
                "Mark Boot Successful",
                lambda: self.fastboot_serial("getvar", "slot-successful:a"),
            ),
        ]:
            self._btn(sf, txt, lambda c=cmd: self.threaded(c)).pack(
                side=tk.LEFT, padx=3, pady=3
            )

    def load_partitions_adb(self):
        self.part_tree.delete(*self.part_tree.get_children())
        ok, out = self.adb_serial("shell", "ls", "-la", "/dev/block/by-name/")
        if ok:
            for line in out.strip().split("\n"):
                parts = line.split()
                if len(parts) >= 2 and "->" in line:
                    name = parts[-3] if "->" in parts else parts[-1]
                    link = parts[-1]
                    self.part_tree.insert("", tk.END, values=(name, link, ""))

    def load_partitions_fb(self):
        self.part_tree.delete(*self.part_tree.get_children())
        ok, out = self.fastboot_serial("getvar", "all")
        if out:
            for line in out.split("\n"):
                if "partition-size" in line:
                    m = re.search(r"partition-size:(\w+):\s*(.+)", line)
                    if m:
                        self.part_tree.insert(
                            "", tk.END, values=(m.group(1), "", m.group(2))
                        )

    def part_backup_dd(self):
        part = self.part_sel.get()
        if not part:
            return
        save = filedialog.asksaveasfilename(
            defaultextension=".img", initialfile=f"{part}_backup.img"
        )
        if save:
            remote = f"/sdcard/{part}_bk.img"
            self.adb_serial(
                "shell",
                "su",
                "-c",
                f"dd if=/dev/block/by-name/{part} of={remote}",
                timeout=300,
            )
            self.adb_serial("pull", remote, save, timeout=300)
            self.adb_serial("shell", "rm", remote)

    def part_restore_dd(self):
        part = self.part_sel.get()
        if not part:
            return
        img = filedialog.askopenfilename(filetypes=[("IMG", "*.img")])
        if img and messagebox.askyesno("⚠️", f"Restore {part}? Can BRICK!"):
            remote = f"/sdcard/{part}_rest.img"
            self.adb_serial("push", img, remote, timeout=300)
            self.adb_serial(
                "shell",
                "su",
                "-c",
                f"dd if={remote} of=/dev/block/by-name/{part}",
                timeout=300,
            )
            self.adb_serial("shell", "rm", remote)

    def part_verify(self):
        part = self.part_sel.get()
        if part:
            self.adb_serial("shell", "su", "-c", f"md5sum /dev/block/by-name/{part}")

    def part_get_size(self):
        part = self.part_sel.get()
        if part:
            self.adb_serial(
                "shell", "su", "-c", f"blockdev --getsize64 /dev/block/by-name/{part}"
            )

    # ──────────────────────────────────────────────────────
    #  TAB: SECURITY
    # ──────────────────────────────────────────────────────
    def build_tab_security(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=" 🔐 Security ")
        c = self.make_scrollable(tab)
        c.columnconfigure((0, 1), weight=1)

        g = self.make_group(c, "🔐 SELinux", 0, 0)
        for txt, cmd in [
            ("Get Status", lambda: self.adb_serial("shell", "getenforce")),
            (
                "Set Enforcing",
                lambda: self.adb_serial("shell", "su", "-c", "setenforce 1"),
            ),
            (
                "Set Permissive",
                lambda: self.adb_serial("shell", "su", "-c", "setenforce 0"),
            ),
            (
                "SELinux Policy",
                lambda: self.adb_serial("shell", "su", "-c", "sesearch --allow"),
            ),
        ]:
            self._btn(g, txt, lambda c=cmd: self.threaded(c)).pack(
                fill=tk.X, padx=5, pady=2
            )

        g2 = self.make_group(c, "🔒 dm-verity / AVB", 0, 1)
        for txt, cmd in [
            ("Disable Verity (ADB)", lambda: self.adb_serial("disable-verity")),
            ("Enable Verity (ADB)", lambda: self.adb_serial("enable-verity")),
            (
                "AVB Status",
                lambda: self.adb_serial(
                    "shell", "getprop", "ro.boot.verifiedbootstate"
                ),
            ),
            (
                "Vbmeta Digest",
                lambda: self.adb_serial("shell", "getprop", "ro.boot.vbmeta.digest"),
            ),
            (
                "Boot State",
                lambda: self.adb_serial("shell", "getprop", "ro.boot.veritymode"),
            ),
        ]:
            self._btn(g2, txt, lambda c=cmd: self.threaded(c)).pack(
                fill=tk.X, padx=5, pady=2
            )

        g3 = self.make_group(c, "🔑 Encryption & Keys", 1, 0)
        for txt, cmd in [
            (
                "Crypto State",
                lambda: self.adb_serial("shell", "getprop", "ro.crypto.state"),
            ),
            (
                "Crypto Type",
                lambda: self.adb_serial("shell", "getprop", "ro.crypto.type"),
            ),
            ("Keymaster Info", lambda: self.adb_serial("shell", "dumpsys", "keystore")),
            (
                "Gatekeeper Info",
                lambda: self.adb_serial("shell", "dumpsys", "gatekeeper"),
            ),
            ("FDE Status", lambda: self.adb_serial("shell", "getprop", "vold.decrypt")),
            (
                "List Keys",
                lambda: self.adb_serial("shell", "ls", "-la", "/data/misc/keystore"),
            ),
        ]:
            self._btn(g3, txt, lambda c=cmd: self.threaded(c)).pack(
                fill=tk.X, padx=5, pady=2
            )

        g4 = self.make_group(c, "🛡 Root & Safety", 1, 1)
        for txt, cmd in [
            ("Check Root (su)", lambda: self.adb_serial("shell", "su", "-c", "id")),
            ("Check Root (which)", lambda: self.adb_serial("shell", "which", "su")),
            (
                "Magisk Version",
                lambda: self.adb_serial("shell", "su", "-c", "magisk -v"),
            ),
            (
                "Magisk Hide",
                lambda: self.adb_serial("shell", "su", "-c", "magiskhide", "status"),
            ),
            (
                "SafetyNet Props",
                lambda: self.adb_serial(
                    "shell", "getprop", "ro.boot.verifiedbootstate"
                ),
            ),
            (
                "Check Zygisk",
                lambda: self.adb_serial("shell", "su", "-c", "magisk --zygisk"),
            ),
            (
                "List Magisk Modules",
                lambda: self.adb_serial("shell", "su", "-c", "ls /data/adb/modules"),
            ),
            ("Busybox Check", lambda: self.adb_serial("shell", "which", "busybox")),
        ]:
            self._btn(g4, txt, lambda c=cmd: self.threaded(c)).pack(
                fill=tk.X, padx=5, pady=2
            )

        g5 = self.make_group(c, "🔓 Lock Screen", 2, 0, 2)
        sf = ttk.Frame(g5)
        sf.pack(fill=tk.X)
        for txt, cmd in [
            ("Remove Pattern/PIN (root)", self.remove_screen_lock),
            (
                "Remove Password (root)",
                lambda: self.adb_serial(
                    "shell", "su", "-c", "rm /data/system/password.key"
                ),
            ),
            (
                "Disable Lock (settings)",
                lambda: self.adb_serial(
                    "shell", "settings", "put", "secure", "lockscreen.disabled", "1"
                ),
            ),
            (
                "Open Lock Settings",
                lambda: self.adb_serial(
                    "shell",
                    "am",
                    "start",
                    "-n",
                    "com.android.settings/.security.SecuritySettings",
                ),
            ),
        ]:
            self._btn(
                sf, txt, lambda c=cmd: self.threaded(c), style="Warning.TButton"
            ).pack(side=tk.LEFT, padx=3, pady=3)

    # ──────────────────────────────────────────────────────
    #  TAB: ADVANCED
    # ──────────────────────────────────────────────────────
    def build_tab_advanced(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=" 🔧 Advanced ")
        c = self.make_scrollable(tab)
        c.columnconfigure((0, 1), weight=1)

        g = self.make_group(c, "🖥 Display", 0, 0)
        df = ttk.Frame(g)
        df.pack(fill=tk.X, pady=3)
        ttk.Label(df, text="DPI:").pack(side=tk.LEFT, padx=5)
        self.dpi_entry = ttk.Entry(df, width=8)
        self.dpi_entry.pack(side=tk.LEFT, padx=5)
        self._btn(df, "Set", lambda: self.threaded(self.set_dpi)).pack(
            side=tk.LEFT, padx=2
        )
        self._btn(
            df,
            "Reset",
            lambda: self.threaded(
                lambda: self.adb_serial("shell", "wm", "density", "reset")
            ),
        ).pack(side=tk.LEFT, padx=2)
        df2 = ttk.Frame(g)
        df2.pack(fill=tk.X, pady=3)
        ttk.Label(df2, text="Res:").pack(side=tk.LEFT, padx=5)
        self.res_entry = ttk.Entry(df2, width=12)
        self.res_entry.insert(0, "1080x1920")
        self.res_entry.pack(side=tk.LEFT, padx=5)
        self._btn(df2, "Set", lambda: self.threaded(self.set_resolution)).pack(
            side=tk.LEFT, padx=2
        )
        self._btn(
            df2,
            "Reset",
            lambda: self.threaded(
                lambda: self.adb_serial("shell", "wm", "size", "reset")
            ),
        ).pack(side=tk.LEFT, padx=2)

        g2 = self.make_group(c, "⚙️ Settings Editor", 0, 1)
        sf = ttk.Frame(g2)
        sf.pack(fill=tk.X, pady=3)
        ttk.Label(sf, text="NS:").pack(side=tk.LEFT, padx=3)
        self.settings_ns = ttk.Combobox(sf, values=SETTINGS_NAMESPACES, width=8)
        self.settings_ns.set("global")
        self.settings_ns.pack(side=tk.LEFT, padx=3)
        ttk.Label(sf, text="Key:").pack(side=tk.LEFT, padx=3)
        self.settings_key = ttk.Entry(sf, width=18)
        self.settings_key.pack(side=tk.LEFT, padx=3)
        ttk.Label(sf, text="Val:").pack(side=tk.LEFT, padx=3)
        self.settings_val = ttk.Entry(sf, width=12)
        self.settings_val.pack(side=tk.LEFT, padx=3)
        sf2 = ttk.Frame(g2)
        sf2.pack(fill=tk.X, pady=3)
        for txt, cmd in [
            ("Get", self.settings_get),
            ("Set", self.settings_put),
            ("Del", self.settings_delete),
            ("List", self.settings_list),
        ]:
            self._btn(sf2, txt, lambda c=cmd: self.threaded(c)).pack(
                side=tk.LEFT, padx=3
            )

        g3 = self.make_group(c, "🌐 Proxy", 1, 0)
        pf = ttk.Frame(g3)
        pf.pack(fill=tk.X, pady=3)
        ttk.Label(pf, text="Host:Port:").pack(side=tk.LEFT, padx=5)
        self.proxy_entry = ttk.Entry(pf, width=20)
        self.proxy_entry.insert(0, "192.168.1.100:8080")
        self.proxy_entry.pack(side=tk.LEFT, padx=5)
        self._btn(pf, "Set", lambda: self.threaded(self.set_proxy)).pack(
            side=tk.LEFT, padx=2
        )
        self._btn(pf, "Remove", lambda: self.threaded(self.remove_proxy)).pack(
            side=tk.LEFT, padx=2
        )

        g4 = self.make_group(c, "🔧 System Controls", 1, 1)
        controls = [
            ("WiFi ON", ["shell", "svc", "wifi", "enable"]),
            ("WiFi OFF", ["shell", "svc", "wifi", "disable"]),
            ("Data ON", ["shell", "svc", "data", "enable"]),
            ("Data OFF", ["shell", "svc", "data", "disable"]),
            ("BT ON", ["shell", "svc", "bluetooth", "enable"]),
            ("BT OFF", ["shell", "svc", "bluetooth", "disable"]),
            ("NFC ON", ["shell", "svc", "nfc", "enable"]),
            ("NFC OFF", ["shell", "svc", "nfc", "disable"]),
            ("Stay ON", ["shell", "svc", "power", "stayon", "true"]),
            ("Stay OFF", ["shell", "svc", "power", "stayon", "false"]),
            ("USB MTP", ["shell", "svc", "usb", "setFunctions", "mtp"]),
            ("USB PTP", ["shell", "svc", "usb", "setFunctions", "ptp"]),
        ]
        for i, (txt, args) in enumerate(controls):
            self._btn(
                g4,
                txt,
                lambda a=args: self.threaded(lambda: self.adb_serial(*a)),
                width=12,
            ).grid(row=i // 3, column=i % 3, padx=2, pady=1, sticky="ew")

        g5 = self.make_group(c, "📱 Activity Manager", 2, 0)
        af = ttk.Frame(g5)
        af.pack(fill=tk.X, pady=3)
        ttk.Label(af, text="Component:").pack(side=tk.LEFT, padx=5)
        self.am_component = ttk.Entry(af, width=35)
        self.am_component.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        af2 = ttk.Frame(g5)
        af2.pack(fill=tk.X, pady=3)
        for txt, act in [
            ("Start", "start"),
            ("Service", "startservice"),
            ("Broadcast", "broadcast"),
            ("Stop", "force-stop"),
        ]:
            self._btn(
                af2,
                txt,
                lambda a=act: self.threaded(
                    lambda: self.adb_serial("shell", "am", a, self.am_component.get())
                ),
            ).pack(side=tk.LEFT, padx=3)

        g6 = self.make_group(c, "📝 Build.prop", 2, 1)
        bpf = ttk.Frame(g6)
        bpf.pack(fill=tk.X, pady=3)
        ttk.Label(bpf, text="Prop:").pack(side=tk.LEFT, padx=3)
        self.prop_key = ttk.Entry(bpf, width=20)
        self.prop_key.pack(side=tk.LEFT, padx=3)
        ttk.Label(bpf, text="Val:").pack(side=tk.LEFT, padx=3)
        self.prop_val = ttk.Entry(bpf, width=15)
        self.prop_val.pack(side=tk.LEFT, padx=3)
        bpf2 = ttk.Frame(g6)
        bpf2.pack(fill=tk.X, pady=3)
        self._btn(
            bpf2,
            "Get",
            lambda: self.threaded(
                lambda: self.adb_serial("shell", "getprop", self.prop_key.get())
            ),
        ).pack(side=tk.LEFT, padx=3)
        self._btn(
            bpf2,
            "Set (root)",
            lambda: self.threaded(
                lambda: self.adb_serial(
                    "shell", "setprop", self.prop_key.get(), self.prop_val.get()
                )
            ),
        ).pack(side=tk.LEFT, padx=3)

        g7 = self.make_group(c, "📊 Dumpsys", 3, 0, 2)
        dumpf = ttk.Frame(g7)
        dumpf.pack(fill=tk.X)
        services = [
            "battery",
            "wifi",
            "display",
            "window",
            "activity",
            "meminfo",
            "cpuinfo",
            "diskstats",
            "power",
            "input",
            "connectivity",
            "bluetooth_manager",
            "notification",
            "alarm",
            "jobscheduler",
            "thermalservice",
            "usagestats",
            "deviceidle",
        ]
        for i, svc in enumerate(services):
            self._btn(
                dumpf,
                svc,
                lambda s=svc: self.threaded(
                    lambda: self.adb_serial("shell", "dumpsys", s, timeout=15)
                ),
                style="Small.TButton",
            ).grid(row=i // 6, column=i % 6, padx=2, pady=1, sticky="ew")
        for col in range(6):
            dumpf.columnconfigure(col, weight=1)

    def set_dpi(self):
        dpi = self.dpi_entry.get().strip()
        if dpi.isdigit():
            self.adb_serial("shell", "wm", "density", dpi)

    def set_resolution(self):
        res = self.res_entry.get().strip()
        if "x" in res:
            self.adb_serial("shell", "wm", "size", res)

    def settings_get(self):
        ns, key = self.settings_ns.get(), self.settings_key.get().strip()
        if key:
            self.adb_serial("shell", "settings", "get", ns, key)

    def settings_put(self):
        ns = self.settings_ns.get()
        key, val = self.settings_key.get().strip(), self.settings_val.get().strip()
        if key and val:
            self.adb_serial("shell", "settings", "put", ns, key, val)

    def settings_delete(self):
        ns, key = self.settings_ns.get(), self.settings_key.get().strip()
        if key:
            self.adb_serial("shell", "settings", "delete", ns, key)

    def settings_list(self):
        self.adb_serial("shell", "settings", "list", self.settings_ns.get(), timeout=15)

    def set_proxy(self):
        p = self.proxy_entry.get().strip()
        if p:
            self.adb_serial("shell", "settings", "put", "global", "http_proxy", p)

    def remove_proxy(self):
        self.adb_serial("shell", "settings", "put", "global", "http_proxy", ":0")

    # ──────────────────────────────────────────────────────
    #  TAB: NETWORK
    # ──────────────────────────────────────────────────────
    def build_tab_network(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=" 🌐 Network ")
        c = self.make_scrollable(tab)
        c.columnconfigure((0, 1), weight=1)

        g = self.make_group(c, "📡 ADB over WiFi", 0, 0)
        wf = ttk.Frame(g)
        wf.pack(fill=tk.X, pady=3)
        ttk.Label(wf, text="Port:").pack(side=tk.LEFT, padx=5)
        self.wifi_port = ttk.Entry(wf, width=8)
        self.wifi_port.insert(0, "5555")
        self.wifi_port.pack(side=tk.LEFT, padx=5)
        self._btn(
            wf,
            "📡 Enable",
            lambda: self.threaded(self.enable_wifi_adb),
            style="Accent.TButton",
        ).pack(side=tk.LEFT, padx=5)
        wf2 = ttk.Frame(g)
        wf2.pack(fill=tk.X, pady=3)
        ttk.Label(wf2, text="IP:Port:").pack(side=tk.LEFT, padx=5)
        self.wifi_connect = ttk.Entry(wf2, width=20)
        self.wifi_connect.insert(0, "192.168.1.100:5555")
        self.wifi_connect.pack(side=tk.LEFT, padx=5)
        self._btn(wf2, "🔗 Connect", lambda: self.threaded(self.connect_wifi_adb)).pack(
            side=tk.LEFT, padx=2
        )
        self._btn(
            wf2, "❌ Disconnect", lambda: self.threaded(self.disconnect_wifi_adb)
        ).pack(side=tk.LEFT, padx=2)
        self._btn(
            wf2, "🔌 USB", lambda: self.threaded(lambda: self.adb_serial("usb"))
        ).pack(side=tk.LEFT, padx=2)

        # Android 11+ Wireless Pairing
        g_pair = self.make_group(c, "📡 Wireless Pairing (Android 11+)", 0, 1)
        prf = ttk.Frame(g_pair)
        prf.pack(fill=tk.X, pady=3)
        ttk.Label(prf, text="IP:Port:").pack(side=tk.LEFT, padx=5)
        self.pair_addr = ttk.Entry(prf, width=20)
        self.pair_addr.pack(side=tk.LEFT, padx=5)
        ttk.Label(prf, text="Code:").pack(side=tk.LEFT, padx=5)
        self.pair_code = ttk.Entry(prf, width=10)
        self.pair_code.pack(side=tk.LEFT, padx=5)
        self._btn(
            prf,
            "🔗 Pair",
            lambda: self.threaded(self.wifi_pair),
            style="Accent.TButton",
        ).pack(side=tk.LEFT, padx=5)

        g2 = self.make_group(c, "🔀 Port Forward", 1, 0)
        pf = ttk.Frame(g2)
        pf.pack(fill=tk.X, pady=3)
        ttk.Label(pf, text="Local:").pack(side=tk.LEFT, padx=5)
        self.fwd_local = ttk.Entry(pf, width=12)
        self.fwd_local.insert(0, "tcp:8080")
        self.fwd_local.pack(side=tk.LEFT, padx=5)
        ttk.Label(pf, text="Remote:").pack(side=tk.LEFT, padx=5)
        self.fwd_remote = ttk.Entry(pf, width=12)
        self.fwd_remote.insert(0, "tcp:8080")
        self.fwd_remote.pack(side=tk.LEFT, padx=5)
        pf2 = ttk.Frame(g2)
        pf2.pack(fill=tk.X, pady=3)
        for txt, cmd in [
            ("Forward", self.port_forward),
            ("Reverse", self.port_reverse),
            ("List", lambda: self.adb_serial("forward", "--list")),
            ("Remove All", lambda: self.adb_serial("forward", "--remove-all")),
        ]:
            self._btn(pf2, txt, lambda c=cmd: self.threaded(c)).pack(
                side=tk.LEFT, padx=3
            )

        g3 = self.make_group(c, "ℹ️ Network Info", 1, 1)
        nf = ttk.Frame(g3)
        nf.pack(fill=tk.X)
        for i, (txt, cmd) in enumerate(
            [
                ("IP Addr", lambda: self.adb_serial("shell", "ip", "addr", "show")),
                ("WiFi", lambda: self.adb_serial("shell", "dumpsys", "wifi")),
                ("ifconfig", lambda: self.adb_serial("shell", "ifconfig")),
                ("Netstat", lambda: self.adb_serial("shell", "netstat", "-tlnp")),
                ("Route", lambda: self.adb_serial("shell", "ip", "route")),
                ("DNS", lambda: self.adb_serial("shell", "getprop", "net.dns1")),
                (
                    "Ping 8.8.8.8",
                    lambda: self.adb_serial(
                        "shell", "ping", "-c", "4", "8.8.8.8", timeout=15
                    ),
                ),
                ("ARP", lambda: self.adb_serial("shell", "ip", "neigh")),
                (
                    "MAC",
                    lambda: self.adb_serial(
                        "shell", "cat", "/sys/class/net/wlan0/address"
                    ),
                ),
            ]
        ):
            self._btn(nf, txt, lambda c=cmd: self.threaded(c), width=12).grid(
                row=i // 3, column=i % 3, padx=2, pady=2, sticky="ew"
            )

    def enable_wifi_adb(self):
        port = self.wifi_port.get().strip()
        self.adb_serial("tcpip", port)
        time.sleep(2)
        ok, out = self.adb_serial("shell", "ip", "route")
        if ok:
            m = re.search(r"src\s+(\d+\.\d+\.\d+\.\d+)", out)
            if m:
                ip = m.group(1)
                self.wifi_connect.delete(0, tk.END)
                self.wifi_connect.insert(0, f"{ip}:{port}")
                self.log(f"Device IP: {ip}:{port}", "success")

    def connect_wifi_adb(self):
        addr = self.wifi_connect.get().strip()
        if addr:
            self.adb("connect", addr)

    def disconnect_wifi_adb(self):
        addr = self.wifi_connect.get().strip()
        self.adb("disconnect", addr if addr else "")

    def wifi_pair(self):
        addr = self.pair_addr.get().strip()
        code = self.pair_code.get().strip()
        if addr and code:
            self.adb("pair", addr, code)

    def port_forward(self):
        l, r = self.fwd_local.get().strip(), self.fwd_remote.get().strip()
        if l and r:
            self.adb_serial("forward", l, r)

    def port_reverse(self):
        l, r = self.fwd_local.get().strip(), self.fwd_remote.get().strip()
        if l and r:
            self.adb_serial("reverse", r, l)

    # ──────────────────────────────────────────────────────
    #  TAB: PERFORMANCE
    # ──────────────────────────────────────────────────────
    def build_tab_performance(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=" ⚙️ Performance ")
        c = self.make_scrollable(tab)
        c.columnconfigure((0, 1), weight=1)

        g = self.make_group(c, "📊 CPU", 0, 0)
        for txt, cmd in [
            ("CPU Info", lambda: self.adb_serial("shell", "cat", "/proc/cpuinfo")),
            (
                "CPU Freq",
                lambda: self.adb_serial(
                    "shell",
                    "cat",
                    "/sys/devices/system/cpu/cpu0/cpufreq/scaling_cur_freq",
                ),
            ),
            (
                "CPU Governor",
                lambda: self.adb_serial(
                    "shell",
                    "cat",
                    "/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor",
                ),
            ),
            (
                "Available Governors",
                lambda: self.adb_serial(
                    "shell",
                    "cat",
                    "/sys/devices/system/cpu/cpu0/cpufreq/scaling_available_governors",
                ),
            ),
            (
                "Set Performance (root)",
                lambda: self.adb_serial(
                    "shell",
                    "su",
                    "-c",
                    "echo performance > /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor",
                ),
            ),
            (
                "Set Powersave (root)",
                lambda: self.adb_serial(
                    "shell",
                    "su",
                    "-c",
                    "echo powersave > /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor",
                ),
            ),
            (
                "CPU Online",
                lambda: self.adb_serial(
                    "shell", "cat", "/sys/devices/system/cpu/online"
                ),
            ),
            ("Top Processes", lambda: self.adb_serial("shell", "top", "-bn1", "-n10")),
        ]:
            self._btn(g, txt, lambda c=cmd: self.threaded(c)).pack(
                fill=tk.X, padx=5, pady=1
            )

        g2 = self.make_group(c, "💾 Memory", 0, 1)
        for txt, cmd in [
            ("MemInfo", lambda: self.adb_serial("shell", "cat", "/proc/meminfo")),
            ("Free -h", lambda: self.adb_serial("shell", "free", "-h")),
            ("Procrank", lambda: self.adb_serial("shell", "procrank", timeout=15)),
            ("Dump Meminfo", lambda: self.adb_serial("shell", "dumpsys", "meminfo")),
            (
                "Low Memory Killer",
                lambda: self.adb_serial(
                    "shell", "cat", "/sys/module/lowmemorykiller/parameters/minfree"
                ),
            ),
            ("Swap Info", lambda: self.adb_serial("shell", "cat", "/proc/swaps")),
            (
                "Zram Info",
                lambda: self.adb_serial("shell", "cat", "/sys/block/zram0/disksize"),
            ),
            (
                "Drop Caches (root)",
                lambda: self.adb_serial(
                    "shell", "su", "-c", "echo 3 > /proc/sys/vm/drop_caches"
                ),
            ),
        ]:
            self._btn(g2, txt, lambda c=cmd: self.threaded(c)).pack(
                fill=tk.X, padx=5, pady=1
            )

        g3 = self.make_group(c, "🔋 Battery & Power", 1, 0)
        for txt, cmd in [
            ("Battery Stats", lambda: self.adb_serial("shell", "dumpsys", "battery")),
            (
                "Battery History",
                lambda: self.adb_serial("shell", "dumpsys", "batterystats"),
            ),
            ("Power Profile", lambda: self.adb_serial("shell", "dumpsys", "power")),
            (
                "Set Level (fake)",
                lambda: self.adb_serial(
                    "shell", "dumpsys", "battery", "set", "level", "100"
                ),
            ),
            (
                "Unplug (fake)",
                lambda: self.adb_serial("shell", "dumpsys", "battery", "unplug"),
            ),
            (
                "Reset Battery",
                lambda: self.adb_serial("shell", "dumpsys", "battery", "reset"),
            ),
            (
                "Charge Stats",
                lambda: self.adb_serial(
                    "shell", "cat", "/sys/class/power_supply/battery/status"
                ),
            ),
            (
                "Temperature",
                lambda: self.adb_serial(
                    "shell", "dumpsys", "battery", "|", "grep", "temperature"
                ),
            ),
        ]:
            self._btn(g3, txt, lambda c=cmd: self.threaded(c)).pack(
                fill=tk.X, padx=5, pady=1
            )

        g4 = self.make_group(c, "🌡 Thermal & GPU", 1, 1)
        for txt, cmd in [
            (
                "Thermal Zones",
                lambda: self.adb_serial(
                    "shell",
                    "for",
                    "f",
                    "in",
                    "/sys/class/thermal/thermal_zone*/temp;",
                    "do",
                    "echo",
                    "$f:",
                    "$(cat",
                    "$f);",
                    "done",
                ),
            ),
            (
                "Thermal Service",
                lambda: self.adb_serial("shell", "dumpsys", "thermalservice"),
            ),
            (
                "GPU Info",
                lambda: self.adb_serial(
                    "shell", "dumpsys", "SurfaceFlinger", "--latency"
                ),
            ),
            (
                "GPU Frequency",
                lambda: self.adb_serial(
                    "shell", "cat", "/sys/class/kgsl/kgsl-3d0/gpuclk"
                ),
            ),
            (
                "FPS (SurfaceFlinger)",
                lambda: self.adb_serial(
                    "shell", "dumpsys", "SurfaceFlinger", "--latency"
                ),
            ),
            (
                "Animation Scales",
                lambda: [
                    self.adb_serial(
                        "shell", "settings", "get", "global", "window_animation_scale"
                    ),
                    self.adb_serial(
                        "shell",
                        "settings",
                        "get",
                        "global",
                        "transition_animation_scale",
                    ),
                ],
            ),
            (
                "Disable Animations",
                lambda: [
                    self.adb_serial(
                        "shell",
                        "settings",
                        "put",
                        "global",
                        "window_animation_scale",
                        "0",
                    ),
                    self.adb_serial(
                        "shell",
                        "settings",
                        "put",
                        "global",
                        "transition_animation_scale",
                        "0",
                    ),
                    self.adb_serial(
                        "shell",
                        "settings",
                        "put",
                        "global",
                        "animator_duration_scale",
                        "0",
                    ),
                ],
            ),
            (
                "Enable Animations",
                lambda: [
                    self.adb_serial(
                        "shell",
                        "settings",
                        "put",
                        "global",
                        "window_animation_scale",
                        "1",
                    ),
                    self.adb_serial(
                        "shell",
                        "settings",
                        "put",
                        "global",
                        "transition_animation_scale",
                        "1",
                    ),
                    self.adb_serial(
                        "shell",
                        "settings",
                        "put",
                        "global",
                        "animator_duration_scale",
                        "1",
                    ),
                ],
            ),
        ]:
            self._btn(g4, txt, lambda c=cmd: self.threaded(c)).pack(
                fill=tk.X, padx=5, pady=1
            )

    # ──────────────────────────────────────────────────────
    #  TAB: BACKUP
    # ──────────────────────────────────────────────────────
    def build_tab_backup(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=" 💾 Backup ")
        c = self.make_scrollable(tab)
        c.columnconfigure((0, 1), weight=1)

        g = self.make_group(c, "💾 ADB Backup", 0, 0)
        self.bk_apk = tk.BooleanVar(value=True)
        self.bk_shared = tk.BooleanVar(value=True)
        self.bk_system = tk.BooleanVar(value=True)
        self.bk_all = tk.BooleanVar(value=True)
        for txt, var in [
            ("APKs", self.bk_apk),
            ("Shared", self.bk_shared),
            ("System", self.bk_system),
            ("All", self.bk_all),
        ]:
            ttk.Checkbutton(g, text=txt, variable=var).pack(anchor="w")
        bf = ttk.Frame(g)
        bf.pack(fill=tk.X, pady=5)
        self._btn(
            bf,
            "💾 Full Backup",
            lambda: self.threaded(self.adb_backup),
            style="Accent.TButton",
        ).pack(side=tk.LEFT, padx=5)
        self._btn(bf, "📦 Package", lambda: self.threaded(self.backup_package)).pack(
            side=tk.LEFT, padx=5
        )

        g2 = self.make_group(c, "📂 ADB Restore", 0, 1)
        rf = ttk.Frame(g2)
        rf.pack(fill=tk.X, pady=3)
        self.restore_path = ttk.Entry(rf, width=35)
        self.restore_path.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self._btn(rf, "📂", lambda: self.browse_file(self.restore_path), width=3).pack(
            side=tk.LEFT
        )
        self._btn(
            g2,
            "📂 Restore",
            lambda: self.threaded(self.adb_restore),
            style="Accent.TButton",
        ).pack(fill=tk.X, padx=5, pady=5)

        g3 = self.make_group(c, "🔧 Partition Backup (Root)", 1, 0, 2)
        pbf = ttk.Frame(g3)
        pbf.pack(fill=tk.X, pady=3)
        ttk.Label(pbf, text="Part:").pack(side=tk.LEFT, padx=5)
        self.dd_partition = ttk.Combobox(pbf, values=PARTITIONS[:15], width=12)
        self.dd_partition.set("boot")
        self.dd_partition.pack(side=tk.LEFT, padx=5)
        self._btn(
            pbf, "💾 Backup (dd)", lambda: self.threaded(self.backup_partition_dd)
        ).pack(side=tk.LEFT, padx=3)
        self._btn(
            pbf,
            "📂 Restore (dd)",
            lambda: self.threaded(self.restore_partition_dd),
            style="Danger.TButton",
        ).pack(side=tk.LEFT, padx=3)
        self._btn(
            pbf,
            "💾 MTK Read",
            lambda: self.threaded(self.mtk_backup_part),
            style="Purple.TButton",
        ).pack(side=tk.LEFT, padx=3)

        for txt, cmd in [
            ("💾 Full Phone Backup (ADB+dd)", lambda: self.full_phone_backup()),
            (
                "💾 Backup All Partitions (MTK)",
                lambda: self.mtk_cmd("rl", "full_backup_mtk", timeout=600),
            ),
            ("💾 Backup EFS/IMEI (root)", lambda: self.backup_efs()),
            (
                "💾 Backup NVRAM (MTK)",
                lambda: self.mtk_cmd("r", "nvram", "nvram_backup.bin", timeout=120),
            ),
            (
                "💾 Backup Modem",
                lambda: self.adb_serial(
                    "shell",
                    "su",
                    "-c",
                    "dd if=/dev/block/by-name/modem of=/sdcard/modem_backup.img",
                ),
            ),
            ("📥 Pull /sdcard/", lambda: self.backup_sdcard()),
        ]:
            self._btn(
                # ✅ СТАЛО (исправлено):
                g, txt, lambda c=cmd: self.threaded(c), style="Accent.TButton"
            ).pack(fill=tk.X, padx=5, pady=2)

    def adb_backup(self):
        save = filedialog.asksaveasfilename(
            defaultextension=".ab",
            initialfile=f"backup_{datetime.now().strftime('%Y%m%d')}.ab",
        )
        if not save:
            return
        args = ["backup", "-f", save]
        if self.bk_all.get():
            args.append("-all")
        if self.bk_apk.get():
            args.append("-apk")
        if self.bk_shared.get():
            args.append("-shared")
        if self.bk_system.get():
            args.append("-system")
        self.adb_serial(*args, timeout=600)

    def backup_package(self):
        pkg = simpledialog.askstring(
            "Backup Package", "Package name:", parent=self.root
        )
        if pkg:
            save = filedialog.asksaveasfilename(
                defaultextension=".ab", initialfile=f"{pkg}_backup.ab"
            )
            if save:
                self.adb_serial("backup", "-f", save, "-apk", pkg, timeout=300)

    def adb_restore(self):
        path = self.restore_path.get()
        if path and os.path.isfile(path):
            if messagebox.askyesno(
                "Confirm", "Restore backup? This may overwrite data."
            ):
                self.adb_serial("restore", path, timeout=600)

    def backup_partition_dd(self):
        part = self.dd_partition.get()
        if not part:
            return
        save = filedialog.asksaveasfilename(
            defaultextension=".img", initialfile=f"{part}_backup.img"
        )
        if save:
            remote = f"/sdcard/{part}_bk.img"
            self.adb_serial(
                "shell",
                "su",
                "-c",
                f"dd if=/dev/block/by-name/{part} of={remote} bs=4096",
                timeout=300,
            )
            self.adb_serial("pull", remote, save, timeout=300)
            self.adb_serial("shell", "rm", remote)
            self.log(f"Partition {part} backed up to {save}", "success")

    def restore_partition_dd(self):
        part = self.dd_partition.get()
        if not part:
            return
        img = filedialog.askopenfilename(filetypes=[("IMG", "*.img"), ("All", "*.*")])
        if img and messagebox.askyesno(
            "⚠️ DANGER", f"Restore {part}? This can BRICK your device!"
        ):
            remote = f"/sdcard/{part}_rest.img"
            self.adb_serial("push", img, remote, timeout=300)
            self.adb_serial(
                "shell",
                "su",
                "-c",
                f"dd if={remote} of=/dev/block/by-name/{part} bs=4096",
                timeout=300,
            )
            self.adb_serial("shell", "rm", remote)
            self.log(f"Partition {part} restored", "success")

    def mtk_backup_part(self):
        part = self.dd_partition.get()
        if part:
            save = filedialog.asksaveasfilename(
                defaultextension=".img", initialfile=f"{part}_mtk_backup.img"
            )
            if save:
                self.mtk_cmd("r", part, save, timeout=300)

    def full_phone_backup(self):
        d = filedialog.askdirectory(title="Save full backup to...")
        if not d:
            return
        self.log("=== FULL PHONE BACKUP ===", "warning")
        critical = ["boot", "recovery", "vbmeta", "dtbo", "lk", "preloader", "logo"]
        for part in critical:
            out_file = os.path.join(d, f"{part}.img")
            remote = f"/sdcard/{part}_bk.img"
            self.log(f"Backing up {part}...", "info")
            ok, _ = self.adb_serial(
                "shell",
                "su",
                "-c",
                f"dd if=/dev/block/by-name/{part} of={remote} bs=4096",
                timeout=120,
            )
            if ok:
                self.adb_serial("pull", remote, out_file, timeout=120)
                self.adb_serial("shell", "rm", remote)
        self.log(f"Full backup saved to {d}", "success")

    def backup_efs(self):
        save = filedialog.askdirectory(title="Save EFS backup to...")
        if save:
            self.adb_serial(
                "shell",
                "su",
                "-c",
                f"dd if=/dev/block/by-name/efs of=/sdcard/efs_backup.img",
                timeout=120,
            )
            self.adb_serial(
                "pull",
                "/sdcard/efs_backup.img",
                os.path.join(save, "efs_backup.img"),
                timeout=120,
            )
            self.adb_serial("shell", "rm", "/sdcard/efs_backup.img")
            # Also try tar method
            self.adb_serial(
                "shell", "su", "-c", "tar cvf /sdcard/efs_tar.tar /efs", timeout=120
            )
            self.adb_serial(
                "pull",
                "/sdcard/efs_tar.tar",
                os.path.join(save, "efs_tar.tar"),
                timeout=120,
            )
            self.adb_serial("shell", "rm", "/sdcard/efs_tar.tar")
            self.log("EFS/IMEI backup done", "success")

    def backup_sdcard(self):
        save = filedialog.askdirectory(title="Pull /sdcard/ to...")
        if save:
            self.adb_serial("pull", "/sdcard/", save, timeout=600)

    # ──────────────────────────────────────────────────────
    #  TAB: TOOLKIT
    # ──────────────────────────────────────────────────────
    def build_tab_toolkit(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=" 🧰 Toolkit ")
        c = self.make_scrollable(tab)
        c.columnconfigure((0, 1), weight=1)

        g = self.make_group(c, "🧰 Quick Actions", 0, 0)
        actions = [
            ("📸 Screenshot → PC", self.take_screenshot),
            ("🎬 Screen Record 10s", lambda: self.screen_record(10)),
            ("🎬 Screen Record 30s", lambda: self.screen_record(30)),
            ("🎬 Screen Record 60s", lambda: self.screen_record(60)),
            ("📋 Copy Logcat → Clipboard", self.logcat_to_clipboard),
            ("📋 Device Info → Clipboard", self.device_info_to_clipboard),
            (
                "🔊 Max Volume",
                lambda: self.adb_serial(
                    "shell", "cmd", "media_session", "volume", "--set", "15"
                ),
            ),
            (
                "🔇 Mute Volume",
                lambda: self.adb_serial(
                    "shell", "cmd", "media_session", "volume", "--set", "0"
                ),
            ),
            (
                "📱 Rotate Portrait",
                lambda: self.adb_serial(
                    "shell", "settings", "put", "system", "user_rotation", "0"
                ),
            ),
            (
                "📱 Rotate Landscape",
                lambda: self.adb_serial(
                    "shell", "settings", "put", "system", "user_rotation", "1"
                ),
            ),
            (
                "💡 Brightness Max",
                lambda: self.adb_serial(
                    "shell", "settings", "put", "system", "screen_brightness", "255"
                ),
            ),
            (
                "💡 Brightness Min",
                lambda: self.adb_serial(
                    "shell", "settings", "put", "system", "screen_brightness", "10"
                ),
            ),
            (
                "🔒 Lock Screen",
                lambda: self.adb_serial("shell", "input", "keyevent", "26"),
            ),
            (
                "🔓 Unlock Screen",
                lambda: self.adb_serial("shell", "input", "keyevent", "82"),
            ),
            ("🏠 Go Home", lambda: self.adb_serial("shell", "input", "keyevent", "3")),
            ("◀ Go Back", lambda: self.adb_serial("shell", "input", "keyevent", "4")),
            (
                "📱 Recent Apps",
                lambda: self.adb_serial("shell", "input", "keyevent", "187"),
            ),
            (
                "⚙️ Open Settings",
                lambda: self.adb_serial(
                    "shell", "am", "start", "-a", "android.settings.SETTINGS"
                ),
            ),
        ]
        for i, (txt, cmd) in enumerate(actions):
            self._btn(g, txt, lambda c=cmd: self.threaded(c), width=25).grid(
                row=i // 2, column=i % 2, padx=3, pady=2, sticky="ew"
            )
        g.columnconfigure((0, 1), weight=1)

        g2 = self.make_group(c, "🔧 Factory Reset", 1, 0)
        ttk.Label(
            g2,
            text="⚠️ THESE ACTIONS WILL ERASE DATA!",
            foreground=DARK_ERROR,
            background=DARK_FRAME,
            font=("Segoe UI", 10, "bold"),
        ).pack(pady=5)
        for txt, cmd in [
            (
                "🗑 Factory Reset (ADB recovery)",
                lambda: self.adb_serial(
                    "shell",
                    "am",
                    "broadcast",
                    "-a",
                    "android.intent.action.FACTORY_RESET",
                ),
            ),
            ("🗑 Wipe Data (fastboot -w)", lambda: self.fastboot_serial("-w")),
            (
                "🗑 Wipe Data (recovery wipe)",
                lambda: self.adb_serial("shell", "recovery", "--wipe_data"),
            ),
            (
                "🗑 Erase Userdata (fastboot)",
                lambda: self.fastboot_serial("erase", "userdata"),
            ),
            (
                "🗑 Erase Cache (fastboot)",
                lambda: self.fastboot_serial("erase", "cache"),
            ),
            (
                "🗑 Wipe Data + Cache (MTK)",
                lambda: [
                    self.mtk_cmd("e", "userdata", timeout=120),
                    self.mtk_cmd("e", "cache", timeout=60),
                ],
            ),
        ]:
            self._btn(
                g2,
                txt,
                lambda c=cmd: self.threaded(
                    lambda: (
                        c()
                        if messagebox.askyesno(
                            "⚠️ DANGER", "This will ERASE data! Continue?"
                        )
                        else None
                    )
                ),
                style="Danger.TButton",
            ).pack(fill=tk.X, padx=5, pady=2)

        g3 = self.make_group(c, "🛠 Repair Tools", 1, 1)
        for txt, cmd in [
            (
                "Fix GPS (delete cache)",
                lambda: self.adb_serial("shell", "su", "-c", "rm -rf /data/gps/*"),
            ),
            (
                "Fix WiFi (reset)",
                lambda: [
                    self.adb_serial("shell", "svc", "wifi", "disable"),
                    time.sleep(1),
                    self.adb_serial("shell", "svc", "wifi", "enable"),
                ],
            ),
            (
                "Clear Dalvik Cache",
                lambda: self.adb_serial(
                    "shell", "su", "-c", "rm -rf /data/dalvik-cache/*"
                ),
            ),
            (
                "Fix Permissions",
                lambda: self.adb_serial("shell", "su", "-c", "restorecon -Rv /data"),
            ),
            (
                "Rebuild Media DB",
                lambda: self.adb_serial(
                    "shell",
                    "am",
                    "broadcast",
                    "-a",
                    "android.intent.action.MEDIA_MOUNTED",
                    "-d",
                    "file:///sdcard",
                ),
            ),
            (
                "Trim FSTRIM",
                lambda: self.adb_serial("shell", "su", "-c", "fstrim -v /data"),
            ),
            ("Sync", lambda: self.adb_serial("shell", "sync")),
            (
                "Remount RW",
                lambda: self.adb_serial("shell", "su", "-c", "mount -o remount,rw /"),
            ),
        ]:
            self._btn(g3, txt, lambda c=cmd: self.threaded(c)).pack(
                fill=tk.X, padx=5, pady=2
            )

        g4 = self.make_group(c, "📝 Custom Script Runner", 2, 0, 2)
        sf = ttk.Frame(g4)
        sf.pack(fill=tk.X, pady=3)
        ttk.Label(sf, text="Script (.sh / .bat):").pack(side=tk.LEFT, padx=5)
        self.script_path = ttk.Entry(sf, width=50)
        self.script_path.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self._btn(sf, "📂", lambda: self.browse_file(self.script_path), width=3).pack(
            side=tk.LEFT
        )
        sf2 = ttk.Frame(g4)
        sf2.pack(fill=tk.X, pady=3)
        self._btn(
            sf2,
            "▶ Run on PC",
            lambda: self.threaded(self.run_local_script),
            style="Accent.TButton",
        ).pack(side=tk.LEFT, padx=5)
        self._btn(
            sf2,
            "📤 Push & Run on Device",
            lambda: self.threaded(self.push_and_run_script),
            style="Warning.TButton",
        ).pack(side=tk.LEFT, padx=5)

        g5 = self.make_group(c, "📝 Batch ADB Commands", 3, 0, 2)
        self.batch_text = scrolledtext.ScrolledText(
            g5,
            height=6,
            bg=DARK_ENTRY,
            fg=DARK_FG,
            font=("Consolas", 9),
            insertbackground=DARK_FG,
        )
        self.batch_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=3)
        self.batch_text.insert(
            "1.0",
            "# Enter commands one per line\n# Lines starting with # are comments\nshell getprop ro.product.model\nshell getprop ro.build.version.release",
        )
        bf = ttk.Frame(g5)
        bf.pack(fill=tk.X, pady=3)
        self._btn(
            bf,
            "▶ Execute All",
            lambda: self.threaded(self.run_batch_commands),
            style="Accent.TButton",
        ).pack(side=tk.LEFT, padx=5)
        self._btn(bf, "💾 Save Script", self.save_batch_script).pack(
            side=tk.LEFT, padx=5
        )
        self._btn(bf, "📂 Load Script", self.load_batch_script).pack(
            side=tk.LEFT, padx=5
        )

    def logcat_to_clipboard(self):
        ok, out = self.adb_serial("logcat", "-d", "-t", "50", timeout=10)
        if ok:
            self.root.clipboard_clear()
            self.root.clipboard_append(out)
            self.log("Logcat copied to clipboard", "success")

    def device_info_to_clipboard(self):
        info_lines = []
        for prop in [
            "ro.product.model",
            "ro.product.brand",
            "ro.build.version.release",
            "ro.build.version.sdk",
            "ro.serialno",
            "ro.board.platform",
            "ro.build.version.security_patch",
            "ro.bootloader",
        ]:
            ok, val = self.adb_serial("shell", "getprop", prop)
            if ok and val:
                info_lines.append(f"{prop} = {val}")
        text = "\n".join(info_lines)
        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        self.log("Device info copied to clipboard", "success")

    def run_local_script(self):
        path = self.script_path.get()
        if not path or not os.path.isfile(path):
            self.log("Select a script file", "error")
            return
        if sys.platform == "win32":
            self.run_cmd(["cmd", "/c", path], timeout=120, shell=True)
        else:
            self.run_cmd(["bash", path], timeout=120)

    def push_and_run_script(self):
        path = self.script_path.get()
        if not path or not os.path.isfile(path):
            self.log("Select a script file", "error")
            return
        remote = f"/sdcard/{os.path.basename(path)}"
        self.adb_serial("push", path, remote, timeout=60)
        self.adb_serial("shell", "su", "-c", f"chmod 755 {remote}")
        self.adb_serial("shell", "su", "-c", f"sh {remote}", timeout=120)

    def run_batch_commands(self):
        text = self.batch_text.get("1.0", tk.END).strip()
        if not text:
            return
        self.log("=== BATCH EXECUTION ===", "warning")
        for line in text.split("\n"):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            self.log(f">>> {line}", "cmd")
            args = line.split()
            self.adb_serial(*args, timeout=30)
            time.sleep(0.3)
        self.log("=== BATCH COMPLETE ===", "success")

    def save_batch_script(self):
        path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text", "*.txt"), ("All", "*.*")],
            initialfile="batch_commands.txt",
        )
        if path:
            with open(path, "w", encoding="utf-8") as f:
                f.write(self.batch_text.get("1.0", tk.END))
            self.log(f"Script saved: {path}", "success")

    def load_batch_script(self):
        path = filedialog.askopenfilename(filetypes=[("Text", "*.txt"), ("All", "*.*")])
        if path:
            with open(path, "r", encoding="utf-8") as f:
                self.batch_text.delete("1.0", tk.END)
                self.batch_text.insert("1.0", f.read())
            self.log(f"Script loaded: {path}", "success")

    # ──────────────────────────────────────────────────────
    #  TAB: SETTINGS
    # ──────────────────────────────────────────────────────
    def build_tab_settings(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=" ⚙️ Settings ")
        c = self.make_scrollable(tab)
        c.columnconfigure(0, weight=1)

        g = self.make_group(c, "📂 Platform-tools Path", 0, 0)
        pf = ttk.Frame(g)
        pf.pack(fill=tk.X, pady=3)
        ttk.Label(pf, text="Path:").pack(side=tk.LEFT, padx=5)
        pt_entry = ttk.Entry(pf, textvariable=self.platform_tools_path, width=60)
        pt_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self._btn(
            pf, "📂 Browse", lambda: self._browse_set_path(self.platform_tools_path)
        ).pack(side=tk.LEFT, padx=3)
        self._btn(
            pf, "🔍 Auto-Detect", lambda: self.threaded(self.auto_detect_platform_tools)
        ).pack(side=tk.LEFT, padx=3)
        self._btn(
            pf, "✅ Test", lambda: self.threaded(lambda: self.adb("version"))
        ).pack(side=tk.LEFT, padx=3)

        g2 = self.make_group(c, "📂 MTK Client Path", 1, 0)
        mf = ttk.Frame(g2)
        mf.pack(fill=tk.X, pady=3)
        ttk.Label(mf, text="Path:").pack(side=tk.LEFT, padx=5)
        mk_entry = ttk.Entry(mf, textvariable=self.mtk_client_path, width=60)
        mk_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self._btn(
            mf, "📂 Browse", lambda: self._browse_set_path(self.mtk_client_path)
        ).pack(side=tk.LEFT, padx=3)
        self._btn(
            mf, "🔍 Auto-Detect", lambda: self.threaded(self.auto_detect_mtk_client)
        ).pack(side=tk.LEFT, padx=3)

        g3 = self.make_group(c, "📂 EDL Tool Path", 2, 0)
        ef = ttk.Frame(g3)
        ef.pack(fill=tk.X, pady=3)
        ttk.Label(ef, text="Path:").pack(side=tk.LEFT, padx=5)
        edl_entry = ttk.Entry(ef, textvariable=self.edl_tool_path, width=60)
        edl_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self._btn(
            ef, "📂 Browse", lambda: self._browse_set_path(self.edl_tool_path)
        ).pack(side=tk.LEFT, padx=3)

        g4 = self.make_group(c, "💾 Configuration", 3, 0)
        cf = ttk.Frame(g4)
        cf.pack(fill=tk.X, pady=5)
        self._btn(
            cf,
            "💾 Save Config",
            lambda: [self.save_config(), self.log("Config saved", "success")],
            style="Accent.TButton",
        ).pack(side=tk.LEFT, padx=5)
        self._btn(
            cf,
            "🔄 Reload Config",
            lambda: [self.load_config(), self.log("Config reloaded", "success")],
        ).pack(side=tk.LEFT, padx=5)
        self._btn(cf, "🗑 Reset Config", self.reset_config, style="Danger.TButton").pack(
            side=tk.LEFT, padx=5
        )
        self._btn(cf, "📋 Show Config", self.show_config).pack(side=tk.LEFT, padx=5)

        g5 = self.make_group(c, "📊 About", 4, 0)
        about_text = f"""
╔══════════════════════════════════════════════════════════════╗
║                 {APP_TITLE}                                  ║
║                                                              ║
║  Version: {APP_VERSION}                                      ║
║  Functions: {self.func_count}+ and counting                  ║
║  Python: {sys.version.split()[0]}                            ║
║  Platform: {sys.platform}                                    ║
║  By - ╚Pr0stoStp╗                                            ║
║  Supports:                                                   ║
║  • ADB (Android Debug Bridge)                                ║
║  • Fastboot / Fastbootd                                      ║
║  • MTK BROM (MediaTek via mtkclient)                         ║
║  • Qualcomm EDL 9008 (via edlclient)                         ║
║  • Samsung Download Mode                                     ║
║  • Xiaomi/MIUI specific tools                                ║
║                                                              ║
║  ⚠️ Use at your own risk! Unlocking/flashing can brick       ║
║    your device and void warranty.                            ║
╚══════════════════════════════════════════════════════════════╝
"""
        about_label = tk.Text(
            g5,
            height=18,
            bg=DARK_FRAME,
            fg=DARK_ACCENT,
            font=("Consolas", 9),
            borderwidth=0,
            wrap=tk.NONE,
        )
        about_label.insert("1.0", about_text)
        about_label.configure(state="disabled")
        about_label.pack(fill=tk.X, padx=5, pady=5)

        g6 = self.make_group(c, "🔧 Driver Install Helpers", 5, 0)
        df = ttk.Frame(g6)
        df.pack(fill=tk.X, pady=3)
        for txt, cmd in [
            (
                "📥 Download Platform-tools (web)",
                lambda: self.open_url(
                    "https://developer.android.com/tools/releases/platform-tools"
                ),
            ),
            (
                "📥 Download MTK Client (web)",
                lambda: self.open_url("https://github.com/bkerler/mtkclient"),
            ),
            (
                "📥 Download EDL Client (web)",
                lambda: self.open_url("https://github.com/bkerler/edl"),
            ),
            (
                "📥 Mediatek USB Drivers",
                lambda: self.open_url(
                    "https://mediatek.com/products/smartphones/mediatek-usb-driver"
                ),
            ),
            (
                "📥 Qualcomm USB Drivers",
                lambda: self.open_url("https://qcomdriver.com"),
            ),
            (
                "📥 Samsung USB Drivers",
                lambda: self.open_url(
                    "https://developer.samsung.com/android-usb-driver"
                ),
            ),
            (
                "📥 Google USB Driver",
                lambda: self.open_url(
                    "https://developer.android.com/studio/run/win-usb"
                ),
            ),
            (
                "📥 Universal ADB Driver",
                lambda: self.open_url("https://adb.clockworkmod.com/"),
            ),
        ]:
            self._btn(df, txt, cmd).pack(fill=tk.X, padx=5, pady=1)

    def _browse_set_path(self, var):
        d = filedialog.askdirectory()
        if d:
            var.set(d)
            self.save_config()
            self.log(f"Path set: {d}", "success")

    def reset_config(self):
        if messagebox.askyesno("Reset", "Reset all settings?"):
            self.platform_tools_path.set("")
            self.mtk_client_path.set("")
            self.edl_tool_path.set("")
            self.save_config()
            self.log("Config reset", "warning")

    def show_config(self):
        try:
            with open(CONFIG_FILE, "r") as f:
                self.log(f"Config:\n{f.read()}", "info")
        except Exception:
            self.log("No config file found", "warning")

    def open_url(self, url):
        import webbrowser

        webbrowser.open(url)
        self.log(f"Opened: {url}", "info")

    # ──────────────────────────────────────────────────────
    #  DEVICE MONITORING
    # ──────────────────────────────────────────────────────
    def start_device_monitor(self):
        def _monitor():
            while self.monitoring:
                try:
                    self.refresh_device_silent()
                except Exception:
                    pass
                time.sleep(3)

        threading.Thread(target=_monitor, daemon=True).start()

    def refresh_device(self):
        self.log("Refreshing device status...", "info")
        self._do_refresh()

    def refresh_device_silent(self):
        self._do_refresh(silent=True)

    def _do_refresh(self, silent=False):
        # Check ADB devices
        try:
            cmd = [self.get_adb(), "devices", "-l"]
            kwargs = {
                "stdout": subprocess.PIPE,
                "stderr": subprocess.PIPE,
                "timeout": 5,
            }
            if sys.platform == "win32":
                kwargs["creationflags"] = subprocess.CREATE_NO_WINDOW
            result = subprocess.run(cmd, **kwargs)
            out = result.stdout.decode("utf-8", errors="replace")
            lines = [
                l.strip()
                for l in out.strip().split("\n")
                if l.strip() and not l.startswith("List") and not l.startswith("*")
            ]

            if lines:
                parts = lines[0].split()
                serial = parts[0]
                status = parts[1] if len(parts) > 1 else "unknown"

                self.device_serial.set(serial)

                if status == "device":
                    self.device_status.set("Connected (ADB)")
                    self.device_mode.set("ADB")
                    self._update_status_color(DARK_SUCCESS)
                elif status == "recovery":
                    self.device_status.set("Recovery")
                    self.device_mode.set("Recovery")
                    self._update_status_color(DARK_WARNING)
                elif status == "sideload":
                    self.device_status.set("Sideload")
                    self.device_mode.set("Sideload")
                    self._update_status_color(DARK_WARNING)
                elif status == "unauthorized":
                    self.device_status.set("Unauthorized")
                    self.device_mode.set("ADB (Unauthorized)")
                    self._update_status_color(DARK_ERROR)
                elif status == "offline":
                    self.device_status.set("Offline")
                    self.device_mode.set("Offline")
                    self._update_status_color(DARK_ERROR)
                else:
                    self.device_status.set(status)
                    self.device_mode.set("ADB")
                    self._update_status_color(DARK_WARNING)

                if not silent:
                    self.log(f"Device: {serial} ({status})", "success")
                return
        except Exception:
            pass

        # Check Fastboot devices
        try:
            cmd = [self.get_fastboot(), "devices"]
            kwargs = {
                "stdout": subprocess.PIPE,
                "stderr": subprocess.PIPE,
                "timeout": 5,
            }
            if sys.platform == "win32":
                kwargs["creationflags"] = subprocess.CREATE_NO_WINDOW
            result = subprocess.run(cmd, **kwargs)
            out = result.stdout.decode("utf-8", errors="replace")
            lines = [l.strip() for l in out.strip().split("\n") if l.strip()]

            if lines:
                parts = lines[0].split()
                serial = parts[0]
                mode = parts[1] if len(parts) > 1 else "fastboot"

                self.device_serial.set(serial)
                self.device_mode.set("Fastboot" if mode == "fastboot" else mode.title())
                self.device_status.set("Connected (Fastboot)")
                self._update_status_color(DARK_WARNING)

                if not silent:
                    self.log(f"Device: {serial} (Fastboot)", "warning")
                return
        except Exception:
            pass

        # No device found
        self.device_serial.set("No device")
        self.device_status.set("Disconnected")
        self.device_mode.set("—")
        self._update_status_color(DARK_ERROR)

    def _update_status_color(self, color):
        try:
            self.lbl_status.configure(foreground=color)
        except Exception:
            pass

    # ──────────────────────────────────────────────────────
    #  CLEANUP
    # ──────────────────────────────────────────────────────
    def on_close(self):
        self.monitoring = False
        self.stop_logcat()
        self.save_config()
        try:
            self.root.destroy()
        except Exception:
            pass


# ══════════════════════════════════════════════════════════════
#  MAIN ENTRY POINT
# ══════════════════════════════════════════════════════════════


def main():
    root = tk.Tk()

    # Set icon if available
    try:
        if sys.platform == "win32":
            root.iconbitmap(default="")
    except Exception:
        pass

    # Center window on screen
    root.update_idletasks()
    w, h = 1400, 900
    x = (root.winfo_screenwidth() // 2) - (w // 2)
    y = (root.winfo_screenheight() // 2) - (h // 2)
    root.geometry(f"{w}x{h}+{x}+{y}")

    app = AdvancedUnlockTool(root)
    root.mainloop()


if __name__ == "__main__":
    main()
