# 数据卡渲染（CLI 1.0.12 可用）

用户说「出一张分享卡」「把数据做成卡片」时用。把任意已有的汇总数据渲染成深色 HUD 风分享卡。

1. 准备 `CARD.json`（schema 见 `$SKILL_DIR/scripts/render_card.py` 文件头）：
   - `persona`（主题句）和 `note`（金句）必填，由你按数据写
   - `rows` 表格行、`bars` 序列图、`contrasts` 要点，有什么填什么，都可省略
   - 数据来源随意：作品复盘的 summary、收藏盘点结果，或用户口述的数字
2. 渲染：`python3 $SKILL_DIR/scripts/render_card.py CARD.json OUT.png --style lab|receipt|cover`
   - `lab`：体检面板（数据多、有表格时用）
   - `receipt`：小票（清单式、轻量时用）
   - `cover`：数据海报（一个大数字+要点，发抖音封面时用）
3. 依赖：`pip install playwright && playwright install chromium`（仅此脚本需要）。

## 口径

- 卡上只放汇总数字和你写的句子，不放原始明细（观看记录、收藏列表等隐私）。
- 数字从哪来的口径写进 `footer`（默认「数据：抖音开放CLI读取本人授权账号」，换了数据源记得改）。
