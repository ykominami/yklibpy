# 外部仕様書 — `ValueCounterResult` クラス

**完全修飾名**: yklibpy.command.value_counter_result.ValueCounterResult
**種別**: 通常クラス

本書はクラス別内部仕様を正とし、公開面のみを記述する。yklibpy はライブラリであり、CLI アプリ枠（`Clix` / アプリ調停クラス）には該当しない。

保持する `Result` は `yklibpy.command.result.Result` である。

## 1. 概要

任意型の値、`Counterx`、および `yklibpy.command.result.Result` を保持し、その組み合わせから状態フラグ `state` を定める。

## 2. フレームワーク上の位置付け

パッケージ層 `command` の複合結果型。基底クラスはない。依存は `Counterx` と `yklibpy.command.result.Result` である。

## 3. 依存関係

| 依存先 | 関係 | 用途 |
|--------|------|------|
| `Counterx` | 合成 | カウンタの保持。 |
| `yklibpy.command.result.Result` | 合成 | 実行結果と認証状態の判定。 |
| `TypeVar('T')` | 参照 | 任意値の型パラメータ。 |

## 4. 公開属性・定数

| 名前 | 種別 | 型 | 既定値または値域 | 意味 | 変更可否 |
|------|------|----|------------------|------|----------|
| `STATE_ANY_VALUE` | クラス定数 | `int` | `8` | 任意値が存在するビット | 不可 |
| `STATE_COUNTER` | クラス定数 | `int` | `4` | カウンタが存在するビット | 不可 |
| `STATE_RESULT_VALUE` | クラス定数 | `int` | `2` | `Result` が存在するビット | 不可 |
| `STATE_NONE` | クラス定数 | `int` | `0` | 空状態 | 不可 |
| `STATE_RESULT_AUTH_OK` | クラス定数 | `int` | `1` | 認証成功ビット | 不可 |
| `STATE_RESULT_AUTH_NG` | クラス定数 | `int` | `0` | 認証失敗ビット。`STATE_NONE` と同値 | 不可 |
| `STATE_ANY_NONE_NONE` | クラス定数 | `int` | `STATE_ANY_VALUE` | 値のみ | 不可 |
| `STATE_ANY_NONE_RESULT` | クラス定数 | `int` | `STATE_ANY_VALUE \| STATE_RESULT_VALUE` | 値と `Result` | 不可 |
| `STATE_ANY_NONE_RESULT_AUTH_OK` | クラス定数 | `int` | 値 + `Result` + 認証成功 | カウンタ無し・認証成功 | 不可 |
| `STATE_ANY_NONE_RESULT_AUTH_NG` | クラス定数 | `int` | 値 + `Result` + 認証失敗 | `STATE_ANY_NONE_RESULT` と同値になり得る | 不可 |
| `STATE_ANY_COUNTER_NONE` | クラス定数 | `int` | 値 + カウンタ | 値とカウンタ | 不可 |
| `STATE_ANY_COUNTER_RESULT` | クラス定数 | `int` | 値 + カウンタ + `Result` | 三者とも存在 | 不可 |
| `value` | インスタンス属性 | `T` | コンストラクタ引数 | 任意値 | 参照可 |
| `counter` | インスタンス属性 | `Counterx \| None` | コンストラクタ引数 | カウンタ | 参照可 |
| `result` | インスタンス属性 | `Result \| None` | コンストラクタ引数 | コマンド実行結果 | 参照可 |
| `state` | インスタンス属性 | `int` | 組み合わせから設定 | 状態フラグ | 初期化時に設定 |

## 5. 公開メソッド一覧

| 名前 | 種別 | 概要 |
|------|------|------|
| `__init__` | インスタンス | 値・カウンタ・`Result` を保持し `state` を設定する。 |
| `get_state` | インスタンス | `state` を返す。 |
| `get_value` | インスタンス | `value` を返す。 |
| `get_counter` | インスタンス | `counter` を返す。 |
| `get_result` | インスタンス | `result` を返す。 |
| `__str__` | インスタンス | 文字列表現を返す。 |
| `__repr__` | インスタンス | `__str__()` と同じ文字列を返す。 |

## 6. 公開メソッド仕様

### 6.1 `__init__`

**シグネチャ**: `__init__(self, value: T, counter: Counterx, result: Result) -> None`

処理:

1. `counter is None` かつ `result is None` のとき、未定義名 `STATE_ANY_NONE_NOE` を参照して `state` を設定する。
2. `counter is None` かつ `result` ありのとき、`result.get_auth() == AUTH_NG` なら `STATE_ANY_NONE_RESULT_AUTH_NG`、それ以外は `STATE_ANY_NONE_RESULT_AUTH_OK` とする。
3. `counter` ありかつ `result is None` なら `STATE_ANY_COUNTER_NONE`、両方ありなら `STATE_ANY_COUNTER_RESULT` とする。

### 6.2 `get_state` / `get_value` / `get_counter` / `get_result`

それぞれ `state`、`value`、`counter`、`result` を返す。

### 6.3 `__str__` / `__repr__`

**シグネチャ**: `__str__(self) -> str` / `__repr__(self) -> str`

処理: `ValueCountResult(value=..., count=...)` 形式の文字列を返す。`__repr__` は `__str__()` と同じ文字列を返す。

## 9. 不変条件・状態遷移

- `STATE_RESULT_AUTH_NG` は `0` のため、カウンタ無し・認証失敗は `STATE_ANY_NONE_RESULT` と同値になる。

## 10. エラー処理・終了コード

| 事象 | 挙動 | 終了コード |
|------|------|------------|
| 公開メソッドの呼び出し | プロセスは異常終了しない。失敗は例外で表す | なし |
| `STATE_ANY_NONE_NOE` 参照 | 未定義名のため例外になり得る | なし |
| `__str__` の `self.count` | 未定義属性のため例外になり得る | なし |

## 11. 実装上の対応（参考）

本節は実装を拘束しない。

| 役割 | クラス・モジュール |
|------|-------------------|
| 複合結果 | `src/yklibpy/command/value_counter_result.py` |

注意: `STATE_ANY_NONE_NONE` は定義されているが、`counter` も `result` も無い分岐は存在しない名前 `STATE_ANY_NONE_NOE` を参照する。`__str__` は未定義属性 `self.count` を参照する。
