"""Zillow API 示例（Zillow API in Python）。

  python main.py search "Austin, TX" --out homes.csv # 按城市搜房源 / search homes
  python main.py home "<房源链接>" --out home.json   # 房源详情 / home detail
  python main.py zip 78701 --out zip.csv             # 按邮编搜 / ZIP search
  python main.py agents TX --out agents.csv          # 经纪人 / agents
"""
import argparse

from everyinfra import fetch, report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="按城市搜房源 / search homes by city")
    s.add_argument("keyword")
    h = sub.add_parser("home", help="房源详情 / one home")
    h.add_argument("url")
    z = sub.add_parser("zip", help="按邮编搜房源 / search homes by ZIP code")
    z.add_argument("zip")
    ag = sub.add_parser("agents", help="某个州的经纪人 / agents in a state")
    ag.add_argument("keyword")
    for x in (s, h, z, ag):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "search":
        rows, charged = fetch("search", {"keyword": a.keyword})
    elif a.cmd == "home":
        rows, charged = fetch("property_detail", {"url": a.url})
    elif a.cmd == "zip":
        rows, charged = fetch("zip_search", {"zip": a.zip})
    else:
        rows, charged = fetch("agents", {"keyword": a.keyword})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
