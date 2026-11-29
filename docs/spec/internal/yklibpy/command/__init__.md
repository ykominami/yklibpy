# command.__init__ — 内部仕様書

**ファイル**: `src/yklibpy/command/__init__.py`

## 概要

コマンド関連クラス（`Command` / `CommandGhUser` / `FetchCount` / `ValueCounterResult`）を再エクスポートし、パッケージの疎通確認用エントリポイントを提供する。

---

## モジュールレベル定数・型

| 変数名 | 値/型 | 用途 |
|--------|-------|------|
| `__all__` | `list[str]` | `Command` / `CommandGhUser` / `FetchCount` / `ValueCounterResult` と 2 つのエントリポイントを公開する。 |

## モジュールレベル関数

### `xmain() -> None`

既定の挨拶をログと標準出力へ出す。

### `ymain() -> None`

別系統の挨拶をログと標準出力へ出す。

---

## 依存

| クラス/変数 | 用途 |
|-------------|------|
| `Command` / `CommandGhUser` / `FetchCount` / `ValueCounterResult` | パッケージ公開 API。 |
| `Loggerx` | 疎通確認ログ。 |

## 設計上の注意

直接実行時は `xmain()` を起動する。
