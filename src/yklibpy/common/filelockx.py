from __future__ import annotations

import os
import time

from filelock import FileLock, Timeout

from yklibpy.common.loggerx import Loggerx


class Filelockx:
    @classmethod
    def main(cls) -> int:
        # 使い方
        filelockx = cls()
        slot, lock = filelockx.acquire_slot(max_concurrent=3, lock_dir="./")
        try:
            Loggerx.info(f"slot {slot} で実行中", __name__)
            # do_critical_work()
        finally:
            lock.release()
        return 0

    def __init__(self, name: str = "myapp", lock_dir: str = "./") -> None:
        self.lock_dir = lock_dir
        self.name = name

    def acquire_slot(
        self,
        name: str | None = None,
        max_concurrent: int = 3,
        lock_dir: str | None = None,
        poll_interval: float = 0.5,
        timeout: float | None = None,
    ) -> tuple[int, FileLock]:
        """空いているスロットのロックを取得して (slot_index, lock_object) を返す。

        timeout=None の場合は空くまで待ち続ける。
        """
        target_name = self.name if name is None else name
        target_lock_dir = self.lock_dir if lock_dir is None else lock_dir
        start = time.monotonic()
        while True:
            for i in range(max_concurrent):
                lock_path = os.path.join(target_lock_dir, f"{target_name}.slot{i}.lock")
                lock = FileLock(lock_path)
                try:
                    lock.acquire(timeout=0)  # 即時判定、ブロックしない
                    return i, lock
                except Timeout:
                    continue
            if timeout is not None and time.monotonic() - start > timeout:
                raise TimeoutError("空きスロットがありません")
            time.sleep(poll_interval)
