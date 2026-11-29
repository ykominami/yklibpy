# 外部仕様書 — `Tomlop` クラス

**完全修飾名**: yklibpy.tomlop.tomlop.Tomlop
**種別**: 通常クラス

本書はクラス別内部仕様を正とし、公開面のみを記述する。yklibpy はライブラリであり、CLI アプリ枠（`Clix` / アプリ調停クラス）には該当しない。

同一モジュールの `zmain` / `toml2yaml` / `yaml2toml` も公開関数である。

## 1. 概要

TOML と YAML の読み書き、辞書の再帰比較・不足値補完・差分整形を担い、CLI から変換処理を起動する。

## 2. フレームワーク上の位置付け

パッケージ層 `tomlop` の変換・比較。基底クラスはない。依存は `FileItem`、`AppConfig`、`UtilYaml` である。

## 3. 依存関係

| 依存先 | 関係 | 用途 |
|--------|------|------|
| `FileItem` | 合成 | 入出力対象の抽象化。 |
| `AppConfig` | 参照 | YAML の拡張子解決。 |
| `toml` | 委譲 | TOML の読み書き。 |
| `UtilYaml` | 委譲 | YAML の読み書き。 |
| `Loggerx` | 参照 | 比較・変換状況とエラーの記録。 |

## 4. 公開属性・定数

| 名前 | 種別 | 型 | 既定値または値域 | 意味 | 変更可否 |
|------|------|----|------------------|------|----------|
| `data` | インスタンス属性 | `Any` | 空 | 読み込み・変換中のデータ | 可変 |
| `ref_file_item` | インスタンス属性 | `FileItem` | `setup` 後 | 参照元 | `setup` が設定 |
| `config_file_item` | インスタンス属性 | `FileItem \| None` | `setup` 後 | 比較先 | `setup` が設定 |

## 5. 公開メソッド一覧

| 名前 | 種別 | 概要 |
|------|------|------|
| `zmain` | モジュール関数 | `Tomlop` を生成して `main()` を起動する。 |
| `toml2yaml` | モジュール関数 | `Tomlop` を生成して同名メソッドを起動する。 |
| `yaml2toml` | モジュール関数 | `Tomlop` を生成して同名メソッドを起動する。 |
| `__init__` | インスタンス | 初回だけファイル種別定義を設定し、作業データを空にする。 |
| `setup` | インスタンス | 参照元と比較先を `FileItem` にする。 |
| `compare_dict` | インスタンス | 辞書の完全一致を判定する。 |
| `merge_dict` | インスタンス | 不足キーを補完する（破壊的）。 |
| `diff_dict` | インスタンス | 差分を日本語見出し付き文字列へ整形する。 |
| `read_toml_external` | インスタンス | UTF-8 TOML を読む。 |
| `write_toml_external` | インスタンス | UTF-8 TOML を書く。 |
| `load_toml` | インスタンス | 参照先指定時だけ TOML を読む。 |
| `exec` | インスタンス | 比較・補完・差分出力を行う。 |
| `main` | インスタンス | CLI 引数から参照元と比較先を決める。 |
| `toml2yaml` | インスタンス | 第 1 引数の TOML を `a.yaml` へ保存する。 |
| `yaml2toml` | インスタンス | 第 1 引数の YAML を読み、出力候補をログへ出す。 |

## 6. 公開メソッド仕様

### 6.1 モジュール関数

`zmain()` / `toml2yaml()` / `yaml2toml()` は `Tomlop` を生成して同名処理を起動する。

### 6.2 `__init__` / `setup`

`__init__` は初回インスタンス時だけファイル種別定義を設定し、作業データを空にする。`setup(ref_file, config_file)` は参照元を `FileItem` にし、比較先が指定されていれば同様に構築する。

### 6.3 `compare_dict` / `merge_dict` / `diff_dict`

`compare_dict` はキー集合と比較値の再帰で完全一致を判定する。`merge_dict` は `dict1` にないキーを `dict2` から追加し、双方が辞書の既存キーだけ再帰的に補完する。`dict1` 自体を変更して返す。`diff_dict` は和集合のキーをソートし、片側だけのキーまたは異なる値を日本語見出し付き文字列へ整形する。差分がなければ空文字を返す。

### 6.4 `read_toml_external` / `write_toml_external` / `load_toml`

`read_toml_external` は UTF-8 TOML を読み `data` に保持して返す。解析失敗またはファイル不在時はログを出して `None` を返す。`write_toml_external` は UTF-8 で書き、成功可否を真偽値で返す。失敗時は例外内容をログへ記録する。`load_toml` は参照先が指定された場合だけ `read_toml_external` を呼ぶ。

### 6.5 `exec`

**シグネチャ**: `exec() -> None`

処理:

1. 参照元を読み、比較先未設定なら `ValueError` を送出する。
2. 比較先へ参照元の不足キーをマージし、完全一致と差分文字列を求める。
3. `new_pyproject.toml` と `diff_pyproject.toml` に補完結果と差分を出力する。

**Raises**: `ValueError` — 比較対象の設定ファイルが未設定の場合。

### 6.6 `main` / `toml2yaml` / `yaml2toml`

`main` は CLI 引数から参照元と比較先を決め、参照元がある場合は初期化後に YAML 拡張子の出力パスへ現在の `data` を出力する。`read_toml_external` や `exec()` は呼ばず、空の `data` を出力し得る。

インスタンスの `toml2yaml` は第 1 引数の TOML を読み、結果を固定パス `a.yaml` へ保存する。`yaml2toml` は第 1 引数の YAML を読み、`.toml` の出力候補パスをログへ出す。実際の TOML 出力は行わない。

## 7. 入出力・永続化

TOML / YAML ファイルの読み書き。固定出力パス `new_pyproject.toml` / `diff_pyproject.toml` / `a.yaml`。ログ出力。

## 10. エラー処理・終了コード

| 事象 | 挙動 | 終了コード |
|------|------|------------|
| 公開操作の呼び出し | プロセスは異常終了しない。失敗は例外、`None`、または真偽値 | なし |
| 比較先未設定の `exec` | `ValueError` | なし |
| TOML 読込失敗 | `None` とログ | なし |

## 11. 実装上の対応（参考）

本節は実装を拘束しない。

| 役割 | クラス・モジュール |
|------|-------------------|
| `FileItem.setup` の 1 回制限 | `_count` |
| 差分値の 1 行整形 | `_format_value` |

注意: `exec()` は `merge_dict` により読み込んだ設定辞書を破壊的に変更する。差分出力文字列を TOML 用 `FileItem` に渡すため、`toml.dump` が期待する辞書型と整合しない可能性がある。`read_toml_external()` の詳細ログは `project.authors` の存在を前提としており、一般 TOML では `KeyError` が伝播する。
