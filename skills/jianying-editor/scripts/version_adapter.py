"""
Version Adapter - 版本自适应系统
自动检测剪映版本并选择最佳导出策略
"""

import os
import re
from enum import Enum
from typing import Optional, Tuple


class ExportStrategy(Enum):
    UI_AUTOMATION = "ui_auto"           # 原生UI自动化
    SMART_POPUP_HANDLING = "smart"     # 智能弹窗处理
    FFMPEG_FALLBACK = "ffmpeg"        # FFmpeg备用


class JianYingVersion:
    def __init__(self, major: int, minor: int, patch: int = 0):
        self.major = major
        self.minor = minor
        self.patch = patch
    
    @property
    def version_string(self) -> str:
        return f"{self.major}.{self.minor}.{self.patch}"
    
    @property
    def supports_ui_auto(self) -> bool:
        """5.9及以下版本支持原生UI自动化"""
        return self.major == 5 and self.minor <= 9
    
    @property
    def needs_popup_handling(self) -> bool:
        """6.0及以上版本需要智能弹窗处理"""
        return self.major >= 6


class JianYingVersionAdapter:
    """剪映版本适配器"""
    
    POPUP_PATTERNS = {
        "update_dialog": ["发现新版本", "立即更新", "以后再说"],
        "save_reminder": ["是否保存", "保存", "不保存"],
        "export_quality": ["导出质量", "1080P", "4K"],
        "login_prompt": ["登录", "跳过", "稍后"],
    }
    
    def detect_version(self) -> JianYingVersion:
        """检测剪映版本"""
        # 尝试从注册表读取
        try:
            import winreg
            key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\JianYingPro", 0, winreg.KEY_READ)
            version_str, _ = winreg.QueryValueEx(key, "Version")
            winreg.CloseKey(key)
            
            match = re.match(r"(\d+)\.(\d+)\.?(\d*)", version_str)
            if match:
                major, minor, patch = match.groups()
                return JianYingVersion(int(major), int(minor), int(patch) if patch else 0)
        except Exception:
            pass
        
        # 默认返回6.0
        return JianYingVersion(6, 0, 0)
    
    def get_export_strategy(self, forced: str = "auto") -> Tuple[ExportStrategy, str]:
        """获取最佳导出策略"""
        if forced != "auto":
            return ExportStrategy(forced), f"用户强制指定: {forced}"
        
        version = self.detect_version()
        
        if version.supports_ui_auto:
            return ExportStrategy.UI_AUTOMATION, f"版本 {version.version_string} 支持原生UI自动化"
        elif version.needs_popup_handling:
            return ExportStrategy.SMART_POPUP_HANDLING, f"版本 {version.version_string} 使用智能弹窗处理"
        else:
            return ExportStrategy.FFMPEG_FALLBACK, f"版本 {version.version_string} 使用FFmpeg备用"
    
    def should_auto_dismiss_popup(self, popup_text: str) -> bool:
        """判断弹窗是否可以自动关闭"""
        auto_dismiss = ["update", "广告", "跳过", "later", "close"]
        popup_lower = popup_text.lower()
        return any(p.lower() in popup_lower for p in auto_dismiss)
    
    def get_dismiss_action(self, popup_text: str) -> Optional[str]:
        """获取弹窗的自动关闭按钮"""
        if "新版本" in popup_text or "Update" in popup_text:
            return "以后再说" if "以后再说" in popup_text else "Skip"
        if "广告" in popup_text:
            return "关闭" if "关闭" in popup_text else "Close"
        if "登录" in popup_text or "Login" in popup_text:
            return "跳过" if "跳过" in popup_text else "Later"
        return None
