# Command — 内部仕様書

**ファイル**: `src/yklibpy/command/command.py`
**継承**: なし

## 概要

外部プロセスの実行を抽象化し、永続化された取得履歴に基づく実行回数制御を提供する。`run_command` は例外を再送出せず `Result` に種別と出力を格納して返す。

---

## メソッド

### `__init__() -> None`

互換性のため何も初期化しない。

### `run_command(command: str | list[str], shell: bool = False, encoding: str = "utf-8", timeout: int | None = None) -> Result`

外部コマンドを実行し、標準出力・標準エラー・終了コードを `Result` として返す。

処理フロー:

1. 空の `Result` を用意する。
2. 出力を捕捉し、不正バイトを置換する設定で `subprocess.run` を呼ぶ。
3. 正常終了時は `KIND_NORMAL` と stdout / stderr / returncode を格納して返す。
4. `TimeoutExpired` 時は `KIND_TIMEOUT` を格納し、timeout 秒数とともに返す（例外は再送出しない）。
5. その他の `SubprocessError` 時は `KIND_ERROR` を格納して返す。

**Args**: `command` は文字列または引数列、`timeout` は秒数。
**Returns**: 実行結果を保持する `Result`。

### `run_command_simple(command: str | list[str], shell: bool = False) -> str`

終了コード 0 を必須としてコマンドを実行し、UTF-8 標準出力を返す。`CalledProcessError` 時は `Loggerx.exception` を呼んで空文字を返す（例外は再送出しない）。

### `run_command_simple_with_count(appstore: AppStore, command: str | list[str], shell: bool = False, *, force: bool = False, verbose: bool = False) -> str`

履歴を採番し、初回または強制指定時だけコマンドを実行する。

処理フロー:

1. `get_next_count()` で履歴を更新する。
2. 初回または `force` 指定時だけコマンドを実行し、それ以外は空文字とする。実行時の例外は無視して空文字のまま継続する。
3. `verbose` 指定時は取得 DB をログ表示して結果を返す。

### `get_next_count(appstore: AppStore) -> int`

保存済み履歴の数値キー最大値から次の連番を求め、現在時刻とともに DB へ記録する。数値でないキーは無視する。

---

## 依存

| クラス/変数 | 用途 |
|-------------|------|
| `subprocess` | 外部プロセス実行。 |
| `Result` | 実行結果の保持。 |
| `AppStore` | 取得履歴の読み書き。 |
| `AppConfig` | DB 種別と取得履歴名。 |
| `Timex` | 採番時刻の生成。 |
| `Loggerx` | `run_command_simple` 失敗時の記録。 |

## 設計上の注意

`run_command_simple` は終了コードを検査するが例外を握りつぶして空文字にする一方、`run_command` は例外を `Result.kind` へ落として返す。タイムアウト時の `TimeoutExpired` 再送出はコメントとして残っており実行されない。履歴はコマンド実行前に必ず更新されるため、実行失敗でも採番だけが残り得る。`Loggerx.exception` は `Loggerx` に定義が無く、失敗経路で `AttributeError` になり得る。
