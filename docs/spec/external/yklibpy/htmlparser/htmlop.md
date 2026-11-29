# 外部仕様書 — `HtmlOp` クラス

**完全修飾名**: yklibpy.htmlparser.htmlop.HtmlOp
**種別**: 通常クラス

本書はクラス別内部仕様を正とし、公開面のみを記述する。yklibpy はライブラリであり、CLI アプリ枠（`Clix` / アプリ調停クラス）には該当しない。

## 1. 概要

BeautifulSoup 互換要素を探索し、アンカー要素を `AnchorTagInfo` に変換またはログ出力するステートレスな補助クラスである。

## 2. フレームワーク上の位置付け

パッケージ層 `htmlparser` の DOM 探索補助。基底クラスはない。状態は持たない。

## 3. 依存関係

| 依存先 | 関係 | 用途 |
|--------|------|------|
| `AnchorTagInfo` | 合成 | アンカー要素の情報表現。 |
| `Loggerx` | 参照 | 探索結果とタグ情報の出力。 |

## 5. 公開メソッド一覧

| 名前 | 種別 | 概要 |
|------|------|------|
| `get_anchor_under_b` | クラスメソッド | `b` 要素ごとのアンカー情報一覧を作る。 |
| `get_anchor_all` | クラスメソッド | 配下の全 `a` 要素を変換して返す。 |
| `get_anchor_tag_info` | クラスメソッド | アンカー要素から `AnchorTagInfo` を作る。 |
| `get_anchor_under_div` | クラスメソッド | `div` 配下のアンカー情報をログへ出す。 |
| `print_tag_info` | クラスメソッド | 辞書形式のタグ情報をログへ出す。 |

## 6. 公開メソッド仕様

### 6.1 `get_anchor_under_b`

**シグネチャ**: `get_anchor_under_b(child: Any, cond: Any = None) -> list[list[AnchorTagInfo | None]]`（クラスメソッド）

処理: 条件の有無に応じて `b` 要素を検索し、各要素を `get_anchor_all` へ渡し、二次元配列として返す。

### 6.2 `get_anchor_all`

**シグネチャ**: `get_anchor_all(child: Any) -> list[AnchorTagInfo | None]`（クラスメソッド）

処理: 配下の全 `a` 要素を `get_anchor_tag_info` で変換して返す。

### 6.3 `get_anchor_tag_info`

**シグネチャ**: `get_anchor_tag_info(anchor_tag: Any) -> AnchorTagInfo | None`（クラスメソッド）

処理: アンカー要素が `None` でなければ `AnchorTagInfo` を生成する。

### 6.4 `get_anchor_under_div`

**シグネチャ**: `get_anchor_under_div(child: Any, cond: Any = None) -> None`（クラスメソッド）

処理: `div` 要素群を検索し、各 `div` からアンカー情報を取得して `print_tag_info` へ渡す。

### 6.5 `print_tag_info`

**シグネチャ**: `print_tag_info(assoc: Any) -> None`（クラスメソッド）

処理: 辞書形式の `tag` と `mes_array` を取り出し、メッセージ配列を改行で連結してログへ出す。

**Raises**: `KeyError` / `TypeError` — 引数が期待する辞書構造でない場合。

## 7. 入出力・永続化

ログ出力。ファイルへの永続化はしない。

## 10. エラー処理・終了コード

| 事象 | 挙動 | 終了コード |
|------|------|------------|
| 公開メソッドの呼び出し | プロセスは異常終了しない。失敗は例外で表す | なし |
| `print_tag_info` の不正引数 | `KeyError` / `TypeError` | なし |

## 11. 実装上の対応（参考）

本節は実装を拘束しない。

| 役割 | クラス・モジュール |
|------|-------------------|
| DOM 探索補助 | `src/yklibpy/htmlparser/htmlop.py` |

注意: `get_anchor_under_div` の条件分岐は、`cond is None` の場合に `find_all("div", cond)`、指定時に条件なし検索を行っており、意図と逆である可能性がある。`print_tag_info` は `AnchorTagInfo` の公開属性ではなく辞書形式を前提とし、型注釈とも整合していない。
