#!/usr/bin/env python3
"""Проверка ADR в docs/adr: заголовок, статус и обязательные секции.

Использование: python scripts/adr_lint.py docs/adr/
Код возврата: 0 - ошибок нет, 1 - есть ошибки, 2 - неверный вызов.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

STATUSES = {"proposed", "accepted", "rejected", "superseded"}
REQUIRED_SECTIONS = ["Контекст", "Варианты", "Решение", "Последствия"]
H1_RE = re.compile(r"^#\s+ADR-(?:\d{2}|0N)\.\s+\S")
STATUS_RE = re.compile(r"^Статус:\s*`([^`]+)`")
H2_RE = re.compile(r"^##\s+(.+?)\s*$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")


def check(path: Path) -> list[str]:
    errors: list[str] = []
    lines = path.read_text(encoding="utf-8").splitlines()
    if not any(H1_RE.match(x) for x in lines):
        errors.append(f"{path}: нет заголовка вида «# ADR-NN. Название»")
    status = None
    sections: list[str] = []
    in_fence = False
    for raw in lines:
        if FENCE_RE.match(raw):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = STATUS_RE.match(raw)
        if m and status is None:
            status = m.group(1).strip()
        h = H2_RE.match(raw)
        if h:
            sections.append(h.group(1))
    if status is None:
        errors.append(f"{path}: нет строки «Статус: `значение`»")
    elif status not in STATUSES:
        errors.append(f"{path}: недопустимый статус «{status}» (допустимо: {', '.join(sorted(STATUSES))})")
    elif status == "superseded" and not any(x.startswith("Заменён на:") for x in lines):
        errors.append(f"{path}: для superseded нужна строка «Заменён на: ADR-NN»")
    for name in REQUIRED_SECTIONS:
        if name not in sections:
            errors.append(f"{path}: нет обязательной секции «## {name}»")
    return errors


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Использование: adr_lint.py <каталог ADR>", file=sys.stderr)
        return 2
    directory = Path(argv[1])
    if not directory.is_dir():
        print(f"Каталог не найден: {directory}", file=sys.stderr)
        return 2
    files = sorted(directory.glob("ADR-*.md"))
    if not files:
        print(f"ERROR   {directory}: не найдено ни одного ADR")
        return 1
    errors = [e for f in files for e in check(f)]
    for e in errors:
        print(f"ERROR   {e}")
    print(f"adr_lint: файлов {len(files)}, ошибок {len(errors)}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
