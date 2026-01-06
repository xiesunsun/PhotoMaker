import aiohttp
from typing import List, Optional, Dict, Any
from ..config import config

class NanobananaService:
    def __init__(self):
        self.api_key = config.NANOBANANA_API_KEY
        self.base_url = config.NANOBANANA_BASE_URL
        self.headers = {"Authorization": f"Bearer {self.api_key}"}

    async def generate_image(
        self,
        prompt: str,
        negative_prompt: str = "",
        steps: int = 28,
        cfg_scale: float = 7.5,
        width: int = 768,
        height: int = 1024,
        reference_images: Optional[List[str]] = None,
        thinking_mode: bool = True
    ) -> Dict[str, Any]:
        
        payload = {
            "prompt": prompt,
            "negative_prompt": negative_prompt,
            "steps": steps,
            "cfg_scale": cfg_scale,
            "width": width,
            "height": height,
            "thinking_mode": thinking_mode
        }

        if reference_images:
            payload["reference_images"] = reference_images[:16]

        async with aiohttp.ClientSession() as session:
            async with session.post(
                f"{self.base_url}/generate",
                json=payload,
                headers=self.headers
            ) as response:
                if response.status != 200:
                    text = await response.text()
                    raise Exception(f"API Error: {response.status} - {text}")
                return await response.json()

nanobanana_service = NanobananaService()
