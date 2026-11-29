# 外部仕様書 — インデックス

`docs/spec/internal` から生成したクラス別・モジュール別外部仕様書の一覧。yklibpy はライブラリであり、CLI アプリ枠の読み方は適用しない。

| ファイル | クラス/モジュール | 概要 |
|---------|--------|------|
| [yklibpy/cli/__init__.md](yklibpy/cli/__init__.md) | —（モジュール） | CLI 基盤の公開 API と疎通確認用エントリポイントを提供する。 |
| [yklibpy/cli/cli.md](yklibpy/cli/cli.md) | `Cli` | argparse によるサブコマンド定義と解析結果を管理する。 |
| [yklibpy/command/__init__.md](yklibpy/command/__init__.md) | —（モジュール） | コマンド関連クラスを再公開する。 |
| [yklibpy/command/command.md](yklibpy/command/command.md) | `Command` | 外部プロセス実行結果を `yklibpy.command.result.Result` として返し、実行回数制御を提供する。 |
| [yklibpy/command/command_gh_user.md](yklibpy/command/command_gh_user.md) | `CommandGhUser` | GitHub CLI の認証ユーザー名を取得する。 |
| [yklibpy/command/fetchcount.md](yklibpy/command/fetchcount.md) | `FetchCount` | 取得履歴 DB から実行回数を選択する。 |
| [yklibpy/command/result.md](yklibpy/command/result.md) | `Result` | コマンド実行結果と認証状態を保持する。 |
| [yklibpy/command/value_counter_result.md](yklibpy/command/value_counter_result.md) | `ValueCounterResult` | 任意値・カウンタ・`yklibpy.command.result.Result` の組と状態フラグを保持する。 |
| [yklibpy/common/__init__.md](yklibpy/common/__init__.md) | —（モジュール） | 共通クラスと疎通確認関数を公開する。 |
| [yklibpy/common/counterx.md](yklibpy/common/counterx.md) | `Counterx` | 上限付き整数カウンタを提供する。 |
| [yklibpy/common/env.md](yklibpy/common/env.md) | `Env` | YAML 設定から処理対象ファイル群を解決する。 |
| [yklibpy/common/info.md](yklibpy/common/info.md) | `Info` | HTML 解析処理のコンテキストを保持する。 |
| [yklibpy/common/loggerx.md](yklibpy/common/loggerx.md) | `Loggerx` | ハンドラ種別と出力先を公開 API で設定し、名前別ロガーへ出力する。 |
| [yklibpy/common/opresult.md](yklibpy/common/opresult.md) | `OpResult` | 成功値または失敗情報を保持する汎用結果型である。 |
| [yklibpy/common/result.md](yklibpy/common/result.md) | `Result` | URL 検証結果を保持する `Util` の入れ子クラスである。 |
| [yklibpy/common/safedict.md](yklibpy/common/safedict.md) | `SafeDict` | 未定義キーをプレースホルダーのまま返す辞書である。 |
| [yklibpy/common/timex.md](yklibpy/common/timex.md) | `Timex` | 日本標準時を ISO 8601 文字列で返す。 |
| [yklibpy/common/unique_list.md](yklibpy/common/unique_list.md) | `UniqueList` | 重複を除きながら追加順を保持する。 |
| [yklibpy/common/util.md](yklibpy/common/util.md) | `Util` | 文字列、URL、パス、DOM 等の汎用操作を集約する。 |
| [yklibpy/common/util_json.md](yklibpy/common/util_json.md) | `UtilJson` | JSON を Python オブジェクトへ変換する。 |
| [yklibpy/common/util_module.md](yklibpy/common/util_module.md) | —（モジュール） | `util.py` の共有型定義を記載する。 |
| [yklibpy/common/util_yaml.md](yklibpy/common/util_yaml.md) | `UtilYaml` | YAML の読み書きとコンストラクター登録を提供する。 |
| [yklibpy/config/__init__.md](yklibpy/config/__init__.md) | —（モジュール） | `AppConfig` と疎通確認関数を公開する。 |
| [yklibpy/config/appconfig.md](yklibpy/config/appconfig.md) | `AppConfig` | アプリ共通のファイル種別と設定構造を定義する。 |
| [yklibpy/db/__init__.md](yklibpy/db/__init__.md) | —（モジュール） | ストレージ関連クラスと CLI 関数を公開する。 |
| [yklibpy/db/appstore.md](yklibpy/db/appstore.md) | `AppStore` | 保存先解決とストレージ入出力を統括する。 |
| [yklibpy/db/db_base.md](yklibpy/db/db_base.md) | `DbBase` | 辞書ベース DB の基底状態を保持する。 |
| [yklibpy/db/db_yaml.md](yklibpy/db/db_yaml.md) | `DbYaml` | YAML と辞書を相互変換する簡易 DB である。 |
| [yklibpy/db/storex.md](yklibpy/db/storex.md) | `Storex` | ファイル種別別のデータ入出力を切り替える。 |
| [yklibpy/htmlparser/__init__.md](yklibpy/htmlparser/__init__.md) | —（モジュール） | HTML パーサーの主要クラスを公開する。 |
| [yklibpy/htmlparser/app.md](yklibpy/htmlparser/app.md) | `App` | HTML ファイル群のスクレイピングを統括する。 |
| [yklibpy/htmlparser/configprepare.md](yklibpy/htmlparser/configprepare.md) | `ConfigPrepare` | HTML パーサー設定へのアクセスを提供する。 |
| [yklibpy/htmlparser/htmlop.md](yklibpy/htmlparser/htmlop.md) | `HtmlOp` | DOM 探索とアンカー情報変換を提供する。 |
| [yklibpy/htmlparser/misc/__init__.md](yklibpy/htmlparser/misc/__init__.md) | —（モジュール） | HTML タグ補助クラス群を再公開する。 |
| [yklibpy/htmlparser/misc/anchortaginfo.md](yklibpy/htmlparser/misc/anchortaginfo.md) | `AnchorTagInfo` | アンカーと周辺 DOM ノードをまとめる。 |
| [yklibpy/htmlparser/misc/anchortagx.md](yklibpy/htmlparser/misc/anchortagx.md) | `AnchorTagx` | アンカー固有情報を持つタグラッパーである。 |
| [yklibpy/htmlparser/misc/priceinfo.md](yklibpy/htmlparser/misc/priceinfo.md) | `PriceInfo` | 旧価格と現在価格のタグ情報を保持する。 |
| [yklibpy/htmlparser/misc/tagx.md](yklibpy/htmlparser/misc/tagx.md) | `Tagx` | BeautifulSoup 要素をログ向けにラップする。 |
| [yklibpy/htmlparser/preparex.md](yklibpy/htmlparser/preparex.md) | `Preparex` | 設定に基づいてディレクトリとファイル群を準備する。 |
| [yklibpy/htmlparser/progress.md](yklibpy/htmlparser/progress.md) | `Progress` | 進捗表示値と辞書表現を保持する。 |
| [yklibpy/htmlparser/scraper.md](yklibpy/htmlparser/scraper.md) | `Scraper` | HTML を解析してリンク辞書を構築する基底クラスである。 |
| [yklibpy/tomlop/__init__.md](yklibpy/tomlop/__init__.md) | —（モジュール） | TOML/YAML 操作 API と CLI 関数を公開する。 |
| [yklibpy/tomlop/fileitem.md](yklibpy/tomlop/fileitem.md) | `FileItem` | 単一ファイルのパス、種別、ストレージを束ねる。 |
| [yklibpy/tomlop/tomlop.md](yklibpy/tomlop/tomlop.md) | `Tomlop` | TOML/YAML 変換、辞書比較、補完を提供する。 |
