#!/usr/bin/env python3
"""视频拆解（CLI 1.0.12）：抖音链接/分享口令/作品ID → 完整文稿 JSON，给 agent 写拆解用。

    python3 breakdown.py '<链接或分享文案或ID>'

输出 JSON 到 stdout：id、url、transcript。只读。评论接口已下线，不提供评论数据。
"""
import json, re, sys, urllib.request
from cli_util import call


def resolve(s):
    s = s.strip()
    if re.fullmatch(r"\d{15,20}", s):
        return s
    m = re.search(r"https?://[^\s，。]+", s)
    url = m.group(0) if m else s
    for pat in (r"/(?:video|note|share/video|share/note)/(\d{15,20})", r"modal_id=(\d{15,20})", r"item_ids?=(\d{15,20})"):
        if (mm := re.search(pat, url)):
            return mm.group(1)
    # v.douyin.com 短链：只取跳转地址，不下载页面
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})

    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a, **k):
            return None

    opener = urllib.request.build_opener(NoRedirect)
    try:
        opener.open(req, timeout=15)
    except urllib.error.HTTPError as e:
        loc = e.headers.get("Location", "")
        for pat in (r"/(?:video|note)/(\d{15,20})", r"modal_id=(\d{15,20})"):
            if (mm := re.search(pat, loc)):
                return mm.group(1)
    raise SystemExit(f"认不出作品ID：{s[:80]}")


def main():
    vid = resolve(sys.argv[1])
    try:
        text = call("video", "text", "--video-id", vid).get("high_quality_text", "") or ""
    except RuntimeError as e:  # 抖音只给部分视频生成文稿
        raise SystemExit(f"拉文稿失败：{e}")
    print(json.dumps({
        "id": vid,
        "transcript": text if text.strip() else None,
        "note": "" if text.strip() else "这条没有文稿（抖音只给部分视频生成），拆解只能靠标题和简介",
    }, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
