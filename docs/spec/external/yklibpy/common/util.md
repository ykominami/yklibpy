# 外部仕様書 — `Util` クラス

**完全修飾名**: yklibpy.common.util.Util
**種別**: 通常クラス

本書はクラス別内部仕様を正とし、公開面のみを記述する。yklibpy はライブラリであり、CLI アプリ枠（`Clix` / アプリ調停クラス）には該当しない。

`is_valid_urls` が返す `Result` は `yklibpy.common.util.Util.Result` であり、`yklibpy.command.result.Result` とは別クラスである。

## 1. 概要

文字列正規化、URL 解析、パス操作、文字コード判定、DOM 探索、TSV 変換を集約する汎用ユーティリティである。

責務外: YAML の低レベル読み書き（`UtilYaml`）、JSON 読込（`UtilJson`）。

## 2. フレームワーク上の位置付け

パッケージ層 `common` の汎用操作。基底クラスはない。入れ子クラスとして `Util.Result` と `Util.UniqueList` を持つ。

## 3. 依存関係

| 依存先 | 関係 | 用途 |
|--------|------|------|
| `yklibpy.common.util`（`util_module.md`） | 参照 | `TargetType` と型変数。 |
| `Util.Result` / `Util.UniqueList` | 合成 | URL 結果と順序付き一意集合。 |
| `Loggerx` | 参照 | 探索、TSV、YAML 処理のログ。 |
| `UtilYaml` | 委譲 | YAML 比較・保存。 |

## 4. 公開属性・定数

| 名前 | 種別 | 型 | 既定値または値域 | 意味 | 変更可否 |
|------|------|----|------------------|------|----------|
| `WINDOWS_RESERVED_PATTERN` | クラス定数 | `re.Pattern` | 予約文字パターン | Windows のディレクトリ名に使えない文字を検出 | 不可 |

## 5. 公開メソッド一覧

| 名前 | 種別 | 概要 |
|------|------|------|
| `get_location` | クラスメソッド | このモジュールのファイル位置を返す。 |
| `get_location_string` | クラスメソッド | 呼び出し元の位置文字列を返す。 |
| `find_paths` | クラスメソッド | パターンで再帰探索する。 |
| `xyz` | クラスメソッド | 固定文字列を情報ログへ出す。 |
| `list_files` | クラスメソッド | ファイル名候補を組み立てる。 |
| `is_valid_urls` | クラスメソッド | URL を検証し `Util.Result` の列を返す。 |
| `extract_cid` | クラスメソッド | `cid` パラメーターを抽出する。 |
| `extract_product_id` | クラスメソッド | `product_id` パラメーターを抽出する。 |
| `extract_base` | クラスメソッド | 指定名のクエリパラメーターを抽出する。 |
| `flatten_gen` | クラスメソッド | 入れ子リストを再帰展開するジェネレーター。 |
| `flatten` | クラスメソッド | 入れ子リストを一つのリストへまとめる。 |
| `ensure_file_path` | クラスメソッド | 親ディレクトリ作成と `touch`。 |
| `ensure_dir_path` | クラスメソッド | ディレクトリを親階層込みで作成する。 |
| `detect_encoding` | クラスメソッド | 文字コードを推定する。 |
| `get_default_encoding` | クラスメソッド | 実行環境の優先文字コードを返す。 |
| `decode_cli_output` | クラスメソッド | バイト列を順にデコードする。 |
| `get_common_parents` | クラスメソッド | 2 要素の共通親タグを返す。 |
| `load_tsv` | クラスメソッド | TSV を辞書配列へ変換する。 |
| `output_tsv` | クラスメソッド | 辞書配列を TSV 化する。 |
| `test_yaml` | インスタンス相当 | Udemy 用 YAML の Time を引き継ぐ。 |
| `test_tsv` | インスタンス相当 | Udemy 用 TSV の Time を引き継ぐ。 |
| `remove_crlf` | クラスメソッド | CR と LF を除去する。 |
| `remove_whitespace` | クラスメソッド | 全ての空白類を除去する。 |
| `remove_non_printable` | クラスメソッド | 表示可能文字だけを残す。 |
| `get_valid_string` | クラスメソッド | `None` と空を空文字へ正規化する。 |
| `is_empty` | クラスメソッド | 正規化後が空か判定する。 |
| `normalize_string` | クラスメソッド | 実質空なら `None`、それ以外は空白除去済み。 |
| `array_to_dict` | クラスメソッド | 辞書配列をキー辞書へ変換する。 |
| `swap_dict` | クラスメソッド | キーと値を入れ替える。 |
| `sanitize_dir_name` | クラスメソッド | Windows 禁止文字を置換する。 |

## 6. 公開メソッド仕様

### 6.1 `get_location` / `get_location_string`

`get_location() -> str` はこのモジュールのファイル位置を返す。`get_location_string() -> str` は呼び出し元のファイル名、行番号、関数名を返し、フレームを得られない場合は `unknown` を返す。

### 6.2 `find_paths`

**シグネチャ**: `find_paths(base_dir: Path, pattern: str, target_type: TargetType = "both") -> list[Path]`（クラスメソッド）

処理: 起点がディレクトリか検証し、`rglob` で再帰列挙し、`file` / `dir` / `both` に応じて返す。

**Raises**: `ValueError` — 起点がディレクトリでない場合。

### 6.3 `xyz` / `list_files`

`xyz() -> None` は固定文字列 `xyz` を情報ログへ出す。`list_files(name, parts, suffix) -> list[str]` は各区分を `name-part-suffix` 形式のファイル名候補へ変換する。

### 6.4 `is_valid_urls`

**シグネチャ**: `is_valid_urls(urls: List[str]) -> List[Util.Result]`（クラスメソッド）

処理: URL ごとに空入力、スキーム、構成要素を順に検査し、理由付き `yklibpy.common.util.Util.Result` を返す。

### 6.5 `extract_cid` / `extract_product_id` / `extract_base`

`extract_cid` / `extract_product_id` は該当パラメーターを抽出し、見つからなければ空文字を返す。`extract_base(base, text)` は指定名のクエリパラメーター値を正規表現で抽出し、`str | None` を返す。

### 6.6 `flatten_gen` / `flatten`

入れ子のリストだけを再帰展開する。ジェネレーターまたは一つのリストを返す。

### 6.7 `ensure_file_path` / `ensure_dir_path`

親ディレクトリを必要に応じて作成する。ファイルは `touch`、ディレクトリは親階層込みで作成して返す。入力が `None` なら `None`。

### 6.8 `detect_encoding` / `get_default_encoding` / `decode_cli_output`

文字コード推定、環境既定の取得、UTF-8 / CP932 / 環境既定の順のデコード。全て失敗した場合は置換付き UTF-8 で返す。

### 6.9 `get_common_parents`

**シグネチャ**: `get_common_parents(element1: Tag, element2: Tag) -> List[Tag]`（クラスメソッド）

処理: 各要素から親 `Tag` をルート方向へ収集し、共通するタグを順序付きで返す。

### 6.10 `load_tsv` / `output_tsv`

`load_tsv` は TSV を辞書配列へ変換する。列名未指定時は先頭行をヘッダーにする。空ファイルで列名も無い場合は `ValueError`。

`output_tsv` は指定列順で TSV 化し、必要なら UTF-8 ファイルへ保存する。レコードが空で列名も無い場合は `ValueError`。`fieldnames` 未指定かつレコードありの場合も空ヘッダーで出力する。

### 6.11 `test_yaml` / `test_tsv`

2 件の Udemy 用 YAML または TSV を照合し、`Time` を旧データから新データへ引き継いで保存する。名称に反して本番コード内でファイルを書き換える。

### 6.12 文字列正規化

`remove_crlf` / `remove_whitespace` / `remove_non_printable` / `get_valid_string` / `is_empty` / `normalize_string` は内部仕様どおり空白・制御文字を正規化する。

### 6.13 `array_to_dict` / `swap_dict` / `sanitize_dir_name`

`array_to_dict` は辞書配列を指定項目の文字列表現で引ける辞書へ変換する。要素が辞書でないと `TypeError`、項目が無いと `KeyError`、キー値が許可されたスカラー型でないと `ValueError`。

`swap_dict` はキーと値を入れ替える。`sanitize_dir_name` は Windows 禁止文字を `_` に置換し、末尾のピリオドを除去する。結果が空なら `_none` を返す。

## 7. 入出力・永続化

パス探索、ファイル `touch`、ディレクトリ作成、TSV / YAML の読み書き、ログ出力。

## 10. エラー処理・終了コード

| 事象 | 挙動 | 終了コード |
|------|------|------------|
| 公開メソッドの呼び出し | プロセスは異常終了しない。失敗は例外、空文字、または `Util.Result` で表す | なし |
| `find_paths` の不正起点 | `ValueError` | なし |
| `load_tsv` / `output_tsv` の空入力 | `ValueError` | なし |
| `array_to_dict` の不正要素 | `TypeError` / `KeyError` / `ValueError` | なし |

## 11. 実装上の対応（参考）

本節は実装を拘束しない。

| 役割 | クラス・モジュール |
|------|-------------------|
| 汎用操作 | `src/yklibpy/common/util.py` |

注意: 責務が文字列、DOM、ファイル、TSV、YAML に広がっている。
