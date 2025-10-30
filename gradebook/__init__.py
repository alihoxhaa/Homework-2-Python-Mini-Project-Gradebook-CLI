"""gradebook package initialization.

Configure a simple file logger for the package so modules can call
`logging.getLogger(__name__)` and their messages will be written to
logs/app.log. This keeps logging setup in one place and is easy to
understand for an intern.
"""
from __future__ import annotations

import logging
from pathlib import Path

# Ensure logs directory exists at project root (one level above the package)
_logs_dir = Path(__file__).parent.parent / "logs"
_logs_dir.mkdir(parents=True, exist_ok=True)
_log_file = _logs_dir / "app.log"

# Configure a package logger named 'gradebook'. Child modules (e.g.,
# 'gradebook.storage') will inherit handlers via propagation.
_pkg_logger = logging.getLogger("gradebook")
_pkg_logger.setLevel(logging.INFO)

# Add a file handler if one isn't already configured for this file path.
if not any(getattr(h, "baseFilename", None) == str(_log_file) for h in _pkg_logger.handlers):
	fh = logging.FileHandler(str(_log_file), encoding="utf-8")
	fh.setLevel(logging.INFO)
	fmt = logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s")
	fh.setFormatter(fmt)
	_pkg_logger.addHandler(fh)

	# Also add a console handler for ERROR level so CLI users see critical issues.
	ch = logging.StreamHandler()
	ch.setLevel(logging.ERROR)
	ch.setFormatter(fmt)
	_pkg_logger.addHandler(ch)

__all__ = []
