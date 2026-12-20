from dataclasses import dataclass, field
from typing import Generic, TypeVar

Key = TypeVar("Key")
Value = TypeVar("Value")

@dataclass
class Cache(Generic[Key, Value]):
    c: dict[Key, Value] = field(default_factory=dict, init=False)

    def set(self, key: Key, value: Value) -> None:
        self.c[key] = value

    def get(self, key: Key, default: Value | None = None) -> Value | None:
        if key in self.c:
            return self.c[key]
        return default

    def keys(self) -> list[Key]:
        return list(self.c.keys())

    def values(self) -> list[Value]:
        return list(self.c.values())
