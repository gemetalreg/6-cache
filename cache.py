from dataclasses import dataclass
from typing import Generic, TypeVar

Key = TypeVar("Key")
Value = TypeVar("Value")

@dataclass
class Cache(Generic[Key, Value]):
    c: dict[Key, Value]

    def set(self, key: Key, value: Value):
        self.c[key] = value

    def get(self, key: Key, default = None) -> Value | None:
        if key in self.c:
            return self.c[key]
        return default

    def keys(self) -> list[Key]:
        return list(self.c.keys())

    def values(self) -> list[Value]:
        return list(self.c.values())
