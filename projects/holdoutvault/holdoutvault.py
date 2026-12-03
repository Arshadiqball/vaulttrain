"""holdoutvault — training cannot read the sealed exam set."""
from __future__ import annotations


class Vault:
    def __init__(self) -> None:
        self._sealed: dict[str, str] = {}

    def seal(self, name: str, text: str) -> None:
        if not name.strip() or not text.strip():
            raise ValueError("name and text required")
        if name in self._sealed:
            raise FileExistsError(name)
        self._sealed[name] = text

    def read_for_training(self, name: str) -> str:
        raise PermissionError("training cannot read the vault")

    def exam(self, name: str) -> str:
        if name not in self._sealed:
            raise KeyError(name)
        return self._sealed[name]
