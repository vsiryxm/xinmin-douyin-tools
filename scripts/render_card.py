#!/usr/bin/env python3
"""数据分享卡：CARD.json → 1080×1440 PNG（三种版式）。

    python3 render_card.py CARD.json OUT.png --style lab|receipt|cover

CARD.json：
{
  "name": "星明AI",            // 卡上署名
  "date": "2026.12.06",        // 可省略，默认今天
  "persona": "一句话主题/诊断", // 必填
  "rows": [["项目", "结果", "提示"], ...],   // 表格行，可省略
  "bars": [0-24 个数值],                    // 序列图，可省略
  "bars_label": "图表标题",
  "contrasts": ["要点1", "要点2", ...],     // 要点列表，可省略
  "note": "收尾金句",                        // 必填
  "footer": "自定义脚注"                     // 可省略
}

需要 python 版 playwright（pip install playwright && playwright install chromium）。
卡上只放汇总数字和 agent 写的句子，不放原始明细。
"""
import argparse, html, json, os, tempfile, datetime as dt

E = html.escape

BG, PANEL, FG, DIM, ACC, WARN, LINE = "#0B0B10", "#1E1E23", "#F8FAFC", "#94A3B8", "#3B82F6", "#EF4444", "#1E293B"
FONT = '"Fira Code","SF Mono",Menlo,"PingFang SC",monospace'
FOOT_DEFAULT = "数据：抖音开放CLI读取本人授权账号 · xinmin-douyin-tools · 星明AI"


def load(path):
    c = json.load(open(path, encoding="utf-8"))
    c.setdefault("date", dt.date.today().strftime("%Y.%m.%d"))
    c.setdefault("rows", [])
    c.setdefault("bars", [])
    c.setdefault("bars_label", "")
    c.setdefault("contrasts", [])
    c.setdefault("footer", FOOT_DEFAULT)
    return c


def bars(v, color, bg, h=150):
    m = max(v) or 1
    cells = "".join(
        f'<div style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center">'
        f'<div style="width:72%;height:{max(x / m * h, 2):.0f}px;background:{color if x == m else bg};border-radius:2px 2px 0 0;'
        f'{"box-shadow:0 0 12px " + color + "88;" if x == m else ""}"></div></div>' for x in v)
    n = len(v)
    ticks = "".join(f'<div style="flex:1;text-align:center">{i if n == 24 and i % 6 == 0 else ""}</div>' for i in range(n))
    return (f'<div style="display:flex;height:{h}px;gap:2px">{cells}</div>'
            f'<div style="display:flex;font-size:18px;opacity:.6;margin-top:6px">{ticks}</div>')


def lab(c):
    trs = "".join(f'<tr><td>{E(a)}</td><td class="v">{E(b)}</td><td class="f">{E(x)}</td></tr>' for a, b, x in [r + [""] * (3 - len(r)) for r in c["rows"]])
    lis = "".join(f'<li>{E(x)}</li>' for x in c["contrasts"])
    chart = f'<div class="sec">{E(c["bars_label"])}</div>{bars(c["bars"], ACC, "#243044")}' if c["bars"] else ""
    return f"""<div class="lab">
<div class="hd"><div><div class="t">算法体检面板</div><div class="st">ALGORITHM CHECK-UP · HUD REPORT</div></div>
<div class="meta">受检者 {E(c['name'])}<br>报告日期 {c['date']}</div></div>
<div class="dx"><span>诊断</span>{E(c['persona'])}</div>
<table><tr><th>检验项目</th><th>结果</th><th>提示</th></tr>{trs}</table>
{chart}
<div class="sec">临床所见</div><ol>{lis}</ol>
<div class="note">医嘱：{E(c['note'])}</div>
<div class="stamp">算法<br>已确诊</div>
<div class="ft">{E(c['footer'])}</div></div>
<style>
body{{margin:0;background:{BG}}}
.lab{{width:1080px;height:1440px;box-sizing:border-box;padding:70px 76px;background:{BG};color:{FG};font-family:{FONT};position:relative;
 border:1px solid {LINE};background-image:repeating-linear-gradient(0deg,rgba(59,130,246,.05) 0 1px,transparent 1px 5px)}}
.hd{{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:1px solid {ACC};padding-bottom:22px;box-shadow:0 1px 12px rgba(59,130,246,.35)}}
.t{{font-size:60px;font-weight:800;letter-spacing:4px;text-shadow:0 0 24px rgba(59,130,246,.55)}} .st{{font-size:20px;letter-spacing:6px;color:{ACC};opacity:.9;margin-top:6px}}
.meta{{font-size:24px;text-align:right;line-height:1.6;color:{DIM}}}
.dx{{margin:34px 0 26px;font-size:38px;font-weight:700;line-height:1.4}} .dx span{{display:inline-block;background:{ACC};color:#000;font-size:24px;padding:4px 14px;margin-right:16px;vertical-align:6px;border-radius:3px;box-shadow:0 0 18px rgba(59,130,246,.5)}}
table{{width:100%;border-collapse:collapse;font-size:28px}} th{{text-align:left;font-size:22px;color:{DIM};font-weight:500;border-bottom:1px solid {LINE};padding:8px 0}}
td{{padding:13px 0;border-bottom:1px dashed {LINE}}} td.v{{font-weight:700;color:{FG}}} td.f{{color:{WARN};font-weight:600}}
.sec{{font-size:24px;font-weight:700;margin:30px 0 14px;letter-spacing:2px;color:{ACC}}}
ol{{margin:0;padding-left:34px;font-size:28px;line-height:1.62}}
.note{{margin-top:26px;font-size:32px;font-weight:700;border-left:8px solid {ACC};padding-left:18px}}
.stamp{{position:absolute;right:66px;top:1146px;width:150px;height:150px;border:2px solid rgba(59,130,246,.85);border-radius:50%;color:rgba(59,130,246,.95);font-size:30px;font-weight:900;display:flex;align-items:center;justify-content:center;text-align:center;line-height:1.2;transform:rotate(-14deg);box-shadow:0 0 26px rgba(59,130,246,.45),inset 0 0 18px rgba(59,130,246,.25)}}
.ft{{position:absolute;left:76px;right:76px;bottom:44px;font-size:17px;color:{DIM}}}
</style>"""


def receipt(c):
    rows = "".join(f'<div class="row"><span>{E(a)}</span><span>{E(b)}</span></div>' for a, b, *_ in [r + [""] * (3 - len(r)) for r in c["rows"]])
    lis = "".join(f'<div class="c">> {E(x)}</div>' for x in c["contrasts"])
    return f"""<div class="wrap"><div class="rc">
<div class="dots"><i></i><i></i><i></i></div>
<div class="c1">算 法 便 利 店</div><div class="c2">本店只收你的时间</div>
<div class="dash"></div>
<div class="row"><span>顾客</span><span>{E(c['name'])}</span></div>
<div class="row"><span>日期</span><span>{c['date']}</span></div>
<div class="dash"></div><div class="h">// 明细</div>{rows}
<div class="dash"></div><div class="h">// 备注</div>{lis}
<div class="dash"></div><div class="who">{E(c['persona'])}</div>
<div class="nt">{E(c['note'])}</div>
<div class="bar"></div><div class="ft">{E(c['footer'])}</div>
</div></div>
<style>
body{{margin:0}}
.wrap{{width:1080px;height:1440px;background:{BG};display:flex;justify-content:center;align-items:center}}
.rc{{width:760px;height:1390px;box-sizing:border-box;background:{PANEL};border:1px solid {LINE};padding:40px 56px;font-family:{FONT};color:{FG};font-size:26px;position:relative;box-shadow:0 0 60px rgba(59,130,246,.18);
 -webkit-mask: radial-gradient(circle 12px at 50% 0,#0000 98%,#000) 50% 0/32px 100% repeat-x, linear-gradient(#000,#000);}}
.dots{{display:flex;gap:10px;justify-content:center;margin-bottom:18px}} .dots i{{width:14px;height:14px;border-radius:50%;background:{LINE};border:1px solid {DIM}}}
.c1{{text-align:center;font-size:44px;font-weight:800;letter-spacing:4px;text-shadow:0 0 20px rgba(59,130,246,.5)}} .c2{{text-align:center;color:{DIM};margin-top:6px;font-size:22px}}
.dash{{border-top:1px dashed {LINE};margin:15px 0}} .row{{display:flex;justify-content:space-between;line-height:1.7}} .b{{font-weight:800;font-size:32px;color:{ACC}}}
.h{{font-weight:800;margin-bottom:6px;color:{ACC}}} .c{{font-size:23px;line-height:1.55;margin:2px 0}}
.who{{font-size:30px;font-weight:800;text-align:center;line-height:1.4;color:{ACC}}} .nt{{text-align:center;margin-top:10px;font-size:24px;color:{DIM}}}
.bar{{height:56px;margin:18px 40px 8px;background:repeating-linear-gradient(90deg,{ACC} 0 3px,transparent 3px 6px,{FG} 6px 7px,transparent 7px 11px,{ACC} 11px 15px,transparent 15px 17px);opacity:.85}}
.ft{{font-size:14px;color:{DIM};text-align:center;line-height:1.4}}
</style>"""


def cover(c):
    lines = "".join(f'<div class="ln"><b>{i + 1:02d}</b>{E(x)}</div>' for i, x in enumerate(c["contrasts"]))
    chart = f'<div class="chart"><div class="cl">{E(c["bars_label"])}</div>{bars(c["bars"], ACC, "rgba(59,130,246,.25)", 120)}</div>' if c["bars"] else ""
    return f"""<div class="cv">
<div class="mast">DATA<span>算法数据特刊</span></div>
<div class="iss">{c['date']} · 封面人物 {E(c['name'])}</div>
<div class="who">{E(c['persona']).replace('，', '，<br>')}</div>
<div class="lines">{lines}</div>
{chart}
<div class="nt">「{E(c['note'])}」</div>
<div class="ft">{E(c['footer'])}</div></div>
<style>
body{{margin:0}}
.cv{{width:1080px;height:1440px;box-sizing:border-box;padding:64px 70px;background:radial-gradient(1200px 600px at 85% -10%,rgba(59,130,246,.28),transparent 60%),linear-gradient(160deg,{BG} 0%,#12121C 60%,#171226 100%);color:{FG};font-family:{FONT};position:relative;overflow:hidden;border:1px solid {LINE}}}
.mast{{font-family:{FONT};font-size:150px;font-weight:900;letter-spacing:-4px;line-height:1;color:{ACC};text-shadow:0 0 40px rgba(59,130,246,.6)}} .mast span{{display:block;font-family:{FONT};font-size:30px;letter-spacing:14px;color:{FG};margin-top:12px;font-weight:600}}
.iss{{font-size:22px;color:{DIM};margin-top:18px;letter-spacing:2px}}
.who{{font-family:{FONT};font-size:52px;font-weight:900;line-height:1.25;margin:44px 0 26px;max-width:900px}}
.ln{{font-size:29px;line-height:1.5;margin:10px 0;display:flex;gap:18px}} .ln b{{color:{ACC};font-family:{FONT};min-width:44px}}
.chart{{margin-top:26px}} .cl{{font-size:20px;color:{DIM};margin-bottom:10px}}
.nt{{font-family:{FONT};font-size:40px;font-weight:900;margin-top:26px}}
.ft{{position:absolute;left:70px;right:70px;bottom:38px;font-size:16px;color:{DIM}}}
</style>"""


STYLES = {"lab": lab, "receipt": receipt, "cover": cover}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("card"); ap.add_argument("out")
    ap.add_argument("--style", default="lab", choices=list(STYLES))
    a = ap.parse_args()
    c = load(a.card)
    page = f'<!doctype html><meta charset="utf-8">{STYLES[a.style](c)}'
    from playwright.sync_api import sync_playwright
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(page); tmp = f.name
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1440})
        pg.goto("file://" + tmp); pg.wait_for_timeout(300)
        pg.screenshot(path=a.out); b.close()
    os.unlink(tmp)
    print(a.out)


if __name__ == "__main__":
    main()
