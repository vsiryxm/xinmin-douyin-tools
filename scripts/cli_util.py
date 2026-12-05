#!/usr/bin/env python3
"""CLI 公共调用（抽自原 collect.py，MIT · 基于花叔 huashu-douyin-kit 改装）。

1.0.12 注意：history/search/comment/upload/publish/avatar 已被官方移除，
本工具箱仅保留 video list/text/parse 与 user favorites 可用。
"""
import json, subprocess

BIN = "douyin-open-cli"


def call(*args):
    p = subprocess.run([BIN, *args], capture_output=True, text=True, timeout=180)
    try:
        d = json.loads(p.stdout)
    except Exception:
        raise RuntimeError(f"{args[:2]} 输出不是 JSON：{p.stdout[:200]} {p.stderr[-200:]}")
    if not d.get("ok"):
        err = d.get("error") or {}
        raise RuntimeError(f"{args[:2]} 失败：{err.get('code')} {str(err.get('message'))[:200]}")
    data = d.get("data") or {}
    # 网关包装 {"err_no":0,"data":{...}} 时业务字段在 data.data
    return data.get("data", data) if isinstance(data.get("data"), dict) else data


def item(it, when=None):
    """把 AwemeList 里的一项压成分析要用的字段。"""
    info = it.get("ItemInfo", it)
    b = info.get("BaseInfo", {})
    st = info.get("StatisticsInfo", {})
    return {
        "id": b.get("Id"), "title": b.get("ItemTitle"), "desc": b.get("Desc") or "",
        "create_time": when, "url": (info.get("ShareInfo") or {}).get("Url"),
        "digg": st.get("DiggCountI64"), "comment": st.get("CommentCountI64"),
        "share": st.get("ShareCountI64"), "collect": st.get("CollectCount"),
    }


def timeline(cmd, list_key, time_key, unit, max_pages=40):
    """按 Cursor→--max-time 串行翻页。unit 是该接口时间单位换算到秒的除数。"""
    out, cur = [], None
    for _ in range(max_pages):
        args = [*cmd, "--count", "30"] + (["--max-time", str(cur)] if cur else [])
        d = call(*args)
        tmap = d.get(time_key) or {}
        for it in d.get(list_key) or []:
            iid = str((it.get("ItemInfo") or {}).get("BaseInfo", {}).get("Id"))
            t = tmap.get(iid)
            out.append(item(it, t / unit if t else None))
        cur = d.get("Cursor")
        if not d.get("HasMore") or not cur:
            break
    return out
