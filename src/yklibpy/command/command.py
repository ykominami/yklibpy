import subprocess
from typing import Any, Optional, cast

from yklibpy.command.result import Result
from yklibpy.common.loggerx import Loggerx
from yklibpy.common.timex import Timex
from yklibpy.config.appconfig import AppConfig
from yklibpy.db.appstore import AppStore


def _decode_output(output: str | bytes | None, encoding: str) -> str:
    if output is None:
        return ""
    if isinstance(output, bytes):
        return output.decode(encoding, errors="replace")
    return output


class Command:
    """外部コマンド実行と実行回数管理を提供する。"""

    def __init__(self) -> None:
        """互換性維持のための空初期化を行う。"""
        pass

    def run_command(
        self,
        command: str | list[str],
        shell: bool = False,
        encoding: str = "utf-8",
        timeout: Optional[int] = None,
    ) -> Result:
        """コマンドを実行し、標準出力と終了コードを返す。

        呼び出し先コマンドの標準出力に指定エンコーディングで不正なバイト列が
        含まれていても例外にせず、置換文字（U+FFFD）に置き換えて継続する。
        """
        resultx = Result()
        try:
            result = subprocess.run(
                command,
                shell=shell,
                capture_output=True,
                text=True,
                encoding=encoding,
                errors="replace",
                timeout=timeout,
            )
            resultx.kind = Result.KIND_NORMAL
            resultx.stdout = result.stdout
            resultx.stderr = result.stderr
            resultx.returncode = result.returncode
            return resultx
        except subprocess.TimeoutExpired as e:
            timeout_float = float(timeout) if timeout is not None else float(0)
            resultx.kind = Result.KIND_TIMEOUT
            resultx.stdout = _decode_output(e.stdout, encoding)
            resultx.stderr = _decode_output(e.stderr, encoding)
            resultx.returncode = None
            resultx.timeout = timeout_float
            return resultx
        except subprocess.SubprocessError as e:
            resultx.kind = Result.KIND_ERROR
            resultx.stdout = _decode_output(getattr(e, "stdout", None), encoding)
            resultx.stderr = _decode_output(getattr(e, "stderr", None), encoding)
            resultx.returncode = None
            return resultx

    def run_command_simple(self, command: str | list[str], shell: bool = False) -> str:
        """終了コードを検査しながらコマンドを実行し、標準出力を返す。

        標準出力に UTF-8 として不正なバイト列が含まれていても例外にせず、
        置換文字（U+FFFD）に置き換えて継続する。
        """
        try:
            result = subprocess.run(
                command,
                shell=shell,
                capture_output=True,
                text=True,
                check=True,
                encoding="utf-8",
                errors="replace",
            )
            return result.stdout
        except subprocess.CalledProcessError:
            Loggerx.exception(f"command failed: {command}")
            return ""

    def run_command_simple_with_count(
        self,
        appstore: AppStore,
        command: str | list[str],
        shell: bool = False,
        *,
        force: bool = False,
        verbose: bool = False,
    ) -> str:
        """取得回数に応じてコマンド実行を制御し、必要時のみ出力を返す。"""
        count = self.get_next_count(appstore)
        message = ""
        if count == 1 or force:
            try:
                message = self.run_command_simple(command, shell=shell)
            except Exception:
                pass

        if verbose:
            appstore.show(AppConfig.KIND_DB, AppConfig.BASE_NAME_FETCH)

        return message

    def get_next_count(self, appstore: AppStore) -> int:
        """保存済みの実行履歴から次の連番を採番して記録する。"""
        fetch_result = appstore.get_file_assoc_from_db(AppConfig.BASE_NAME_FETCH)
        fetch_assoc = (
            cast(dict[str, str] | None, fetch_result.value) if fetch_result.ok else None
        )

        if not fetch_assoc:
            next_count = 1
            fetch_assoc = {"1": Timex.get_now()}
        else:
            max_key = 0
            for key in fetch_assoc:
                try:
                    max_key = max(max_key, int(key))
                except ValueError:
                    continue
            next_count = max_key + 1
            fetch_assoc[str(next_count)] = Timex.get_now()

        appstore.output_db(AppConfig.BASE_NAME_FETCH, cast(dict[str, Any], fetch_assoc))
        return next_count
