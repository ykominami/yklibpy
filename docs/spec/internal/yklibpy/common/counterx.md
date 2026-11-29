# Counterx — 内部仕様書

**ファイル**: `src/yklibpy/common/counterx.py`
**継承**: なし

## 概要

上限付き整数カウンタです。初期値と上限を保持し、インクリメントと現在値・増分可否の照会を提供します。

---

## インスタンス属性

| 属性名 | 型 | 説明 |
|--------|----|------|
| `value` | `int` | 現在のカウンタ値です。 |
| `max_value` | `int \| None` | 上限です。 |

---

## メソッド

### `__init__(self, initial_value: int = 0, max_value: int = None) -> None`

初期値と上限を保持します。

### `increment(self) -> int`

カウンタを 1 増やし、増加後の値を返します。

### `get_value(self) -> int`

現在のカウンタ値を返します。

### `can_increment(self) -> bool`

`value < max_value` の結果を返します。

## 依存

なし。
