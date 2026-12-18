"""Calculation history management."""

from dataclasses import dataclass
from datetime import datetime
from typing import List, Tuple


@dataclass(frozen=True)
class HistoryEntry:
    expression: str
    result: str
    timestamp: datetime = datetime.now()


class HistoryManager:
    """Stores and retrieves recent calculation history."""

    def __init__(self, max_items: int = 50) -> None:
        self._max_items: int = max_items
        self._entries: List[HistoryEntry] = []

    def add(self, expression: str, result: str) -> HistoryEntry:
        entry = HistoryEntry(expression=expression, result=result, timestamp=datetime.now())
        self._entries.append(entry)
        if len(self._entries) > self._max_items:
            self._entries.pop(0)
        return entry

    def get_all(self) -> List[HistoryEntry]:
        return list(reversed(self._entries))

    def clear(self) -> None:
        self._entries.clear()

    def __len__(self) -> int:
        return len(self._entries)
