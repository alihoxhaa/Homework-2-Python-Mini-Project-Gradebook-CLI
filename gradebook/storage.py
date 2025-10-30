"""JSON persistence for the gradebook."""
from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Optional, Union

logger = logging.getLogger(__name__)


def _default_path() -> Path:
    """Get the default storage file path."""
    return Path(__file__).parent.parent / "data" / "gradebook.json"


def load_data(path: Optional[Union[str, Path]] = None) -> dict:
    """Load JSON data from `path` or the default storage file.

    - If the file doesn't exist, return an empty dict.
    - If the file exists but contains invalid JSON, raise ValueError with a
      helpful message describing the problem and how to recover.
    """
    target = Path(path) if path is not None else _default_path()

    try:
        with target.open("r", encoding="utf-8") as fh:
            data = json.load(fh)
            if not isinstance(data, dict):
                logger.warning("Expected top-level object in %s; found %s", target, type(data).__name__)
            return data
    except FileNotFoundError:
        # No file yet — start with an empty gradebook.
        logger.info("No storage file at %s — starting empty.", target)
        return {}
    except json.JSONDecodeError as e:
        # Provide a clear, user-friendly error explaining how to recover.
        msg = (
            f"Could not read JSON from '{target}': {e.msg} (line {e.lineno} column {e.colno}).\n"
            "The file is not valid JSON. You can fix the file's JSON or delete it to start with an empty gradebook."
        )
        logger.error(msg)
        raise ValueError(msg) from e


def save_data(data: dict, path: Optional[Union[str, Path]] = None) -> Path:
    """Save `data` as JSON to `path` or the default file.

    This is a straightforward write: it creates parent directories if needed
    and overwrites the file. It raises OSError for I/O problems so callers
    can handle them.
    """
    if not isinstance(data, dict):
        raise TypeError("save_data expects a dict as the top-level data structure")

    target = Path(path) if path is not None else _default_path()
    target.parent.mkdir(parents=True, exist_ok=True)

    try:
        # Simple write: dump to the file directly in UTF-8.
        with target.open("w", encoding="utf-8") as fh:
            json.dump(data, fh, indent=2, ensure_ascii=False)
            fh.write("\n")
        logger.info("Saved gradebook data to %s", target)
        return target
    except OSError:
        logger.exception("Failed to write gradebook data to %s", target)
        raise
