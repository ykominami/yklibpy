# Result — 内部仕様書

**ファイル**: `src/yklibpy/command/result.py`
**継承**: なし

## 概要

外部コマンド実行の成否種別、標準出力・標準エラー、終了コード、認証状態を保持する可変データコンテナです。`yklibpy.common.util.Util.Result`（URL 検証結果）とは別クラスです。

---

## クラス定数

| 定数名 | 値 | 説明 |
|--------|----|------|
| `KIND_NORMAL` | `"normal"` | 正常終了です。 |
| `KIND_TIMEOUT` | `"timeout"` | タイムアウトです。 |
| `KIND_ERROR` | `"error"` | サブプロセスエラーです。 |
| `KIND_UNKNOWN` | `"unknown"` | 未分類です。 |
| `AUTH_NG` | `"auth_ng"` | 認証失敗です。 |
| `AUTH_OK` | `"auth_ok"` | 認証成功です。 |

---

## インスタンス変数

| 変数名 | 型 | 説明 |
|--------|----|------|
| `kind` | `str \| None` | 実行結果種別です。初期値は `None` です。 |
| `command` | `str \| list[str] \| None` | 実行コマンドです。 |
| `stdout` | `str` | 標準出力です。 |
| `stderr` | `str` | 標準エラーです。 |
| `returncode` | `int \| None` | 終了コードです。初期値は `0` です。 |
| `result` | `Any` | 任意の付随結果です。 |
| `shell` | `bool` | シェル経由実行かどうかです。 |
| `encoding` | `str` | 出力エンコーディングです。既定は `"utf-8"` です。 |
| `timeout` | `int \| float \| None` | タイムアウト秒数です。 |
| `auth` | `str \| None` | 認証状態です。 |

---

## メソッド

### `__init__() -> None`

上記インスタンス変数を既定値で初期化します。

### `get_auth() -> str | None`

`auth` を返します。

### `set_auth(auth: str) -> None`

`auth` を設定します。

### `get_auth_ok() -> bool`

`auth` が `AUTH_OK` かどうかを返します。

### `get_auth_ng() -> bool`

`auth` が `AUTH_NG` かどうかを返します。

### `get_stdout() -> str`

標準出力を返します。

### `get_stderr() -> str`

標準エラーを返します。

### `get_returncode() -> int | None`

終了コードを返します。

### `get_result() -> Any`

付随結果を返します。同一メソッドがクラス内で 2 回定義されています。

### `get_shell() -> bool`

シェル経由実行かどうかを返します。同一メソッドがクラス内で 2 回定義されています。

### `get_encoding() -> str`

エンコーディングを返します。

### `get_timeout() -> int | None`

タイムアウト秒数を返します。

### `get_kind() -> str | None`

実行結果種別を返します。

### `get_command() -> str | list[str] | None`

実行コマンドを返します。

---

## 依存

なし。

## 設計上の注意

クラス docstring は `__init__` 直前に置かれており、クラス本体の docstring としては解釈されません。`get_result` と `get_shell` は重複定義です。
