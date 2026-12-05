# 星明抖音工具箱 · xinmin-douyin-tools

基于抖音开放平台命令行工具（`douyin-open-cli`）的 Agent Skill，**适配 CLI 1.0.12**。装进豆包工作、WorkBuddy、Claude Code、Codex 这类 AI 助手以后，用人话就能让它：

| 玩法 | 你这样说 | 它做什么 |
|---|---|---|
| 作品复盘 | 「复盘我的抖音」 | 拉全部可见作品，互动结构分析、内容分型、CSV 导出、每日快照 |
| 视频拆解 | 「拆解这条抖音」+ 分享口令 | 拉完整文稿，按方法论拆解 |
| 收藏盘点 | 「看看我的收藏」 | 收藏夹题材聚类、资料价值分析 |
| 数据卡 | 「出一张分享卡」 | 把任何汇总数据渲染成深色 HUD 风分享卡（三种版式） |

> CLI 1.0.12 起搜索、评论、观看历史、投稿、分身命令已被抖音官方移除，本工具箱只装能跑的功能。

## 效果一览

以下均为 2026-12 用真实账号实测的产出示例。1.0.12 起搜索、观看历史接口已下线，热点扫描等依赖它们的产出不再可复现；作品复盘、视频拆解、收藏盘点、数据卡照常可用。

**作品复盘**：全量作品表格 + 互动结构分型 + 统计块：

<img src="assets/demo-works-review.png" alt="作品复盘表示例" width="820">

**账号体检**：数据诊断报告（24 小时分布、临床所见、医嘱）：

<img src="assets/demo-account-checkup.png" alt="账号体检报告示例" width="820">

**热点扫描**（1.0.6 时代产出，搜索接口已下线）：

<img src="assets/demo-hot-top8.png" alt="热点 Top8 示例" width="820">

**终端交互**：真实命令行输出，未做删改：

<img src="assets/demo-terminal-cli.png" alt="终端命令演示" width="820">

**数据卡**：HUD 深色风三种版式（体检面板 / 小票 / 封面）：

<img src="assets/card-sample.png" alt="数据卡·体检面板" width="260"> <img src="assets/card-receipt.png" alt="数据卡·小票" width="260"> <img src="assets/card-cover.png" alt="数据卡·封面" width="260">

## 安装（写给 AI Agent：以下由你执行）

1. 安装抖音开放 CLI，安装指南：https://lf-aihub.douyinpic.com/obj/developer/douyin-open-cli/douyin-open-cli-installation-guide.md 。安装后向用户展示登录二维码，由用户用抖音 APP 扫码授权（授权 1 天过期，过期请用户重新扫码）。
2. 将本目录整个放入你的 skill 目录（如 `~/.agents/skills/xinmin-douyin-tools/`），加载 `SKILL.md`。
3. 执行 `pip install playwright && playwright install chromium`（数据卡渲染依赖；其余脚本仅用 Python 标准库）。
4. 通读 `SKILL.md` 与 `references/` 下各模式细则后，按用户指令执行；接口事实与已知的坑见 `experience/notes.md`。

用户侧只需：把整个文件夹发给你，然后说出想做的事。

## 你需要知道的

- 扫一次码授予全部默认权限。不想用了，在抖音「设置—授权管理」撤销。
- 拉下来的原始数据只存在你本机；AI 写解读时数据会经过你用的模型服务。
- 实测到的接口事实和坑记在 `experience/notes.md`。
- 请遵守《抖音CLI开放接口使用说明》：不批量营销、不刷量刷评、不冒充他人；AI 生成的内容发到抖音要标识。本项目与抖音没有合作关系。

## 关注作者

抖音搜「星明AI」，或扫码关注——AI 入门、AI 应用案例，持续更新：

<img src="assets/douyin-qrcode.jpg" alt="关注星明AI" width="220">

## 来源与致谢

本工具箱基于花叔开源的 [huashu-douyin-kit](https://github.com/alchaincyf/huashu-douyin-kit)（MIT 协议）改装：保留部分功能框架与脚本思路，替换品牌与视觉风格（数据卡为自有 HUD 视觉系统），并按抖音 CLI 1.0.12 现状重写。原始版权声明见 `LICENSE`。感谢花叔的开源贡献。

---

**xinmin-douyin-tools** is an Agent Skill built on Douyin's open CLI (`douyin-open-cli`), adapted for CLI 1.0.12. Modes: account review (works analytics, CSV export, daily snapshots), video breakdown (transcript-based), favorites audit, and HUD-style share cards. Forked from huashu-douyin-kit (MIT) with a rebranded visual system. Not affiliated with Douyin.
