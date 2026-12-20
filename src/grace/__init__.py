"""Grace bot entrypoint."""

from .bot import run_bot
from .config import load_settings


def main() -> None:
    settings = load_settings()
    run_bot(settings)


__all__ = ["main"]
