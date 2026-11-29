# 外部仕様書 — `AppStore` クラス

**完全修飾名**: yklibpy.db.appstore.AppStore
**種別**: 通常クラス

本書はクラス別内部仕様を正とし、公開面のみを記述する。yklibpy はライブラリであり、CLI アプリ枠（`Clix` / アプリ調停クラス）には該当しない。

取得失敗は例外ではなく `OpResult` で返す場合がある。

## 1. 概要

設定・DB の関連付け定義を保持し、OS とユーザーに応じた保存先の解決、`Storex` の構築、値とディレクトリの入出力を統括する。

## 2. フレームワーク上の位置付け

パッケージ層 `db` の保存先統括。基底クラスはない。依存は `AppConfig`、`Storex`、`OpResult`、`Util` である。

## 3. 依存関係

| 依存先 | 関係 | 用途 |
|--------|------|------|
| `AppConfig` | 参照 | 関連付け辞書のキーと種別定数。 |
| `Storex` | 合成 | 実ファイルの入出力。 |
| `OpResult` | 合成 | 取得失敗を値として返す。 |
| `Util.normalize_string` / `Util.is_empty` | 参照 | ユーザー識別子の正規化。 |
| `Path`, `os.environ`, `sys.platform` | 参照 | OS 別保存先の構築。 |
| `Loggerx` | 参照 | 詳細デバッグログ。 |

## 4. 公開属性・定数

| 名前 | 種別 | 型 | 既定値または値域 | 意味 | 変更可否 |
|------|------|----|------------------|------|----------|
| `user` | インスタンス属性 | `str \| None` | 正規化済み | ユーザー識別子 | 参照可 |
| `home_path` | インスタンス属性 | `Path` | ホーム | ホームディレクトリ | 参照可 |
| `prog_name` | インスタンス属性 | `str` | コンストラクタ引数 | 保存先階層に使うプログラム名 | 参照可 |
| `file_assoc` | インスタンス属性 | 入れ子辞書 | コンストラクタ引数 | 種別・ベース名別のファイル定義と値 | 可変 |
| `directory_assoc` | インスタンス属性 | 入れ子辞書 | コンストラクタ引数 | ディレクトリ定義と解決済みパス | 可変 |

## 5. 公開メソッド一覧

| 名前 | 種別 | 概要 |
|------|------|------|
| `__init__` | インスタンス | ユーザーを正規化し、関連付けを保持する。 |
| `set_ext_name` | インスタンス | ファイル種別を拡張子へ変換する。 |
| `prepare_config_file_and_db_file` | インスタンス | 設定ファイルと DB ファイルを準備する。 |
| `prepare_config_file` / `prepare_db_file` | インスタンス | 対応種別を準備する。 |
| `prepare_file_level1` / `prepare_file_level2` | インスタンス | 種別・ベース名単位で `Storex` を作る。 |
| `prepare_all_files` | インスタンス | 指定種別の全保存先を再構築する。 |
| `prepare_config_directory_and_db_directory` | インスタンス | 設定用と DB 用ディレクトリを準備する。 |
| `prepare_config_directory` / `prepare_db_directory` / `prepare_directory` | インスタンス | ディレクトリ準備。 |
| `prepare_all_directory` | インスタンス | 全ディレクトリ種別を準備する。 |
| `prepare_sub_directory` | インスタンス | `mkdir_db` を呼ぶ。 |
| `get_directory_assoc_from_config` / `get_directory_assoc_from_db` | インスタンス | ディレクトリ定義を `OpResult` で返す。 |
| `load_file_db_all` / `load_file_config_all` / `load_file_db` / `load_file_config` / `load_file_all` | インスタンス | 保存先を読み `VALUE` へ格納する。 |
| `get_file_assoc_from_config` / `get_file_assoc_from_db` | インスタンス | 読み込み済み値を `OpResult` で返す。 |
| `get_file` / `get_config_file` / `get_db_file` | インスタンス | `Storex` を作る。 |
| `get_config_file_for_win` / `get_db_file_for_win` / `get_config_file_for_unix` / `get_db_file_for_unix` | インスタンス | OS 別パス要素を返す。 |
| `get_from_config` | インスタンス | 設定辞書からキーを `OpResult` で取得する。 |
| `output_config` / `output_db` | インスタンス | `Storex` へ辞書を書き出す。 |
| `mkdir_db` | インスタンス | データルート配下にディレクトリを作る。 |
| `show` / `show_config` / `show_db` | インスタンス | 読み込み済み辞書をデバッグログへ出す。 |

## 6. 公開メソッド仕様

### 6.1 `__init__`

**シグネチャ**: `__init__(prog_name, file_assoc, user, directory_assoc=None) -> None`

処理: ユーザーを正規化し、関連付けとホームを保持して、各ファイル定義へ拡張子を補完する。

### 6.2 準備系

`set_ext_name` は全ファイル定義のファイル種別を `Storex.get_ext_name` で拡張子へ変換する。定義欠落時は処理を打ち切る。

`prepare_config_file_and_db_file` / `prepare_config_file` / `prepare_db_file` / `prepare_file_level1` / `prepare_file_level2` / `prepare_all_files` は設定・DB ファイルの保存先を構築する。`prepare_file_level2` は定義から `Storex` を生成し、ユーザー有無に応じた `PATH` スロットへ格納する。

`prepare_*_directory*` / `prepare_sub_directory` はディレクトリを準備する。`prepare_sub_directory` の `kind` は使用せず、常に `mkdir_db(base_name)` を呼ぶ。

### 6.3 取得系（`OpResult`）

`get_directory_assoc_from_config` / `get_directory_assoc_from_db` / `get_file_assoc_from_config` / `get_file_assoc_from_db` / `get_from_config` は成功または診断付き失敗として `OpResult[Any]` を返す。キー不足は説明付き失敗に変換する。

### 6.4 読込・出力

`load_file_*` は対応する `Storex` を読み、ユーザー階層に応じて `VALUE` へ格納する。

`output_config` はユーザー有無に応じた `Storex` へ辞書を書き、関連付けの値も更新する。`output_db` は書き出すが関連付けは更新しない。

### 6.5 パス解決

`get_file` は設定種別なら `get_config_file`、それ以外は `get_db_file` へ振り分ける。未知種別も DB として扱う。

Windows では設定が `APPDATA`（未設定時はホーム配下）、DB が `LOCALAPPDATA`。Unix では設定が `~/.config/<prog_name>/...`、DB が `~/.local/share/<prog_name>/...`。

`mkdir_db` は OS 別データルート配下に `<prog_name>/<key>` を作り、DB ディレクトリ関連付けへパスを保存する。

### 6.6 表示

`show` / `show_config` / `show_db` は読み込み済み辞書の各キーと値をデバッグログへ出す。ログには設定値全体が含まれる場合がある。

## 7. 入出力・永続化

OS 別の設定・DB ファイルとディレクトリ。実 I/O は `Storex` に委譲する。

## 9. 不変条件・状態遷移

関連付け辞書はユーザー有無で値の形が変わる。多数の準備メソッドは `KeyError` を握りつぶして部分初期化を許すため、呼び出し側は準備完了を戻り値で判定できない。

## 10. エラー処理・終了コード

| 事象 | 挙動 | 終了コード |
|------|------|------------|
| 公開メソッドの呼び出し | プロセスは異常終了しない。失敗は `OpResult`、例外、または握りつぶし | なし |
| キー不足の取得 | `OpResult` の失敗 | なし |

## 11. 実装上の対応（参考）

本節は実装を拘束しない。

| 役割 | クラス・モジュール |
|------|-------------------|
| 保存先統括 | `src/yklibpy/db/appstore.py` |
