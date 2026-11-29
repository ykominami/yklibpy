# Loggerx — 内部仕様書

**ファイル**: `src/yklibpy/common/loggerx.py`
**継承**: なし

## 概要

ハンドラ種別・ログレベル・ログファイルをクラス変数として保持し、名前別の標準 `logging.Logger` をキャッシュして共通ログ出力を提供する。

---

## クラス定数

| 定数名 | 値 | 説明 |
|--------|----|------|
| `STREAM_HANDLER` | `1` | ストリーム出力用ハンドラ種別です。 |
| `FILE_HANDLER` | `2` | 通常ファイル出力用ハンドラ種別です。 |
| `ROTATING_FILE_HANDLER` | `4` | サイズ回転ファイル出力用ハンドラ種別です。 |
| `TIMED_ROTATING_FILE_HANDLER` | `8` | 時間回転ファイル出力用ハンドラ種別です。 |
| `STREAM_HANDLER_AND_FILE_HANDLER` | `1 \| 2` | ストリームと通常ファイルの組み合わせ種別です。 |
| `STREAM_HANDLER_AND_ROTATING_FILE_HANDLER` | `1 \| 4` | ストリームとサイズ回転ファイルの組み合わせ種別です。 |
| `STREAM_HANDLER_AND_TIMED_ROTATING_FILE_HANDLER` | `1 \| 8` | ストリームと時間回転ファイルの組み合わせ種別です。 |
| `_VALID_LOGGER_KINDS` | 上記 7 種の `frozenset` | `init_loggerx` が受け付ける種別です。 |
| `_FILE_LOGGER_KINDS` | `{2, 4, 8}` | ログファイル必須とする種別です。組み合わせ種別は含みません。 |
| `DEBUG` / `INFO` / `WARNING` / `ERROR` / `CRITICAL` | `logging` 同名定数 | ログレベルの別名です。 |
| `_VALID_LOG_LEVELS` | 上記 5 レベルの `frozenset` | `init_loggerx` が受け付けるログレベルです。 |
| `_loggers` | `dict[str, logging.Logger]` | 生成済みロガーの名前別キャッシュです。 |
| `_logger_kind` | `STREAM_HANDLER` | 現在のハンドラ種別です。 |
| `_log_level` | `logging.INFO` | 全ロガーへ適用する現在のログレベルです。 |
| `_log_file` | `Path \| None` | ファイル出力先です。相対パスはカレントディレクトリ基準に解決済みです。 |
| `_file_encoding` | `"utf-8"` | ファイル出力時のエンコーディングです。 |

---

## メソッド

### `init_loggerx(logger_kind: int, log_level: int, log_file: str | None = None, encoding: str = "utf-8") -> None` (classmethod)

引数を検証し、違反がなければクラス変数へ記憶します。

処理フロー:

1. `logger_kind` が `_VALID_LOGGER_KINDS` に無い、`log_level` が `_VALID_LOG_LEVELS` に無い、`encoding` が空なら `ValueError` を送出します。
2. 種別が `_FILE_LOGGER_KINDS` に含まれる場合、`log_file` が空なら `ValueError` を送出します。
3. `log_file` が空でなければ、絶対パスはそのまま、相対パスはカレントディレクトリ基準で `Path` 化します。
4. `_logger_kind`、`_log_level`、`_log_file`、`_file_encoding` へ記憶します。

**Raises**: `ValueError` — 種別・レベル・エンコーディング・ファイルパスが不正な場合。

### `set_log_level(log_level: int = logging.INFO) -> None` (classmethod)

共通ログレベルを更新し、`logging.basicConfig` にも設定します。

### `_create_handler() -> logging.Handler` (classmethod)

クラス変数に従いハンドラを 1 つ生成します。

処理フロー:

1. 種別が `STREAM_HANDLER` なら `StreamHandler` を返します。
2. `_log_file` が無ければ `ValueError` を送出します。
3. 通常ファイル系種別なら `FileHandler`、サイズ回転系なら `RotatingFileHandler`、時間回転系なら `TimedRotatingFileHandler` を、記憶したパスとエンコーディングで生成します。

**Raises**: `ValueError` — ファイルパス未設定、または未知の種別。

### `_get_or_create(name: str) -> logging.Logger` (classmethod)

`_loggers` から名前でロガーを取得します。無ければ `init_loggerx` で記憶した設定に従い生成して登録します。

処理フロー:

1. `_loggers` に `name` があればそのロガーを使います。
2. 無ければ `logging.getLogger(name)` を取得し、`_create_handler()` のハンドラを追加し、`propagate` を `False` にして `_loggers` へ登録します。
3. ロガーのレベルを `_log_level` に合わせて返します。

### `debug(message: str, name: str | None = None) -> None` (classmethod)

指定名、または既定名 `yklibpy` のロガーへデバッグログを出力します。

### `info(message: str, name: str | None = None) -> None` (classmethod)

情報ログを出力します。

### `warning(message: str, name: str | None = None) -> None` (classmethod)

警告ログを出力します。

### `error(message: str, name: str | None = None) -> None` (classmethod)

エラーログを出力します。

### `critical(message: str, name: str | None = None) -> None` (classmethod)

致命的エラーログを出力します。

---

## 依存

| クラス/変数 | 用途 |
|-------------|------|
| `logging` | ロガー生成、レベル設定、ログ記録を担当します。 |
| `RotatingFileHandler` / `TimedRotatingFileHandler` | 回転ファイル出力を担当します。 |
| `Path` | ログファイルパスの解決に使用します。 |

## 設計上の注意

組み合わせ種別（`STREAM_HANDLER_AND_*`）は `_VALID_LOGGER_KINDS` には含まれますが `_FILE_LOGGER_KINDS` には含まれないため、`init_loggerx` では `log_file` 必須検査の対象外です。一方 `_create_handler` は組み合わせ種別でもファイルハンドラだけを生成し、ストリームハンドラは追加しません。`log_file` が未設定のまま組み合わせ種別でロガーを作ると `_create_handler` が失敗します。
