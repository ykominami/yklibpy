import logging
from pathlib import Path

import pytest

from yklibpy.common.loggerx import Loggerx


@pytest.fixture(autouse=True)
def reset_loggerx() -> None:
    saved_kind = Loggerx._logger_kind
    saved_level = Loggerx._log_level
    saved_file = Loggerx._log_file
    saved_encoding = Loggerx._file_encoding
    saved_loggers = dict(Loggerx._loggers)
    Loggerx._loggers.clear()
    Loggerx._logger_kind = Loggerx.STREAM_HANDLER
    Loggerx._log_level = logging.INFO
    Loggerx._log_file = None
    Loggerx._file_encoding = "utf-8"
    yield
    for logger in list(Loggerx._loggers.values()):
        for handler in list(logger.handlers):
            handler.close()
            logger.removeHandler(handler)
    Loggerx._loggers.clear()
    Loggerx._logger_kind = saved_kind
    Loggerx._log_level = saved_level
    Loggerx._log_file = saved_file
    Loggerx._file_encoding = saved_encoding
    Loggerx._loggers.update(saved_loggers)


def test_init_loggerx_rejects_kind_zero() -> None:
    with pytest.raises(ValueError, match="invalid logger_kind"):
        Loggerx.init_loggerx(0, logging.INFO)


def test_init_loggerx_rejects_combined_kind() -> None:
    with pytest.raises(ValueError, match="invalid logger_kind"):
        Loggerx.init_loggerx(
            Loggerx.FILE_HANDLER | Loggerx.ROTATING_FILE_HANDLER, logging.INFO
        )


def test_init_loggerx_rejects_invalid_log_level() -> None:
    with pytest.raises(ValueError, match="invalid log_level"):
        Loggerx.init_loggerx(Loggerx.STREAM_HANDLER, logging.NOTSET)


def test_init_loggerx_requires_log_file_for_file_handler() -> None:
    with pytest.raises(ValueError, match="log_file is required"):
        Loggerx.init_loggerx(Loggerx.FILE_HANDLER, logging.INFO)


def test_init_loggerx_stores_relative_log_file_against_cwd(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    Loggerx.init_loggerx(Loggerx.FILE_HANDLER, logging.DEBUG, "app.log")
    assert Loggerx._log_file == tmp_path / "app.log"
    assert Loggerx._log_level == logging.DEBUG
    assert Loggerx._file_encoding == "utf-8"


def test_init_loggerx_keeps_absolute_log_file(tmp_path: Path) -> None:
    log_path = tmp_path / "abs.log"
    Loggerx.init_loggerx(
        Loggerx.FILE_HANDLER, logging.WARNING, str(log_path), encoding="cp932"
    )
    assert Loggerx._log_file == log_path
    assert Loggerx._file_encoding == "cp932"


def test_get_or_create_reuses_cached_logger() -> None:
    Loggerx.init_loggerx(Loggerx.STREAM_HANDLER, logging.INFO)
    first = Loggerx._get_or_create("yklibpy.test.cache")
    second = Loggerx._get_or_create("yklibpy.test.cache")
    assert first is second
    assert isinstance(first.handlers[0], logging.StreamHandler)


def test_get_or_create_file_handler_writes_log(tmp_path: Path) -> None:
    log_path = tmp_path / "out.log"
    Loggerx.init_loggerx(Loggerx.FILE_HANDLER, logging.INFO, str(log_path))
    logger = Loggerx._get_or_create("yklibpy.test.file")
    logger.info("hello")
    for handler in logger.handlers:
        handler.flush()
    assert isinstance(logger.handlers[0], logging.FileHandler)
    assert "hello" in log_path.read_text(encoding="utf-8")
