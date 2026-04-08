"""
AI Generator - 百炼 AI 图像/视频生成模块

集成阿里巴巴百炼（通义万相）
支持：图片生成、图生视频
"""

import os
import time
import requests
import json
from typing import Optional, Dict, Any, List
from dataclasses import dataclass
from enum import Enum


class GenerationType(Enum):
    IMAGE = "image"
    VIDEO = "video"


@dataclass
class GenerationResult:
    """生成结果"""
    status: str  # success, processing, error
    output_url: Optional[str] = None
    task_id: Optional[str] = None
    message: Optional[str] = None


class BailianAIGenerator:
    """
    阿里巴巴百炼 AI 生成器

    支持：
    - 图片生成：Qwen-Image-2.0-Pro, Qwen-Image-2.0, Qwen-Image-Plus
    - 图生视频：wan2.6-I2V-flash, Wan2.6-I2V
    """

    # 百炼 API 配置
    API_BASE = "https://dashscope.aliyuncs.com/api/v1"
    IMAGE_MODELS = {
        "pro": "qwen-vl-plus",
        "standard": "qwen-vl-max",
        "fast": "qwen-vl-plus",
    }
    
    # 图片生成模型
    IMAGE_MODEL = "qwen-vl-plus"
    
    # 图生视频模型
    VIDEO_MODEL = "wan2.6-i2v-flash"

    def __init__(self, api_key: str):
        """
        初始化生成器

        Args:
            api_key: 百炼 API 密钥
        """
        self.api_key = api_key
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        }

    def generate_image(
        self,
        prompt: str,
        model: str = "qwen-vl-plus",
        size: str = "1024*1024",
        n: int = 1,
        save_path: Optional[str] = None
    ) -> GenerationResult:
        """
        生成图片

        Args:
            prompt: 图片描述
            model: 模型名称
            size: 图片尺寸 (1024*1024, 720*1280, 1280*720)
            n: 生成数量
            save_path: 保存路径（可选）

        Returns:
            GenerationResult: 生成结果
        """
        url = f"{self.API_BASE}/images/generations"

        payload = {
            "model": model,
            "prompt": prompt,
            "n": n,
            "size": size,
        }

        try:
            response = requests.post(url, headers=self.headers, json=payload, timeout=30)
            result = response.json()

            if response.status_code == 200:
                # 同步模式直接返回
                if "data" in result and len(result["data"]) > 0:
                    image_url = result["data"][0].get("url") or result["data"][0].get("b64_json")

                    # 如果指定了保存路径，下载图片
                    if save_path and image_url:
                        self._download_image(image_url, save_path)

                    return GenerationResult(
                        status="success",
                        output_url=image_url,
                        message="图片生成成功"
                    )
                elif "task_id" in result:
                    # 异步模式，返回 task_id
                    return GenerationResult(
                        status="processing",
                        task_id=result["task_id"],
                        message="图片生成中，请使用 task_id 查询结果"
                    )
            else:
                return GenerationResult(
                    status="error",
                    message=f"生成失败: {result.get('error', {}).get('message', 'Unknown error')}"
                )

        except Exception as e:
            return GenerationResult(status="error", message=str(e))

    def generate_video_from_image(
        self,
        image_url: str,
        prompt: str = "",
        model: str = "wan2.6-i2v-flash",
        duration: int = 5,
        save_path: Optional[str] = None
    ) -> GenerationResult:
        """
        图生视频

        Args:
            image_url: 图片 URL 或本地路径
            prompt: 视频描述（可选）
            model: 模型名称
            duration: 视频时长（秒）
            save_path: 保存路径（可选）

        Returns:
            GenerationResult: 生成结果
        """
        url = f"{self.API_BASE}/services/aigc/text2video/world"

        payload = {
            "model": model,
            "input": {
                "prompt": prompt,
                "image_url": image_url if image_url.startswith("http") else None,
            },
            "parameters": {
                "duration": duration,
                "resolution": "720p",
            }
        }

        # 如果是本地图片，需要先上传
        if not image_url.startswith("http"):
            # TODO: 实现本地图片上传
            return GenerationResult(
                status="error",
                message="本地图片暂不支持，请使用网络图片"
            )

        try:
            response = requests.post(url, headers=self.headers, json=payload, timeout=30)
            result = response.json()

            if response.status_code == 200:
                if "data" in result and "video_url" in result["data"]:
                    video_url = result["data"]["video_url"]

                    if save_path:
                        self._download_video(video_url, save_path)

                    return GenerationResult(
                        status="success",
                        output_url=video_url,
                        message="视频生成成功"
                    )
                elif "task_id" in result:
                    return GenerationResult(
                        status="processing",
                        task_id=result["task_id"],
                        message="视频生成中"
                    )

            return GenerationResult(
                status="error",
                message=f"生成失败: {result.get('message', 'Unknown error')}"
            )

        except Exception as e:
            return GenerationResult(status="error", message=str(e))

    def query_task(self, task_id: str) -> GenerationResult:
        """
        查询异步任务结果

        Args:
            task_id: 任务 ID

        Returns:
            GenerationResult: 任务结果
        """
        url = f"{self.API_BASE}/tasks/{task_id}"

        try:
            response = requests.get(url, headers=self.headers, timeout=30)
            result = response.json()

            if result.get("status") == "succeeded":
                output = result.get("output", {})
                return GenerationResult(
                    status="success",
                    output_url=output.get("video_url") or output.get("image_url"),
                    message="任务完成"
                )
            elif result.get("status") == "failed":
                return GenerationResult(
                    status="error",
                    message=f"任务失败: {result.get('message')}"
                )
            else:
                return GenerationResult(
                    status="processing",
                    task_id=task_id,
                    message=f"任务状态: {result.get('status', 'unknown')}"
                )

        except Exception as e:
            return GenerationResult(status="error", message=str(e))

    def _download_image(self, url: str, save_path: str) -> bool:
        """下载图片"""
        try:
            if url.startswith("data:"):
                # base64 图片
                import base64
                data = url.split(",")[1]
                with open(save_path, "wb") as f:
                    f.write(base64.b64decode(data))
            else:
                # URL 图片
                response = requests.get(url, timeout=60)
                with open(save_path, "wb") as f:
                    f.write(response.content)
            return True
        except Exception:
            return False

    def _download_video(self, url: str, save_path: str) -> bool:
        """下载视频"""
        try:
            response = requests.get(url, stream=True, timeout=300)
            with open(save_path, "wb") as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            return True
        except Exception:
            return False


# 单例模式
_generator: Optional[BailianAIGenerator] = None


def get_generator() -> BailianAIGenerator:
    """获取全局生成器实例"""
    global _generator
    if _generator is None:
        api_key = os.getenv("BAILIAN_API_KEY", "")
        if not api_key:
            # 从环境变量或配置读取
            # 这里可以后续从配置文件读取
            pass
        _generator = BailianAIGenerator(api_key)
    return _generator


def set_api_key(api_key: str):
    """设置 API Key"""
    global _generator
    _generator = BailianAIGenerator(api_key)
