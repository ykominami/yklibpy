# 外部仕様書 — `Result` クラス

**完全修飾名**: yklibpy.command.result.Result
**種別**: 通常クラス

本書はクラス別内部仕様を正とし、公開面のみを記述する。yklibpy はライブラリであり、CLI アプリ枠（`Clix` / アプリ調停クラス）には該当しない。

本クラスはコマンド実行結果である。`yklibpy.common.util.Util.Result`（URL 検証結果）とは別クラスである。

## 1. 概要

外部コマンド実行の成否種別、標準出力・標準エラー、終了コード、認証状態を保持する可変データコンテナである。

利用者: `Command.run_command` の戻り値を扱う呼び出し側。

責務外: プロセス実行そのもの。URL 検証結果の表現。

## 2. フレームワーク上の位置付け

パッケージ層 `command` の実行結果型。基底クラスはない。依存はない。

## 3. 依存関係

なし。

## 4. 公開属性・定数

| 名前 | 種別 | 型 | 既定値または値域 | 意味 | 変更可否 |
|------|------|----|------------------|------|----------|
| `KIND_NORMAL` | クラス定数 | `str` | `"normal"` | 正常終了 | 不可 |
| `KIND_TIMEOUT` | クラス定数 | `str` | `"timeout"` | タイムアウト | 不可 |
| `KIND_ERROR` | クラス定数 | `str` | `"error"` | サブプロセスエラー | 不可 |
| `KIND_UNKNOWN` | クラス定数 | `str` | `"unknown"` | 未分類 | 不可 |
| `AUTH_NG` | クラス定数 | `str` | `"auth_ng"` | 認証失敗 | 不可 |
| `AUTH_OK` | クラス定数 | `str` | `"auth_ok"` | 認証成功 | 不可 |
| `kind` | インスタンス属性 | `str \| None` | `None` | 実行結果種別 | 可変 |
| `command` | インスタンス属性 | `str \| list[str] \| None` | 未設定 | 実行コマンド | 可変 |
| `stdout` | インスタンス属性 | `str` | 空文字 | 標準出力 | 可変 |
| `stderr` | インスタンス属性 | `str` | 空文字 | 標準エラー | 可変 |
| `returncode` | インスタンス属性 | `int \| None` | `0` | 終了コード | 可変 |
| `result` | インスタンス属性 | `Any` | 未設定 | 任意の付随結果 | 可変 |
| `shell` | インスタンス属性 | `bool` | 未設定 | シェル経由実行かどうか | 可変 |
| `encoding` | インスタンス属性 | `str` | `"utf-8"` | 出力エンコーディング | 可変 |
| `timeout` | インスタンス属性 | `int \| float \| None` | 未設定 | タイムアウト秒数 | 可変 |
| `auth` | インスタンス属性 | `str \| None` | 未設定 | 認証状態 | 可変 |

## 5. 公開メソッド一覧

| 名前 | 種別 | 概要 |
|------|------|------|
| `__init__` | インスタンス | 既定値で初期化する。 |
| `get_auth` | インスタンス | `auth` を返す。 |
| `set_auth` | インスタンス | `auth` を設定する。 |
| `get_auth_ok` | インスタンス | `auth` が `AUTH_OK` かを返す。 |
| `get_auth_ng` | インスタンス | `auth` が `AUTH_NG` かを返す。 |
| `get_stdout` | インスタンス | 標準出力を返す。 |
| `get_stderr` | インスタンス | 標準エラーを返す。 |
| `get_returncode` | インスタンス | 終了コードを返す。 |
| `get_result` | インスタンス | 付随結果を返す。 |
| `get_shell` | インスタンス | シェル経由実行かどうかを返す。 |
| `get_encoding` | インスタンス | エンコーディングを返す。 |
| `get_timeout` | インスタンス | タイムアウト秒数を返す。 |
| `get_kind` | インスタンス | 実行結果種別を返す。 |
| `get_command` | インスタンス | 実行コマンドを返す。 |

## 6. 公開メソッド仕様

### 6.1 `__init__`

**シグネチャ**: `__init__() -> None`

処理: 公開属性を既定値で初期化する。

### 6.2 `get_auth` / `set_auth`

**シグネチャ**: `get_auth() -> str | None` / `set_auth(auth: str) -> None`

処理: `auth` を取得または設定する。

### 6.3 `get_auth_ok` / `get_auth_ng`

**シグネチャ**: `get_auth_ok() -> bool` / `get_auth_ng() -> bool`

処理: `auth` がそれぞれ `AUTH_OK` / `AUTH_NG` かどうかを返す。

### 6.4 アクセサ

| メソッド | シグネチャ | 戻り値 |
|----------|------------|--------|
| `get_stdout` | `get_stdout() -> str` | 標準出力 |
| `get_stderr` | `get_stderr() -> str` | 標準エラー |
| `get_returncode` | `get_returncode() -> int \| None` | 終了コード |
| `get_result` | `get_result() -> Any` | 付随結果 |
| `get_shell` | `get_shell() -> bool` | シェル経由実行かどうか |
| `get_encoding` | `get_encoding() -> str` | エンコーディング |
| `get_timeout` | `get_timeout() -> int \| None` | タイムアウト秒数 |
| `get_kind` | `get_kind() -> str \| None` | 実行結果種別 |
| `get_command` | `get_command() -> str \| list[str] \| None` | 実行コマンド |

## 10. エラー処理・終了コード

| 事象 | 挙動 | 終了コード |
|------|------|------------|
| 公開メソッドの呼び出し | プロセスは異常終了しない。本クラスは結果を保持するだけである | なし |

`returncode` は実行した外部コマンドの終了コードであり、本ライブラリのプロセス終了コードではない。

## 11. 実装上の対応（参考）

本節は実装を拘束しない。

| 役割 | クラス・モジュール |
|------|-------------------|
| コマンド実行結果 | `src/yklibpy/command/result.py` |

注意: `get_result` と `get_shell` はクラス内で 2 回定義されている。
