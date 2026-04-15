"""自动设置虚拟显示器（无头服务器）— 在 import 时执行，Windows/macOS 跳过"""

import logging
import os
import sys as _sys

logger = logging.getLogger(__name__)

# Windows 和 macOS 不需要虚拟显示器（有真实显示器或 Playwright 自带 headless）
if _sys.platform == "linux" and not os.environ.get("DISPLAY"):
    try:
        from xvfbwrapper import Xvfb

        _vdisplay = Xvfb(width=1280, height=800)
        _vdisplay.start()
    except (ImportError, OSError):
        try:
            os.system("Xvfb :99 -screen 0 1280x800x24 &")
            os.environ["DISPLAY"] = ":99"
        except Exception:
            pass


def get_browser_args():
    """根据平台返回合适的 Chromium 启动参数"""
    args = ["--disable-blink-features=AutomationControlled"]
    if _sys.platform == "linux":
        args.extend(["--no-sandbox", "--disable-dev-shm-usage"])
    return args


def get_browser_slow_mo():
    """Windows 渲染较慢，加 slow_mo 避免竞态"""
    return 30 if _sys.platform == "win32" else 0
