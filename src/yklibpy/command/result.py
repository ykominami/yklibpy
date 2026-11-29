from typing import Any, Optional


class Result:
    """コマンド実行結果を管理する。"""

    KIND_NORMAL = "normal"
    KIND_TIMEOUT = "timeout"
    KIND_ERROR = "error"
    KIND_UNKNOWN = "unknown"
    AUTH_NG = "auth_ng"
    AUTH_OK = "auth_ok"

    def __init__(self) -> None:
        self.kind: str | None = None
        self.command: str | list[str] | None = None
        self.stdout: str = ""
        self.stderr: str = ""
        self.returncode: int | None = 0
        self.result: Any = None
        self.shell: bool = False
        self.encoding: str = "utf-8"
        self.timeout: Optional[float] = None
        self.auth: str | None = None

    def get_auth(self) -> str | None:
        return self.auth

    def set_auth(self, auth: str | None) -> None:
        self.auth = auth

    def get_auth_ok(self) -> bool:
        return self.auth == self.AUTH_OK

    def get_auth_ng(self) -> bool:
        return self.auth == self.AUTH_NG

    def get_stdout(self) -> str:
        return self.stdout

    def get_stderr(self) -> str:
        return self.stderr

    def get_returncode(self) -> int | None:
        return self.returncode

    def get_result(self) -> Any:
        return self.result

    def get_shell(self) -> bool:
        return self.shell

    def get_encoding(self) -> str:
        return self.encoding

    def get_timeout(self) -> Optional[float]:
        return self.timeout

    def get_kind(self) -> str | None:
        return self.kind

    def get_command(self) -> str | list[str] | None:
        return self.command
