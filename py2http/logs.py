"""Debug logging for py2http, as a separate concern controlled from outside the code (#1).

Everything py2http says about what it is doing goes through the ``py2http`` logger namespace
(``py2http.service``, ...), never ``print``. Python's own defaults make it silent: nothing below
``WARNING`` is emitted unless the application configures logging, and warnings and errors surface on
stderr as for any library. Two ways to turn the rest on, with no edit to py2http or the served app:

- from code: ``py2http.logs.enable_debug()`` (undo with :func:`disable_debug`), or the application's own
  ``logging.getLogger("py2http").setLevel(...)`` and handlers;
- from the environment: ``PY2HTTP_DEBUG=1`` (or a level name such as ``INFO``), read when py2http is
  imported.

>>> import logging
>>> enable_debug(handler=logging.NullHandler())
>>> logging.getLogger("py2http").level == logging.DEBUG
True
>>> disable_debug()
>>> logging.getLogger("py2http").level == logging.NOTSET
True
>>> _level_from_env("1"), _level_from_env("info"), _level_from_env("nonsense"), _level_from_env("")
(10, 20, None, None)
"""

from __future__ import annotations

import logging
import os

__all__ = [
    "DEBUG_ENV",
    "LOGGER_NAME",
    "disable_debug",
    "enable_debug",
    "enable_debug_from_env",
    "get_logger",
]

LOGGER_NAME = "py2http"
#: Environment variable that switches debug logging on at import: ``1``/``true``/``yes`` or a level name.
DEBUG_ENV = "PY2HTTP_DEBUG"
_TRUTHY = {"1", "true", "yes", "on"}

_installed: dict[str, object] = {}


def get_logger(suffix: str | None = None) -> logging.Logger:
    """The ``py2http`` logger, or its child ``py2http.<suffix>``."""
    return logging.getLogger(f"{LOGGER_NAME}.{suffix}" if suffix else LOGGER_NAME)


def enable_debug(
    level: int = logging.DEBUG, *, handler: logging.Handler | None = None
) -> None:
    """Turn py2http's logging on at ``level``, writing to ``handler`` (default: a stderr stream handler).

    Idempotent: calling it again replaces the handler it installed before.
    """
    disable_debug()
    logger = get_logger()
    handler = handler or logging.StreamHandler()
    if handler.formatter is None:
        handler.setFormatter(
            logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s")
        )
    logger.addHandler(handler)
    logger.setLevel(level)
    _installed["handler"] = handler


def disable_debug() -> None:
    """Undo :func:`enable_debug`: remove its handler and put the logger's level back to inherited."""
    logger = get_logger()
    handler = _installed.pop("handler", None)
    if handler is not None:
        logger.removeHandler(handler)  # type: ignore[arg-type]
        logger.setLevel(logging.NOTSET)


def _level_from_env(value: str | None) -> int | None:
    value = (value or "").strip()
    if not value:
        return None
    if value.lower() in _TRUTHY:
        return logging.DEBUG
    level = logging.getLevelName(value.upper())
    return level if isinstance(level, int) else None


def enable_debug_from_env(environ=os.environ) -> bool:
    """Switch debug logging on when ``PY2HTTP_DEBUG`` asks for it; whether it did."""
    level = _level_from_env(environ.get(DEBUG_ENV))
    if level is None:
        return False
    enable_debug(level)
    return True
