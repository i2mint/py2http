"""Debug logging is its own concern: silent by default, switched on from outside the code (#1)."""

import logging

import pytest
from i2.errors import InputError

from py2http import logs, mk_app
from py2http.tests.utils_for_testing import call_wsgi


def _app(func):
    return mk_app([func])


def ok(x: int = 1):
    return x


def bad():
    raise InputError("nope")


def boom():
    raise KeyError("internal detail")


@pytest.fixture(autouse=True)
def _clean_logger():
    logs.disable_debug()
    logging.getLogger("py2http").setLevel(logging.NOTSET)
    yield
    logs.disable_debug()


def test_default_emits_nothing_below_warning_and_prints_nothing(caplog, capsys):
    call_wsgi(_app(ok), "/ok", {"x": 2})
    call_wsgi(_app(bad), "/bad", {})
    assert [r for r in caplog.records if r.levelno < logging.WARNING] == []
    assert capsys.readouterr().out == ""


def test_capturing_at_debug_shows_the_dispatch_lines(caplog):
    with caplog.at_level(logging.DEBUG, logger="py2http"):
        call_wsgi(_app(ok), "/ok", {"x": 2})
    messages = [r.getMessage() for r in caplog.records if r.name.startswith("py2http")]
    assert any(m.startswith("Handling POST /ok") for m in messages)


def test_a_client_error_is_info_and_gets_its_traceback_only_at_debug(caplog):
    with caplog.at_level(logging.INFO, logger="py2http"):
        call_wsgi(_app(bad), "/bad", {})
    [record] = [
        r
        for r in caplog.records
        if r.name == "py2http.service" and r.levelno == logging.INFO
    ]
    assert "InputError: nope" in record.getMessage() and not record.exc_info
    caplog.clear()
    with caplog.at_level(logging.DEBUG, logger="py2http"):
        call_wsgi(_app(bad), "/bad", {})
    assert any(r.levelno == logging.INFO and r.exc_info for r in caplog.records)


def test_a_server_error_is_logged_with_its_traceback_at_error_level_and_never_printed(
    caplog, capsys
):
    call_wsgi(_app(boom), "/boom", {})
    errors = [r for r in caplog.records if r.levelno == logging.ERROR]
    assert errors and errors[0].exc_info
    assert "Traceback" not in capsys.readouterr().out


def test_enable_debug_installs_one_handler_and_disable_removes_it():
    handler = logging.NullHandler()
    logger = logging.getLogger("py2http")
    before = list(logger.handlers)
    logs.enable_debug(handler=handler)
    logs.enable_debug(handler=handler)  # idempotent
    assert logger.handlers.count(handler) == 1 and logger.level == logging.DEBUG
    logs.disable_debug()
    assert logger.handlers == before and logger.level == logging.NOTSET


def test_enable_debug_writes_the_dispatch_lines_to_its_handler():
    records = []

    class Collect(logging.Handler):
        def emit(self, record):
            records.append(record.getMessage())

    logs.enable_debug(handler=Collect())
    call_wsgi(_app(ok), "/ok", {"x": 2})
    assert any(m.startswith("Handling POST /ok") for m in records)


@pytest.mark.parametrize(
    "value,level",
    [
        ("1", logging.DEBUG),
        ("true", logging.DEBUG),
        ("INFO", logging.INFO),
        ("warning", logging.WARNING),
        ("", None),
        ("nonsense", None),
        (None, None),
    ],
)
def test_the_environment_switch_reads_a_flag_or_a_level_name(value, level):
    env = {} if value is None else {logs.DEBUG_ENV: value}
    assert logs._level_from_env(env.get(logs.DEBUG_ENV)) == level
    assert logs.enable_debug_from_env(env) is (level is not None)
    logs.disable_debug()
