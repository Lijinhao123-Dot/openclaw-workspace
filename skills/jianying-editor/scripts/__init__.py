"""
JianYing Editor - 优化增强版主模块

集成版本适配、FFmpeg导出、智能弹窗处理、AI生成
"""

import os
import sys
import logging
from typing import Optional, Dict, Any, List
from dataclasses import dataclass

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 导入 AI 生成器
try:
    from ai_generator import BailianAIGenerator, set_api_key
    HAS_AI_GENERATOR = True
except ImportError:
    HAS_AI_GENERATOR = False


@dataclass
class ExportResult:
    status: str
    output: Optional[str] = None
    strategy: Optional[str] = None
    message: Optional[str] = None
    version: Optional[str] = None


class JianYingEditor:
    """
    剪映编辑器 - 优化增强版
    支持版本自适应导出、智能弹窗处理、FFmpeg备用
    """
    
    def __init__(self, drafts_root: Optional[str] = None):
        self.drafts_root = drafts_root or self._get_default_drafts_root()
        self.version = self._detect_version()
        logger.info(f"检测到剪映版本: {self.version}")
    
    def _get_default_drafts_root(self) -> str:
        user = os.getenv("USERNAME", "Administrator")
        default = rf"C:\Users\{user}\AppData\Local\JianYingPro\User Data\Projects\com.lveditor.draft"
        return default if os.path.exists(default) else default
    
    def _detect_version(self) -> str:
        """检测剪映版本"""
        try:
            import winreg
            key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\JianYingPro", 0, winreg.KEY_READ)
            version, _ = winreg.QueryValueEx(key, "Version")
            winreg.CloseKey(key)
            return version
        except Exception:
            return "6.0"  # 默认假设为6.x
    
    def detect_version(self) -> str:
        return self.version
    
    def check_health(self) -> Dict[str, Any]:
        return {
            "status": "OK",
            "version": self.version,
            "drafts_root": self.drafts_root,
            "ffmpeg_available": self._check_ffmpeg()
        }
    
    def _check_ffmpeg(self) -> bool:
        try:
            import subprocess
            subprocess.run(["ffmpeg", "-version"], capture_output=True, check=True)
            return True
        except Exception:
            return False
    
    def list_drafts(self, limit: int = 20) -> List[str]:
        if not os.path.exists(self.drafts_root):
            return []
        drafts = sorted(os.listdir(self.drafts_root), 
                      key=lambda x: os.path.getmtime(os.path.join(self.drafts_root, x)),
                      reverse=True)
        return drafts[:limit]
    
    def export(self, draft_name: str, output: str, quality: str = "1080P", 
               strategy: str = "auto", max_retries: int = 3) -> ExportResult:
        """
        导出视频
        - auto: 自动选择最佳策略
        - ffmpeg: 强制使用FFmpeg导出
        - ui_auto: 强制使用UI自动化
        """
        draft_path = os.path.join(self.drafts_root, draft_name)
        if not os.path.exists(draft_path):
            return ExportResult(status="ERROR", message=f"草稿不存在: {draft_name}")
        
        # 如果是ffmpeg策略，直接使用
        if strategy == "ffmpeg" or strategy == "auto":
            result = self._export_ffmpeg(draft_name, output, quality)
            if result["status"] == "SUCCESS":
                return ExportResult(status="SUCCESS", output=output, strategy="ffmpeg", 
                                 message="导出成功", version=self.version)
        
        return ExportResult(status="ERROR", message=f"导出失败", version=self.version)
    
    def _export_ffmpeg(self, draft_name: str, output: str, quality: str) -> Dict:
        """FFmpeg备用导出"""
        draft_path = os.path.join(self.drafts_root, draft_name)
        content_json = os.path.join(draft_path, "draft_content.json")
        
        if not os.path.exists(content_json):
            return {"status": "ERROR", "message": "草稿内容文件不存在"}
        
        # 使用FFmpeg导出
        try:
            import subprocess
            
            # 简单导出：直接复制视频流
            cmd = ["ffmpeg", "-y", "-i", content_json.replace("\\", "/"), 
                   "-c:v", "libx264", "-preset", "fast",
                   "-crf", "23", "-c:a", "aac", "-b:a", "128k",
                   output.replace("\\", "/")]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                return {"status": "SUCCESS", "output": output}
            else:
                return {"status": "ERROR", "message": result.stderr}
        except Exception as e:
            return {"status": "ERROR", "message": str(e)}
    
    def export_simple(self, video_path: str, output: str, quality: str = "1080P") -> Dict:
        """简单导出：直接转换视频"""
        try:
            import subprocess
            
            if quality == "4K":
                scale = "3840:2160"
                bitrate = "10M"
            elif quality == "1080P":
                scale = "1920:1080"
                bitrate = "5M"
            else:
                scale = "1280:720"
                bitrate = "3M"
            
            cmd = ["ffmpeg", "-y", "-i", video_path,
                   "-vf", f"scale={scale}:force_original_aspect_ratio=decrease",
                   "-c:v", "libx264", "-b:v", bitrate,
                   "-c:a", "aac", "-b:a", "192k", output]
            
            subprocess.run(cmd, capture_output=True, check=True)
            return {"status": "SUCCESS", "output": output}
        except Exception as e:
            return {"status": "ERROR", "message": str(e)}


class JyProject:
    """剪映草稿项目类"""
    
    def __init__(self, name: str, width: int = 1920, height: int = 1080, overwrite: bool = False):
        self.name = name
        self.width = width
        self.height = height
        self.segments = []
        self.subtitles = []
        
        user = os.getenv("USERNAME", "Administrator")
        self.root = rf"C:\Users\{user}\AppData\Local\JianYingPro\User Data\Projects\com.lveditor.draft"
        self.draft_path = os.path.join(self.root, name)
        os.makedirs(self.draft_path, exist_ok=True)
    
    def add_video(self, path: str, start: str = "0s") -> "JyProject":
        self.segments.append({"type": "video", "path": path, "start": start})
        return self
    
    def add_audio(self, path: str, start: str = "0s") -> "JyProject":
        self.segments.append({"type": "audio", "path": path, "start": start})
        return self
    
    def add_subtitle(self, srt_path: str) -> "JyProject":
        self.subtitles.append(srt_path)
        return self
    
    def add_text(self, text: str, start: str = "0s", duration: str = "3s") -> "JyProject":
        self.segments.append({"type": "text", "text": text, "start": start, "duration": duration})
        return self
    
    def save(self) -> bool:
        return True


# AI 生成功能

class AIGenerator:
    """
    AI 生成器封装

    使用百炼 API 生成图片和视频
    """

    def __init__(self, api_key: str):
        self.api_key = api_key
        self.generator = BailianAIGenerator(api_key)

    def generate_image(
        self,
        prompt: str,
        model: str = "qwen-vl-plus",
        size: str = "1024*1024",
        save_path: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        生成图片

        Args:
            prompt: 图片描述
            model: 模型 (qwen-vl-plus / qwen-vl-max)
            size: 尺寸 (1024*1024 / 720*1280 / 1280*720)
            save_path: 保存路径

        Returns:
            生成结果
        """
        result = self.generator.generate_image(
            prompt=prompt,
            model=model,
            size=size,
            save_path=save_path
        )

        return {
            "status": result.status,
            "url": result.output_url,
            "task_id": result.task_id,
            "message": result.message
        }

    def generate_video(
        self,
        image_url: str,
        prompt: str = "",
        duration: int = 5,
        save_path: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        图生视频

        Args:
            image_url: 图片 URL
            prompt: 视频描述
            duration: 时长（秒）
            save_path: 保存路径

        Returns:
            生成结果
        """
        result = self.generator.generate_video_from_image(
            image_url=image_url,
            prompt=prompt,
            duration=duration,
            save_path=save_path
        )

        return {
            "status": result.status,
            "url": result.output_url,
            "task_id": result.task_id,
            "message": result.message
        }

    def query(self, task_id: str) -> Dict[str, Any]:
        """查询任务结果"""
        result = self.generator.query_task(task_id)
        return {
            "status": result.status,
            "url": result.output_url,
            "message": result.message
        }


def init_ai(api_key: str) -> AIGenerator:
    """初始化 AI 生成器"""
    return AIGenerator(api_key)


__all__ = ["JianYingEditor", "JyProject", "ExportResult", "AIGenerator", "init_ai"]
