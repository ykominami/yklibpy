import logging
from logging.handlers import RotatingFileHandler, TimedRotatingFileHandler
from pathlib import Path
from typing import ClassVar


class Loggerx:
    """ロガー生成とログレベル管理を集約する。"""

    STREAM_HANDLER = 1
    FILE_HANDLER = 2
    ROTATING_FILE_HANDLER = 4
    TIMED_ROTATING_FILE_HANDLER = 8
    STREAM_HANDLER_AND_FILE_HANDLER = STREAM_HANDLER | FILE_HANDLER
    STREAM_HANDLER_AND_ROTATING_FILE_HANDLER = STREAM_HANDLER | ROTATING_FILE_HANDLER
    STREAM_HANDLER_AND_TIMED_ROTATING_FILE_HANDLER = (
        STREAM_HANDLER | TIMED_ROTATING_FILE_HANDLER
    )

    _VALID_LOGGER_KINDS: ClassVar[frozenset[int]] = frozenset(
        {
            STREAM_HANDLER,
            FILE_HANDLER,
            ROTATING_FILE_HANDLER,
            TIMED_ROTATING_FILE_HANDLER,
            STREAM_HANDLER_AND_FILE_HANDLER,
            STREAM_HANDLER_AND_ROTATING_FILE_HANDLER,
            STREAM_HANDLER_AND_TIMED_ROTATING_FILE_HANDLER,
        }
    )
    _FILE_LOGGER_KINDS: ClassVar[frozenset[int]] = frozenset(
        {
            FILE_HANDLER,
            ROTATING_FILE_HANDLER,
            TIMED_ROTATING_FILE_HANDLER,
            STREAM_HANDLER_AND_FILE_HANDLER,
            STREAM_HANDLER_AND_ROTATING_FILE_HANDLER,
            STREAM_HANDLER_AND_TIMED_ROTATING_FILE_HANDLER,
        }
    )

    DEBUG = logging.DEBUG
    INFO = logging.INFO
    WARNING = logging.WARNING
    ERROR = logging.ERROR
    CRITICAL = logging.CRITICAL

    _VALID_LOG_LEVELS: ClassVar[frozenset[int]] = frozenset(
        {
            logging.DEBUG,
            logging.INFO,
            logging.WARNING,
            logging.ERROR,
            logging.CRITICAL,
        }
    )

    _loggers: ClassVar[dict[str, logging.Logger]] = {}
    _logger_kind: ClassVar[int] = STREAM_HANDLER
    _log_level: ClassVar[int] = logging.INFO
    _log_file: ClassVar[Path | None] = None
    _file_encoding: ClassVar[str] = "utf-8"

    @classmethod
    def init_loggerx(
        cls,
        logger_kind: int,
        log_level: int,
        log_file: str | None = None,
        encoding: str = "utf-8",
    ) -> None:
        """ハンドラ種別・ログレベル・出力先を検証し、クラス変数へ記憶する。"""
        if logger_kind not in cls._VALID_LOGGER_KINDS:
            raise ValueError(f"invalid logger_kind: {logger_kind}")
        if log_level not in cls._VALID_LOG_LEVELS:
            raise ValueError(f"invalid log_level: {log_level}")
        if encoding.strip() == "":
            raise ValueError("encoding must not be empty")
        if logger_kind in cls._FILE_LOGGER_KINDS:
            if log_file is None or log_file.strip() == "":
                raise ValueError("log_file is required for file handlers")

        resolved_log_file: Path | None = None
        if log_file is not None and log_file.strip() != "":
            path = Path(log_file)
            if not path.is_absolute():
                path = Path.cwd() / path
            resolved_log_file = path

        cls._logger_kind = logger_kind
        cls._log_level = log_level
        cls._log_file = resolved_log_file
        cls._file_encoding = encoding

    @classmethod
    def set_log_level(cls, log_level: int = logging.INFO) -> None:
        """既定のログレベルを更新し、標準設定へ反映する。"""
        cls._log_level = log_level
        logging.basicConfig(level=cls._log_level)

    @classmethod
    def _create_handler(cls) -> logging.Handler:
        """init_loggerx で記憶した設定に従うハンドラを生成する。"""
        if cls._logger_kind == cls.STREAM_HANDLER:
            return logging.StreamHandler()
        if cls._log_file is None:
            raise ValueError("log_file is not set")
        filename = str(cls._log_file)
        encoding = cls._file_encoding
        if (
            cls._logger_kind == cls.FILE_HANDLER
            or cls._logger_kind == cls.STREAM_HANDLER_AND_FILE_HANDLER
        ):
            return logging.FileHandler(filename, encoding=encoding)
        if (
            cls._logger_kind == cls.ROTATING_FILE_HANDLER
            or cls._logger_kind == cls.STREAM_HANDLER_AND_ROTATING_FILE_HANDLER
        ):
            return RotatingFileHandler(filename, encoding=encoding)
        if (
            cls._logger_kind == cls.TIMED_ROTATING_FILE_HANDLER
            or cls._logger_kind == cls.STREAM_HANDLER_AND_TIMED_ROTATING_FILE_HANDLER
        ):
            return TimedRotatingFileHandler(filename, encoding=encoding)
        raise ValueError(f"invalid logger_kind: {cls._logger_kind}")

    @classmethod
    def _get_or_create(cls, name: str) -> logging.Logger:
        """名前に対応するロガーを取得し、未生成なら作成する。"""
        logger = cls._loggers.get(name, None)
        if logger is None:
            logger = logging.getLogger(name)
            handler = cls._create_handler()
            handler.setLevel(cls._log_level)
            logger.addHandler(handler)
            logger.propagate = False
            cls._loggers[name] = logger

        logger.setLevel(cls._log_level)
        return logger

    @classmethod
    def debug(cls, message: str, name: str | None = None) -> None:
        """デバッグレベルでメッセージを記録する。"""
        cls._get_or_create(name or "yklibpy").debug(message)

    @classmethod
    def info(cls, message: str, name: str | None = None) -> None:
        """情報レベルでメッセージを記録する。"""
        cls._get_or_create(name or "yklibpy").info(message)

    @classmethod
    def warning(cls, message: str, name: str | None = None) -> None:
        """警告レベルでメッセージを記録する。"""
        cls._get_or_create(name or "yklibpy").warning(message)

    @classmethod
    def error(cls, message: str, name: str | None = None) -> None:
        """エラーレベルでメッセージを記録する。"""
        # if cls._verbose:
        cls._get_or_create(name or "yklibpy").error(message)

    @classmethod
    def critical(cls, message: str, name: str | None = None) -> None:
        """致命的エラーとしてメッセージを記録する。"""
        # if cls._verbose:
        cls._get_or_create(name or "yklibpy").critical(message)

    @classmethod
    def exception(cls, message: str, name: str | None = None) -> None:
        """例外情報付きでエラーメッセージを記録する。"""
        cls._get_or_create(name or "yklibpy").exception(message)
