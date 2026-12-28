"""Secure, provider-flexible AI client for AI Content Assistant.

The app talks to any OpenAI-compatible chat-completions API. Credentials are
read from environment variables or Streamlit secrets -- never hardcode an API
key in this file or anywhere else in the repository.

Configuration (environment variables or .streamlit/secrets.toml):
    AI_API_KEY       Required to enable AI generation.
    AI_API_BASE_URL  Optional. Defaults to https://api.openai.com/v1
    AI_MODEL         Optional. Defaults to gpt-4o-mini
"""

from __future__ import annotations

import os
from dataclasses import dataclass

import requests

DEFAULT_BASE_URL = "https://api.openai.com/v1"
DEFAULT_MODEL = "gpt-4o-mini"


class AIClientError(RuntimeError):
    """Raised when the AI provider cannot return a usable response."""


@dataclass(frozen=True)
class AIConfig:
    api_key: str | None
    base_url: str = DEFAULT_BASE_URL
    model: str = DEFAULT_MODEL

    @property
    def is_configured(self) -> bool:
        return bool(self.api_key and self.api_key.strip())


def _secret(name: str) -> str | None:
    """Read a value from Streamlit secrets when Streamlit is available."""
    try:
        import streamlit as st

        value = st.secrets.get(name)  # type: ignore[attr-defined]
        return str(value) if value else None
    except Exception:
        # No secrets file, or Streamlit is not running (e.g. in tests).
        return None


def load_config() -> AIConfig:
    """Load configuration from the environment first, then Streamlit secrets."""
    try:
        from dotenv import load_dotenv

        load_dotenv()
    except Exception:
        pass

    api_key = os.getenv("AI_API_KEY") or _secret("AI_API_KEY")
    base_url = (
        os.getenv("AI_API_BASE_URL") or _secret("AI_API_BASE_URL") or DEFAULT_BASE_URL
    ).rstrip("/")
    model = os.getenv("AI_MODEL") or _secret("AI_MODEL") or DEFAULT_MODEL
    return AIConfig(api_key=api_key, base_url=base_url, model=model)


def generate_text(config: AIConfig, system_prompt: str, user_prompt: str) -> str:
    """Send one chat-completion request and return the generated text.

    Raises AIClientError with a beginner-friendly message on any failure.
    """
    if not config.is_configured:
        raise AIClientError(
            "No AI API key is configured yet. Add AI_API_KEY to your "
            "environment or .streamlit/secrets.toml (see the README)."
        )

    url = f"{config.base_url}/chat/completions"
    headers = {
        "Authorization": f"Bearer {config.api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": config.model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": 0.8,
    }

    try:
        response = requests.post(url, headers=headers, json=payload, timeout=60)
    except requests.Timeout as exc:
        raise AIClientError(
            "The AI provider took too long to respond. Please try again."
        ) from exc
    except requests.RequestException as exc:
        raise AIClientError(
            "Could not reach the AI provider. Check your internet connection "
            "and AI_API_BASE_URL, then try again."
        ) from exc

    if response.status_code == 401:
        raise AIClientError(
            "The AI provider rejected the API key (401). Check AI_API_KEY."
        )
    if response.status_code == 429:
        raise AIClientError(
            "The AI provider rate limit was reached (429). Wait a moment, "
            "check your provider quota, then try again."
        )
    if not response.ok:
        raise AIClientError(
            f"The AI provider returned an error ({response.status_code}). "
            "Check AI_MODEL and AI_API_BASE_URL, then try again."
        )

    try:
        data = response.json()
        text = data["choices"][0]["message"]["content"].strip()
    except (ValueError, KeyError, IndexError, TypeError, AttributeError) as exc:
        raise AIClientError(
            "The AI provider returned an unexpected response format."
        ) from exc

    if not text:
        raise AIClientError("The AI provider returned an empty response.")
    return text
