# 外部仕様書 — `Loggerx` クラス

**完全修飾名**: yklibpy.common.loggerx.Loggerx
**種別**: 通常クラス

本書はクラス別内部仕様を正とし、公開面のみを記述する。yklibpy はライブラリであり、CLI アプリ枠（`Clix` / アプリ調停クラス）には該当しない。

## 1. 概要

ハンドラ種別・ログレベル・ログファイルをクラス変数として保持し、名前別の標準 `logging.Logger` をキャッシュして共通ログ出力を提供する。

利用者: ライブラリ各層および呼び出し側。

責務外: ログの集約・転送基盤そのもの（標準 `logging` に委譲する）。

## 2. フレームワーク上の位置付け

パッケージ層 `common` のログ基盤。基底クラスはない。依存は標準 `logging` である。

## 3. 依存関係

| 依存先 | 関係 | 用途 |
|--------|------|------|
| `logging` | 委譲 | ロガー生成、レベル設定、ログ記録。 |
| `RotatingFileHandler` / `TimedRotatingFileHandler` | 参照 | 回転ファイル出力。 |
| `Path` | 参照 | ログファイルパスの解決。 |

## 4. 公開属性・定数

| 名前 | 種別 | 型 | 既定値または値域 | 意味 | 変更可否 |
|------|------|----|------------------|------|----------|
| `STREAM_HANDLER` | クラス定数 | `int` | `1` | ストリーム出力用ハンドラ種別 | 不可 |
| `FILE_HANDLER` | クラス定数 | `int` | `2` | 通常ファイル出力用ハンドラ種別 | 不可 |
| `ROTATING_FILE_HANDLER` | クラス定数 | `int` | `4` | サイズ回転ファイル出力用 | 不可 |
| `TIMED_ROTATING_FILE_HANDLER` | クラス定数 | `int` | `8` | 時間回転ファイル出力用 | 不可 |
| `STREAM_HANDLER_AND_FILE_HANDLER` | クラス定数 | `int` | `1 \| 2` | ストリームと通常ファイル | 不可 |
| `STREAM_HANDLER_AND_ROTATING_FILE_HANDLER` | クラス定数 | `int` | `1 \| 4` | ストリームとサイズ回転ファイル | 不可 |
| `STREAM_HANDLER_AND_TIMED_ROTATING_FILE_HANDLER` | クラス定数 | `int` | `1 \| 8` | ストリームと時間回転ファイル | 不可 |
| `DEBUG` / `INFO` / `WARNING` / `ERROR` / `CRITICAL` | クラス定数 | `int` | `logging` 同名定数 | ログレベルの別名 | 不可 |

## 5. 公開メソッド一覧

| 名前 | 種別 | 概要 |
|------|------|------|
| `init_loggerx` | クラスメソッド | 種別・レベル・ファイルを検証して記憶する。 |
| `set_log_level` | クラスメソッド | 共通ログレベルを更新する。 |
| `debug` | クラスメソッド | デバッグログを出力する。 |
| `info` | クラスメソッド | 情報ログを出力する。 |
| `warning` | クラスメソッド | 警告ログを出力する。 |
| `error` | クラスメソッド | エラーログを出力する。 |
| `critical` | クラスメソッド | 致命的エラーログを出力する。 |

## 6. 公開メソッド仕様

### 6.1 `init_loggerx`

**シグネチャ**: `init_loggerx(logger_kind: int, log_level: int, log_file: str | None = None, encoding: str = "utf-8") -> None`（クラスメソッド）

処理:

1. 種別・レベル・エンコーディングが不正なら `ValueError` を送出する。
2. ファイル必須種別で `log_file` が空なら `ValueError` を送出する。
3. `log_file` が空でなければ、絶対パスはそのまま、相対パスはカレントディレクトリ基準で解決する。
4. 設定をクラス状態へ記憶する。

**Raises**: `ValueError` — 種別・レベル・エンコーディング・ファイルパスが不正な場合。

### 6.2 `set_log_level`

**シグネチャ**: `set_log_level(log_level: int = logging.INFO) -> None`（クラスメソッド）

処理: 共通ログレベルを更新し、`logging.basicConfig` にも設定する。

### 6.3 `debug` / `info` / `warning` / `error` / `critical`

**シグネチャ**: `<level>(message: str, name: str | None = None) -> None`（クラスメソッド）

処理: 指定名、または既定名 `yklibpy` のロガーへ対応レベルで出力する。

副作用: ログ出力。

## 7. 入出力・永続化

ファイル系種別ではログファイルへ書き出す。ストリーム種別では標準出力系へ出す。

## 9. 不変条件・状態遷移

- 設定はクラス共有状態として保持される。
- 名前別ロガーはキャッシュされ、同一名では再利用される。

## 10. エラー処理・終了コード

| 事象 | 挙動 | 終了コード |
|------|------|------------|
| 公開メソッドの呼び出し | プロセスは異常終了しない。失敗は例外で表す | なし |
| `init_loggerx` の不正引数 | `ValueError` | なし |

## 11. 実装上の対応（参考）

本節は実装を拘束しない。

| 役割 | クラス・モジュール |
|------|-------------------|
| 受け付け種別集合 | `_VALID_LOGGER_KINDS` |
| ファイル必須種別 | `_FILE_LOGGER_KINDS`（`{2, 4, 8}`。組み合わせ種別は含まない） |
| 受け付けレベル | `_VALID_LOG_LEVELS` |
| 名前別キャッシュ | `_loggers` |
| 現在設定 | `_logger_kind` / `_log_level` / `_log_file` / `_file_encoding` |
| ハンドラ生成 | `_create_handler` |
| ロガー取得 | `_get_or_create` |

注意: 組み合わせ種別は `init_loggerx` では `log_file` 必須検査の対象外である。一方、ハンドラ生成は組み合わせ種別でもファイルハンドラだけを作り、ストリームハンドラは追加しない。`log_file` 未設定のまま組み合わせ種別でロガーを作ると失敗する。
