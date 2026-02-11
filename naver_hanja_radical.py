#!/usr/bin/env python3
"""Naver Hanja 사전에서 부수(type=radical) 검색 결과를 최대 2개까지 조회하는 도구."""

from __future__ import annotations

import argparse
import re
import sys
import urllib.parse
import urllib.request
from html import unescape
from typing import List

SEARCH_URL = "https://hanja.dict.naver.com/search"
HANJA_PATTERN = re.compile(r"[\u3400-\u4DBF\u4E00-\u9FFF\uF900-\uFAFF]")


def fetch_radical_page(query: str, timeout: int = 10) -> str:
    """type=radical 조건으로 네이버 한자사전 검색 페이지 HTML을 가져온다."""
    params = urllib.parse.urlencode({"query": query, "type": "radical"})
    url = f"{SEARCH_URL}?{params}"

    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": (
                "Mozilla/5.0 (X11; Linux x86_64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0.0.0 Safari/537.36"
            )
        },
    )

    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read().decode("utf-8", errors="replace")


def parse_hanja_list(html: str) -> List[str]:
    """검색 HTML에서 한자 1글자 목록을 중복 없이 추출한다."""
    html = unescape(html)

    # 링크 텍스트로 한자가 들어오는 경우가 가장 많아 anchor 태그 내부부터 우선 추출한다.
    anchor_texts = re.findall(r"<a[^>]*>(.*?)</a>", html, flags=re.IGNORECASE | re.DOTALL)

    found: List[str] = []
    seen = set()

    for text in anchor_texts:
        # 태그 중첩 제거
        cleaned = re.sub(r"<[^>]+>", "", text).strip()
        matches = HANJA_PATTERN.findall(cleaned)

        if len(cleaned) == 1 and matches:
            ch = cleaned
            if ch not in seen:
                seen.add(ch)
                found.append(ch)
            continue

        for ch in matches:
            if ch not in seen:
                seen.add(ch)
                found.append(ch)

    return found


def search_hanja_by_radical(query: str, limit: int = 2) -> List[str]:
    html = fetch_radical_page(query=query)
    hanja = parse_hanja_list(html)
    return hanja[:limit]


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Naver 한자사전 type=radical 검색 결과를 최대 2개까지 조회합니다."
    )
    parser.add_argument("query", nargs="?", help="조회할 한자(예: 水)")
    parser.add_argument("--limit", type=int, default=2, help="출력 개수(기본값: 2)")

    args = parser.parse_args()
    query = args.query or input("조회할 한자를 입력하세요: ").strip()

    if not query:
        print("입력값이 비어 있습니다.", file=sys.stderr)
        return 1

    if args.limit < 1:
        print("--limit 값은 1 이상이어야 합니다.", file=sys.stderr)
        return 1

    try:
        result = search_hanja_by_radical(query=query, limit=args.limit)
    except Exception as exc:  # 네트워크 환경에 따라 실패할 수 있어 사용자에게 원인 전달
        print(f"조회 실패: {exc}", file=sys.stderr)
        return 2

    if not result:
        print("조회 결과가 없습니다.")
        return 0

    print(f"입력 한자: {query}")
    print(f"type=radical 조회 결과 (최대 {args.limit}개):")
    for index, ch in enumerate(result, start=1):
        print(f"{index}. {ch}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
