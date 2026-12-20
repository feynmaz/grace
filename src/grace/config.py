"""Configuration loaded from the .env file."""

from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    token: str
    channel_id: int


def load_settings() -> Settings:
    load_dotenv()

    token = os.getenv("DISCORD_TOKEN", "").strip()
    channel_raw = os.getenv("CHANNEL_ID", "").strip()

    if not token:
        raise RuntimeError("DISCORD_TOKEN is missing — set it in the .env file")
    if not channel_raw:
        raise RuntimeError("CHANNEL_ID is missing — set it in the .env file")

    try:
        channel_id = int(channel_raw)
    except ValueError as exc:
        raise RuntimeError(f"CHANNEL_ID must be an integer, got {channel_raw!r}") from exc

    return Settings(token=token, channel_id=channel_id)
