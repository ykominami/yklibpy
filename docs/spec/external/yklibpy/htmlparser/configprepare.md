# 外部仕様書 — `ConfigPrepare` クラス

**完全修飾名**: yklibpy.htmlparser.configprepare.ConfigPrepare
**種別**: 通常クラス

本書はクラス別内部仕様を正とし、公開面のみを記述する。yklibpy はライブラリであり、CLI アプリ枠（`Clix` / アプリ調停クラス）には該当しない。

## 1. 概要

HTML パーサ関連の設定辞書とその基準ファイル位置を保持し、既知の設定階層へ簡潔にアクセスする。

## 2. フレームワーク上の位置付け

パッケージ層 `htmlparser` の設定アクセス。基底クラスはない。

## 3. 依存関係

| 依存先 | 関係 | 用途 |
|--------|------|------|
| `Path` | 参照 | 設定ファイル位置の表現。 |

## 4. 公開属性・定数

| 名前 | 種別 | 型 | 既定値または値域 | 意味 | 変更可否 |
|------|------|----|------------------|------|----------|
| `parent_file_path` | インスタンス属性 | `Path` | コンストラクタ引数 | 設定の基準となる親ファイル位置 | 参照可 |
| `assoc` | インスタンス属性 | `dict[str, Any]` | コンストラクタ引数 | 設定値を保持する辞書 | 参照可 |

## 5. 公開メソッド一覧

| 名前 | 種別 | 概要 |
|------|------|------|
| `__init__` | インスタンス | 基準パスと設定辞書を保持する。 |
| `get` | インスタンス | トップレベルの指定キーを返す。 |
| `get_command` | インスタンス | `command` セクションを返す。 |
| `get_command_dir` | インスタンス | `command.dir` を返す。 |
| `get_category_config_file_extname` | インスタンス | `category-config-file-extname` を返す。 |
| `get_utility_category` | インスタンス | `command.utility-category` を返す。 |
| `get_utility_root` | インスタンス | `command.utility-root` を返す。 |
| `get_category` | インスタンス | `category` セクションを返す。 |
| `get_htmlparser` | インスタンス | `category.htmlparser` を返す。 |

## 6. 公開メソッド仕様

### 6.1 `__init__`

**シグネチャ**: `__init__(parent_file_path: Path, assoc: dict[str, Any]) -> None`

処理: 基準パスと設定辞書を保持する。

### 6.2 `get`

**シグネチャ**: `get(key: str) -> Any`

処理: トップレベルの指定キーに対応する値を返す。

**Raises**: `KeyError` — キーが設定辞書に存在しない場合。

### 6.3 階層アクセサ

全アクセサーは辞書の直接添字参照を使う。必須キーの欠落時には `KeyError` が伝播する。戻り値は `Any` であり、型や値の妥当性検証は行わない。

## 10. エラー処理・終了コード

| 事象 | 挙動 | 終了コード |
|------|------|------------|
| 公開メソッドの呼び出し | プロセスは異常終了しない。失敗は `KeyError` | なし |
| 必須キー欠落 | `KeyError` | なし |

## 11. 実装上の対応（参考）

本節は実装を拘束しない。

| 役割 | クラス・モジュール |
|------|-------------------|
| 設定アクセス | `src/yklibpy/htmlparser/configprepare.py` |
