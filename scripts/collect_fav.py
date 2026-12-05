#!/usr/bin/env python3
"""收藏盘点：拉当前账号的收藏作品，输出 JSON＋轻量摘要（CLI 1.0.12 可用命令）。

    python3 collect_fav.py OUT.json [--count 50]

产出：OUT.json（原始数据+摘要）。收藏是隐私数据，只放本机，不要贴进对外内容。
"""
import json, sys, datetime as dt
from cli_util import call


def main():
    args = sys.argv[1:]
    out = args[0] if args and not args[0].startswith("--") else "favorites.json"
    n = int(args[args.index("--count") + 1]) if "--count" in args else 50
    d = call("user", "favorites", "--count", str(min(n, 100)))
    items = d.get("favorite_video_list") or d.get("AwemeList") or d.get("items") or []
    rows = []
    for it in items:
        info = it.get("ItemInfo", it)
        b = info.get("BaseInfo", {})
        st = info.get("StatisticsInfo", {})
        rows.append({
            "标题": (b.get("ItemTitle") or b.get("Desc") or "").strip().replace("\n", " ")[:60],
            "作者": ((info.get("AuthorInfo") or {}).get("Nickname")) or b.get("AuthorNickname") or "",
            "点赞": st.get("DiggCountI64"), "收藏时间戳": b.get("CreateTime"),
            "链接": (info.get("ShareInfo") or {}).get("Url"),
        })
    res = {
        "collected_at": int(dt.datetime.now().timestamp()),
        "count": len(rows), "items": rows, "raw_keys": list(d.keys()),
        "note": "收藏为本人授权数据，仅本机使用；CLI 1.0.12 user 仅开放 favorites",
    }
    json.dump(res, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps({"count": len(rows), "sample": rows[:5], "raw_keys": res["raw_keys"]}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
