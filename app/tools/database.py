from dataclasses import dataclass, field


@dataclass
class InMemoryDatabase:
    """A tiny fake database used for demos and tests."""

    rows: dict[str, dict] = field(default_factory=dict)

    def upsert(self, key: str, value: dict) -> None:
        self.rows[key] = value

    def get(self, key: str) -> dict | None:
        return self.rows.get(key)

    def all(self) -> list[dict]:
        return list(self.rows.values())
