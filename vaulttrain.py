"""Exam text is kept for the exam and refused to the trainer."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['holdoutvault']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import holdoutvault

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, train):
    vault = holdoutvault.Vault()
    vault.seal("exam", "March")
    try:
        text = vault.read_for_training("exam") if train else vault.exam("exam")
    except PermissionError as exc:
        return _refuse(str(exc))
    return _keep(directory, text)
