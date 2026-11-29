# 外部仕様書 — `Command` クラス

**完全修飾名**: yklibpy.command.command.Command
**種別**: 通常クラス

本書はクラス別内部仕様を正とし、公開面のみを記述する。yklibpy はライブラリであり、CLI アプリ枠（`Clix` / アプリ調停クラス）には該当しない。

戻り値の `Result` は `yklibpy.command.result.Result`（コマンド実行結果）であり、`yklibpy.common.util.Util.Result`（URL 検証結果）とは別クラスである。

## 1. 概要

外部プロセスの実行を抽象化し、永続化された取得履歴に基づく実行回数制御を提供する。`run_command` は例外を再送出せず `yklibpy.command.result.Result` に種別と出力を格納して返す。

利用者: 外部コマンドを実行する呼び出し側。

責務外: GitHub ユーザー取得（`CommandGhUser`）、取得回数選択（`FetchCount`）。

## 2. フレームワーク上の位置付け

パッケージ層 `command` のプロセス実行基盤。基底クラスはない。依存は `Result`、`AppStore`、`AppConfig`、`Timex`、`Loggerx` である。

## 3. 依存関係

| 依存先 | 関係 | 用途 |
|--------|------|------|
| `subprocess` | 参照 | 外部プロセス実行。 |
| `yklibpy.command.result.Result` | 合成 | 実行結果の保持。 |
| `AppStore` | 参照 | 取得履歴の読み書き。 |
| `AppConfig` | 参照 | DB 種別と取得履歴名。 |
| `Timex` | 参照 | 採番時刻の生成。 |
| `Loggerx` | 参照 | `run_command_simple` 失敗時の記録。 |

## 5. 公開メソッド一覧

| 名前 | 種別 | 概要 |
|------|------|------|
| `__init__` | インスタンス | 互換性のため何も初期化しない。 |
| `run_command` | インスタンス | 外部コマンドを実行し `Result` を返す。例外は再送出しない。 |
| `run_command_simple` | インスタンス | 終了コード 0 を必須とし、成功時は標準出力を返す。 |
| `run_command_simple_with_count` | インスタンス | 履歴を採番し、初回または強制時だけ実行する。 |
| `get_next_count` | インスタンス | 履歴の次連番を求めて DB へ記録する。 |

## 6. 公開メソッド仕様

### 6.1 `__init__`

**シグネチャ**: `__init__() -> None`

処理: 互換性のため何も初期化しない。

### 6.2 `run_command`

**シグネチャ**: `run_command(command: str | list[str], shell: bool = False, encoding: str = "utf-8", timeout: int | None = None) -> Result`

引数: `command` は文字列または引数列、`timeout` は秒数。

戻り値: 実行結果を保持する `yklibpy.command.result.Result`。

処理:

1. 空の `Result` を用意する。
2. 出力を捕捉し、不正バイトを置換する設定で `subprocess.run` を呼ぶ。
3. 正常終了時は `KIND_NORMAL` と stdout / stderr / returncode を格納して返す。
4. `TimeoutExpired` 時は `KIND_TIMEOUT` を格納し、timeout 秒数とともに返す（例外は再送出しない）。
5. その他の `SubprocessError` 時は `KIND_ERROR` を格納して返す。

例外・エラー: `TimeoutExpired` / `SubprocessError` は再送出しない。

### 6.3 `run_command_simple`

**シグネチャ**: `run_command_simple(command: str | list[str], shell: bool = False) -> str`

処理: 終了コード 0 を必須としてコマンドを実行し、UTF-8 標準出力を返す。`CalledProcessError` 時は `Loggerx.exception` を呼んで空文字を返す（例外は再送出しない）。

戻り値: 成功時は標準出力、失敗時は空文字。

### 6.4 `run_command_simple_with_count`

**シグネチャ**: `run_command_simple_with_count(appstore: AppStore, command: str | list[str], shell: bool = False, *, force: bool = False, verbose: bool = False) -> str`

処理:

1. `get_next_count()` で履歴を更新する。
2. 初回または `force` 指定時だけコマンドを実行し、それ以外は空文字とする。実行時の例外は無視して空文字のまま継続する。
3. `verbose` 指定時は取得 DB をログ表示して結果を返す。

副作用: コマンド実行前に履歴を必ず更新する。実行失敗でも採番だけが残り得る。

### 6.5 `get_next_count`

**シグネチャ**: `get_next_count(appstore: AppStore) -> int`

処理: 保存済み履歴の数値キー最大値から次の連番を求め、現在時刻とともに DB へ記録する。数値でないキーは無視する。

戻り値: 次の連番。

## 7. 入出力・永続化

- 外部コマンドを `subprocess` 経由で実行する。
- 取得履歴を `AppStore` 経由で永続化する。
- `run_command_simple` 失敗時はログへ記録する。

## 10. エラー処理・終了コード

| 事象 | 挙動 | 終了コード |
|------|------|------------|
| 公開メソッドの呼び出し | プロセスは異常終了しない。失敗は `yklibpy.command.result.Result`、空文字、または例外で表す | なし |
| `run_command` のタイムアウト / サブプロセスエラー | `Result.kind` に格納して返す。例外は再送出しない | なし |
| `run_command_simple` の非 0 終了 | 空文字を返す。例外は再送出しない | なし |

コマンドの `returncode` は `Result` の属性であり、本ライブラリのプロセス終了コードではない。

## 11. 実装上の対応（参考）

本節は実装を拘束しない。

| 役割 | クラス・モジュール |
|------|-------------------|
| 外部プロセス実行 | `src/yklibpy/command/command.py` |

注意: `Loggerx.exception` は `Loggerx` に定義が無く、`run_command_simple` の失敗経路で `AttributeError` になり得る。タイムアウト時の `TimeoutExpired` 再送出はコメントとして残っており実行されない。
