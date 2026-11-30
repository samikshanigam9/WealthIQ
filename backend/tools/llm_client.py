from backend.services.live_guard import authorize_operation

import json
import time

from openai import OpenAI

from backend.config import settings


class LLMClient:

    def __init__(self):

        if not settings.LLM_API_KEY:
            raise RuntimeError("LLM API key is not configured")

        if not settings.LLM_MODEL:
            raise RuntimeError("LLM model is not configured")

        options = {
            "api_key": settings.LLM_API_KEY,
            "timeout": settings.REQUEST_TIMEOUT_SECONDS,
            "max_retries": 0
        }

        if settings.LLM_BASE_URL:
            options["base_url"] = settings.LLM_BASE_URL

        self.client = OpenAI(**options)
        self.model = settings.LLM_MODEL

    def generate_json(
        self,
        system_prompt: str,
        user_prompt: str,
        max_tokens: int = 2000
    ) -> dict:

        start_time = time.perf_counter()

        authorize_operation("llm")

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ],
            response_format={"type": "json_object"},
            max_tokens=max_tokens
        )

        raw_content = response.choices[0].message.content

        usage = response.usage

        metadata = {
            "model": self.model,
            "input_tokens": (
                usage.prompt_tokens if usage else None
            ),
            "output_tokens": (
                usage.completion_tokens if usage else None
            ),
            "runtime_seconds": round(
                time.perf_counter() - start_time, 3
            )
        }

        try:
            parsed = json.loads(raw_content or "")

            if not isinstance(parsed, dict):
                raise ValueError("Expected JSON object")

            return {
                "data": parsed,
                "usage": metadata,
                "error": None
            }

        except (ValueError, TypeError):

            return {
                "data": None,
                "usage": metadata,
                "error": "Invalid structured model response"
            }
