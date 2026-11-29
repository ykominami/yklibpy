from __future__ import annotations

from typing import Generic, TypeVar

from yklibpy.command.result import Result
from yklibpy.common.counterx import Counterx

T = TypeVar("T")


class ValueCounterResult(Generic[T]):
    STATE_ANY_VALUE = 8
    STATE_COUNTER = 4
    STATE_RESULT_VALUE = 2
    STATE_NONE = 0
    STATE_RESULT_AUTH_OK = 1
    STATE_RESULT_AUTH_NG = 0
    STATE_ANY_NONE_NONE = STATE_ANY_VALUE
    STATE_ANY_NONE_RESULT = STATE_ANY_VALUE | STATE_RESULT_VALUE
    STATE_ANY_NONE_RESULT_AUTH_OK = (
        STATE_ANY_VALUE | STATE_RESULT_VALUE | STATE_RESULT_AUTH_OK
    )
    STATE_ANY_NONE_RESULT_AUTH_NG = (
        STATE_ANY_VALUE | STATE_RESULT_VALUE | STATE_RESULT_AUTH_NG
    )

    STATE_ANY_COUNTER_NONE = STATE_ANY_VALUE | STATE_COUNTER
    STATE_ANY_COUNTER_RESULT = STATE_ANY_VALUE | STATE_COUNTER | STATE_RESULT_VALUE

    def __init__(
        self, value: T, counter: Counterx | None, result: Result | None
    ) -> None:
        self.value = value
        self.counter = counter
        self.result = result
        if self.counter is None:
            if self.result is None:
                self.state = self.STATE_ANY_NONE_NONE
            else:
                if self.result.get_auth() == Result.AUTH_NG:
                    self.state = self.STATE_ANY_NONE_RESULT_AUTH_NG
                else:
                    self.state = self.STATE_ANY_NONE_RESULT_AUTH_OK
        else:
            if self.result is None:
                self.state = self.STATE_ANY_COUNTER_NONE
            else:
                self.state = self.STATE_ANY_COUNTER_RESULT

    def get_state(self) -> int:
        return self.state

    def get_value(self) -> T:
        return self.value

    def get_counter(self) -> Counterx | None:
        return self.counter

    def get_result(self) -> Result | None:
        return self.result

    def __str__(self) -> str:
        return f"ValueCounterResult(value={self.value}, counter={self.counter})"

    def __repr__(self) -> str:
        return self.__str__()
