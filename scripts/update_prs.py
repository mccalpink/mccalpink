#!/usr/bin/env python3
"""Обновляет блок «Recently merged» в README профиля.

Ищет через GitHub Search API влитые PR автора в чужие публичные репозитории,
берёт последние по дате слияния и переписывает строки между маркерами
``<!-- PRS:START -->`` и ``<!-- PRS:END -->``.

Только stdlib. Токен берётся из ``GITHUB_TOKEN`` (в Actions — встроенный).
Коммит делает workflow, и только если файл изменился.

Запуск:
    python scripts/update_prs.py              # переписать README.md
    python scripts/update_prs.py --dry-run    # напечатать блок, файл не трогать
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path

AUTHOR = "mccalpink"
LIMIT = 8
SEARCH_PAGE_SIZE = 100
README = Path(__file__).resolve().parent.parent / "README.md"
START = "<!-- PRS:START -->"
END = "<!-- PRS:END -->"
API = "https://api.github.com/search/issues"
MONTHS = ("Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")
MD_SPECIAL = re.compile(r"([\\`*_\[\]<>|#])")
CC_PREFIX = re.compile(r"^[a-z]+(\([^)]*\))?!?:\s*")  # fix(core): / feat: …


def fetch_merged(token: str | None) -> list[dict]:
    """Возвращает влитые PR автора в чужие публичные репо, новые сверху."""
    query = f"is:pr author:{AUTHOR} is:merged is:public -user:{AUTHOR}"
    params = urllib.parse.urlencode(
        {"q": query, "sort": "updated", "order": "desc", "per_page": SEARCH_PAGE_SIZE}
    )
    req = urllib.request.Request(f"{API}?{params}")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        items = json.load(resp)["items"]
    merged = [i for i in items if (i.get("pull_request") or {}).get("merged_at")]
    merged.sort(key=lambda i: i["pull_request"]["merged_at"], reverse=True)
    return merged[:LIMIT]


def clean_title(title: str) -> str:
    """Убирает префикс conventional commits и экранирует markdown."""
    title = CC_PREFIX.sub("", title.strip())
    return MD_SPECIAL.sub(r"\\\1", title)


def format_row(item: dict) -> str:
    """Одна строка таблицы: проект | заголовок PR | дата слияния."""
    repo = item["repository_url"].removeprefix("https://api.github.com/repos/")
    name = repo.split("/", 1)[1]
    merged = datetime.fromisoformat(item["pull_request"]["merged_at"].replace("Z", "+00:00"))
    date = f"{merged.day} {MONTHS[merged.month - 1]}"
    return (f"| [**{name}**](https://github.com/{repo}) "
            f"| [{clean_title(item['title'])}]({item['html_url']}) | {date} |")


def render_block(items: list[dict]) -> str:
    """Собирает содержимое между маркерами вместе с самими маркерами."""
    if not items:
        return "\n".join([START, "_Nothing yet._", END])
    rows = ["| Project | Pull request | Merged |", "|---|---|--:|", *map(format_row, items)]
    return "\n".join([START, *rows, END])


def replace_block(text: str, block: str) -> str:
    """Подменяет блок между маркерами; без маркеров — ошибка, а не тихая порча файла."""
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if not pattern.search(text):
        raise SystemExit(f"Markers {START} / {END} not found in {README}")
    return pattern.sub(lambda _: block, text, count=1)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dry-run", action="store_true", help="print the block, do not write")
    args = parser.parse_args()

    block = render_block(fetch_merged(os.environ.get("GITHUB_TOKEN")))
    old = README.read_text(encoding="utf-8")
    new = replace_block(old, block)

    if args.dry_run:
        print(block)
        print(f"\n[dry-run] README would {'change' if new != old else 'stay the same'}", file=sys.stderr)
        return 0
    if new != old:
        README.write_text(new, encoding="utf-8")
        print("README.md updated")
    else:
        print("No changes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
