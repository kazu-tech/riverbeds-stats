"""teams.one から全年度の打者・投手成績を集めて data.json を更新する。

成績が前回と同じなら data.json は書き換えない（無駄なコミットを防ぐ）。
取得に失敗したり中身が空だったりした場合は、既存の data.json を残したままエラー終了する。
"""
import json
import os
import re
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests
from bs4 import BeautifulSoup

TEAM = os.environ.get("TEAM", "riverbeds")
BASE = f"https://teams.one/teams/{TEAM}/stats/"
OUT = Path(__file__).resolve().parent / "data.json"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0 Safari/537.36",
    "Accept-Language": "ja,en;q=0.8",
}
session = requests.Session()
session.headers.update(HEADERS)


def get(url: str) -> BeautifulSoup:
    for attempt in range(3):
        try:
            r = session.get(url, timeout=30)
            r.raise_for_status()
            r.encoding = "utf-8"
            return BeautifulSoup(r.text, "html.parser")
        except requests.RequestException as e:
            if attempt == 2:
                raise
            print(f"retry {url}: {e}", file=sys.stderr)
            time.sleep(5)


def text(cell) -> str:
    return re.sub(r"\s+", " ", cell.get_text()).strip()


def table(soup: BeautifulSoup):
    t = soup.find("table")
    if t is None:
        return [], []
    rows = [[text(c) for c in tr.find_all(["th", "td"])] for tr in t.find_all("tr")]
    rows = [r for r in rows if len(r) > 1]
    if not rows:
        return [], []
    return rows[0], rows[1:]


def main() -> int:
    first = get(BASE + "batters_table")
    sel = first.find("select", attrs={"name": "search_result[game_date]"})
    years = [o.get("value") for o in sel.find_all("option")] if sel else []
    years = [y for y in years if y and re.fullmatch(r"\d{4}", y)]
    if not years:
        print("年度が見つかりません", file=sys.stderr)
        return 1

    title = first.title.get_text() if first.title else TEAM
    data = {
        "v": 1,
        "team": TEAM,
        "teamName": title.split("｜")[0].strip(),
        "bat": {"head": [], "years": {}},
        "pit": {"head": [], "years": {}},
    }
    for key, page in (("bat", "batters"), ("pit", "pitchers")):
        for y in years:
            head, rows = table(get(f"{BASE}{page}_table?search_result%5Bgame_date%5D={y}"))
            if head:
                data[key]["head"] = head
            data[key]["years"][y] = rows
            time.sleep(1)  # サイトに負荷をかけない

    for key in ("bat", "pit"):
        if "背番号" not in data[key]["head"]:
            print(f"{key}: 表の列が読めませんでした {data[key]['head']}", file=sys.stderr)
            return 1
    total = sum(len(r) for k in ("bat", "pit") for r in data[k]["years"].values())
    if total == 0:
        print("成績が0件でした。書き換えずに終了します", file=sys.stderr)
        return 1

    if OUT.exists():
        old = json.loads(OUT.read_text(encoding="utf-8"))
        if old.get("bat") == data["bat"] and old.get("pit") == data["pit"]:
            print("変更なし")
            return 0

    jst = timezone(timedelta(hours=9))
    data["fetched"] = datetime.now(jst).strftime("%Y-%m-%d %H:%M")
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"更新しました: {years} / {total}件")
    return 0


if __name__ == "__main__":
    sys.exit(main())
