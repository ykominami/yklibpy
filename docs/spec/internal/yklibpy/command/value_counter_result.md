# ValueCounterResult — 内部仕様書

**ファイル**: `src/yklibpy/command/value_counter_result.py`
**継承**: なし

## 概要

任意型の値、`Counterx`、および `yklibpy.command.result.Result` を保持し、その組み合わせから状態フラグ `state` を定めます。

---

## クラス定数

| 定数名 | 値 | 説明 |
|--------|----|------|
| `STATE_ANY_VALUE` | `8` | 任意値が存在するビットです。 |
| `STATE_COUNTER` | `4` | カウンタが存在するビットです。 |
| `STATE_RESULT_VALUE` | `2` | `Result` が存在するビットです。 |
| `STATE_NONE` | `0` | 空状態です。 |
| `STATE_RESULT_AUTH_OK` | `1` | 認証成功ビットです。 |
| `STATE_RESULT_AUTH_NG` | `0` | 認証失敗ビットです。`STATE_NONE` と同値です。 |
| `STATE_ANY_NONE_NONE` | `STATE_ANY_VALUE` | 値のみです。 |
| `STATE_ANY_NONE_RESULT` | `STATE_ANY_VALUE \| STATE_RESULT_VALUE` | 値と `Result` です。 |
| `STATE_ANY_NONE_RESULT_AUTH_OK` | 値 + `Result` + 認証成功 | カウンタ無し・認証成功です。 |
| `STATE_ANY_NONE_RESULT_AUTH_NG` | 値 + `Result` + 認証失敗 | カウンタ無し・認証失敗です。`STATE_RESULT_AUTH_NG` が 0 のため `STATE_ANY_NONE_RESULT` と同値です。 |
| `STATE_ANY_COUNTER_NONE` | 値 + カウンタ | 値とカウンタです。 |
| `STATE_ANY_COUNTER_RESULT` | 値 + カウンタ + `Result` | 三者とも存在する状態です。 |

---

## インスタンス変数

| 変数名 | 型 | 説明 |
|--------|----|------|
| `value` | `T` | 任意値です。 |
| `counter` | `Counterx \| None` | カウンタです。 |
| `result` | `Result \| None` | コマンド実行結果です。 |
| `state` | `int` | 組み合わせから定めた状態フラグです。 |

---

## メソッド

### `__init__(self, value: T, counter: Counterx, result: Result) -> None`

値・カウンタ・`Result` を保持し、組み合わせに応じて `state` を設定します。

処理フロー:

1. `counter is None` かつ `result is None` のとき `STATE_ANY_NONE_NOE` を参照して `state` を設定します。
2. `counter is None` かつ `result` ありのとき、`result.get_auth() == AUTH_NG` なら `STATE_ANY_NONE_RESULT_AUTH_NG`、それ以外は `STATE_ANY_NONE_RESULT_AUTH_OK` とします。
3. `counter` ありかつ `result is None` なら `STATE_ANY_COUNTER_NONE`、両方ありなら `STATE_ANY_COUNTER_RESULT` とします。

### `get_state(self) -> int`

`state` を返します。

### `get_value(self) -> T`

`value` を返します。

### `get_counter(self) -> Counterx`

`counter` を返します。

### `get_result(self) -> Result`

`result` を返します。

### `__str__(self) -> str`

`ValueCountResult(value=..., count=...)` 形式の文字列を返します。

### `__repr__(self) -> str`

`__str__()` と同じ文字列を返します。

## 依存

| クラス/変数 | 用途 |
|-------------|------|
| `Counterx` | カウンタの保持 |
| `Result` | 実行結果と認証状態の判定 |
| `TypeVar('T')` | 任意値の型パラメータ |

## 設計上の注意

`STATE_ANY_NONE_NONE` は定義されていますが、`counter` も `result` も無い分岐は存在しない名前 `STATE_ANY_NONE_NOE` を参照します。`__str__` は未定義属性 `self.count` を参照します。
