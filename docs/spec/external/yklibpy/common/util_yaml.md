# 外部仕様書 — `UtilYaml` クラス

**完全修飾名**: yklibpy.common.util_yaml.UtilYaml
**種別**: 通常クラス

本書はクラス別内部仕様を正とし、公開面のみを記述する。yklibpy はライブラリであり、CLI アプリ枠（`Clix` / アプリ調停クラス）には該当しない。

## 1. 概要

YAML の読み書きと、Python オブジェクトタグを値へ変換するコンストラクター登録を提供する。

## 2. フレームワーク上の位置付け

パッケージ層 `common` の YAML ユーティリティ。基底クラスはない。

## 3. 依存関係

| 依存先 | 関係 | 用途 |
|--------|------|------|
| `yaml` | 委譲 | YAML の構築、読込、保存。 |
| `Loggerx` | 参照 | コンストラクター登録と読込を記録する。 |

## 5. 公開メソッド一覧

| 名前 | 種別 | 概要 |
|------|------|------|
| `ignore_python_object_tag` | クラスメソッド | ノード種別に応じて標準値へ構築する。 |
| `safe_load` | クラスメソッド | `yaml.SafeLoader` で入力を読み込む。 |
| `load_yaml` | クラスメソッド | UTF-8 の YAML ファイルを読む。 |
| `save_yaml` | クラスメソッド | 辞書を YAML 文字列化し、必要なら保存する。 |

## 6. 公開メソッド仕様

### 6.1 `ignore_python_object_tag`

**シグネチャ**: `ignore_python_object_tag(loader: Any, node: Any) -> Any`（クラスメソッド）

処理: ノード種別に応じて mapping、sequence、scalar の標準値へ構築する。

### 6.2 `safe_load`

**シグネチャ**: `safe_load(f: Any) -> Any`（クラスメソッド）

処理: `yaml.SafeLoader` で入力を読み込む。

### 6.3 `load_yaml`

**シグネチャ**: `load_yaml(input_path: Path) -> dict[str, Any]`（クラスメソッド）

処理: UTF-8 の YAML ファイルを `FullLoader` で読み込み、空なら空辞書を返す。

### 6.4 `save_yaml`

**シグネチャ**: `save_yaml(assoc: dict[Any, Any], output_path: Path | None = None) -> str`（クラスメソッド）

処理: 辞書をキー順維持・Unicode 許可の YAML 文字列へ変換し、指定時は UTF-8 ファイルへ保存する。

戻り値: YAML 文字列。

## 7. 入出力・永続化

YAML ファイルの読み書き。`save_yaml` はパス指定時のみファイルへ書く。

## 10. エラー処理・終了コード

| 事象 | 挙動 | 終了コード |
|------|------|------------|
| 公開メソッドの呼び出し | プロセスは異常終了しない。失敗は例外または空辞書で表す | なし |

## 11. 実装上の対応（参考）

本節は実装を拘束しない。

| 役割 | クラス・モジュール |
|------|-------------------|
| コンストラクター登録済み状態 | `_constructors_registered` |
| タグ登録 | `_register_constructors`（渡された `tags` リストを変更する） |

注意: `_register_constructors` は PyYAML のグローバルな `SafeLoader` 登録状態も変更する。`load_yaml` は名前に反して `FullLoader` を使用する。
