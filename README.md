# 方鑫宣传片 · fx-promo

把公司介绍、商品照片或软件录屏交给 Codex，让它选镜头、排节奏、做出可修改的宣传片。附 **12 个行业的制作与返修指令**，以及从 28 条 X 帖子整理的 29 个案例。

[安装 Skill](#安装) · [看行业案例](docs/cases.md) · [下载可筛选案例库](https://github.com/Fangx-AI/fx-promo/releases/download/v0.1.0/cases.html) · [方鑫 Skills](https://github.com/Fangx-AI/fangxin-skills) · [微信实战答疑群](https://github.com/Fangx-AI/fangxin-skills#fangxin实战答疑群)

![折光台灯概念动画，展示灯臂抬起、灯头转动与光斑变化](docs/preview.gif)

**试着改一句话**　“灯头转动慢一秒，音乐别动，第 11 秒照常切全景。”

[看原版 MP4](https://github.com/Fangx-AI/fx-promo/releases/download/v0.1.0/lamp.mp4)　｜　[看修改版 MP4](https://github.com/Fangx-AI/fx-promo/releases/download/v0.1.0/lamp-slow.mp4)　｜　[看动画和配乐源码](skills/fx-promo/assets/study.html)

两版都是 16 秒。从第 7.5 秒开始，原版转动 2.5 秒，修改版转动 3.5 秒。两版音轨相同。折光台灯为虚构产品，画面用 Canvas 绘制，配乐由代码合成。

## 安装

已装 Node.js 的用户，在终端运行：

```bash
npx -y skills add Fangx-AI/fx-promo --skill fx-promo -a codex -g
```

也可以[下载独立 Skill 包](https://github.com/Fangx-AI/fx-promo/releases/download/v0.1.0/fx-promo.zip)，把解压后的 `fx-promo` 文件夹放进项目的 `.agents/skills/` 目录。检查 `.agents/skills/fx-promo/SKILL.md` 是否存在，重新打开项目后在 Codex 中输入 `$fx-promo`。

### 先跑一个不需要自备素材的例子

```text
$fx-promo 把自带的 assets/study.html 复制到当前项目里，做一版新的台灯宣传片。
把灯头从第 7.5 秒开始的转动延长 1 秒，第 11 秒照常切全景。
音乐、文字、画幅和总时长不变。请检查依赖，输出预览 HTML 和 MP4，保留原版。
```

### 再换成你的公司

```text
$fx-promo 我们是包装盒工厂，要在展会电视上循环播放 20 秒横版视频。
请检查“素材”目录。先拍出盒盖打开时的手感，再展示一道工序和一次质检。
片尾用我提供的展位号。静音也要看得懂。不要虚构设备或资质。
缺少关键镜头时告诉我用手机怎么补拍。先用现有材料交付 MP4 和可改的剪辑表。
```

## 从哪个行业开始

| 行业 | 先看什么 | 行业 | 先看什么 |
| --- | --- | --- | --- |
| [企业](skills/fx-promo/references/industries/company.md) | 风场里的一次决策 | [制造业](skills/fx-promo/references/industries/factory.md) | 灯具从零件到装箱 |
| [电商](skills/fx-promo/references/industries/commerce.md) | 草图变商品页 | [汽车](skills/fx-promo/references/industries/auto.md) | 连续环绕与车型一致性 |
| [房地产](skills/fx-promo/references/industries/property.md) | 对照户型讲房 | [餐饮](skills/fx-promo/references/industries/food.md) | 冰块、注入、整杯揭晓 |
| [城市文旅](skills/fx-promo/references/industries/city.md) | 地标和食物的形状匹配 | [酒店民宿](skills/fx-promo/references/industries/stay.md) | 同一房型的进门动线 |
| [软件](skills/fx-promo/references/industries/software.md) | 从输入到导出 | [教育](skills/fx-promo/references/industries/course.md) | 让观众跟着做一道题 |
| [个人品牌](skills/fx-promo/references/industries/creator.md) | 原话和作品交替 | [展会活动](skills/fx-promo/references/industries/event.md) | 静音看懂展台与演示 |

[完整案例笔记](docs/cases.md)里区分了作者指令、公开节选和改写建议。26 个案例抽帧检查过，3 个仅核实文字。10 个有提示词原句或片段。部分是概念展示或相邻题材。第三方作品请看原帖，未打包原片、音乐或客户资料。

## 导出与依赖

安装 Skill 只添加指令、示例和脚本。渲染需要下列本机工具。缺素材时先用示意稿确认想法，需要真实场地、商品和功能时请准备相应素材。

| 任务 | 需要准备 |
| --- | --- |
| 看动画预览 | 用浏览器打开 `skills/fx-promo/assets/study.html`，预览无声 |
| 动画导出 | Node.js 18+、playwright-core、Chrome 或 Edge、带 libx264 的 FFmpeg |
| 实拍直切 | Python 3.9+、FFmpeg、ffprobe。脚本默认丢弃原片声音，保留现场声或对白需单独混音 |

克隆项目后可在根目录执行：

```bash
npm install --no-save playwright-core
node skills/fx-promo/scripts/render.cjs skills/fx-promo/assets/study.html demo.mp4
```

[剪辑表格式与导出说明](skills/fx-promo/references/export.md) · [本地检查脚本](tests/check.py)

当前已跑通台灯动画与实拍素材混剪测试。12 个行业提供分镜参考和检查方法，尚未逐一制作商业成片。用生成式工具前请检查素材授权与隐私，仅执行自己信任的代码。

## 遇到问题

安装和脚本故障可到 [Issues](https://github.com/Fangx-AI/fx-promo/issues) 提交复现步骤。附上系统、报错、想改的时间段和要保留的内容。请先去掉客户资料与密钥。

想一起看具体片子怎么改，可以看 [FangXin 实战答疑群介绍](https://github.com/Fangx-AI/fangxin-skills#fangxin实战答疑群)。个人学习和试用无需入群。涉及商业交付请先查阅 [方鑫的个人使用与商业授权说明](https://github.com/Fangx-AI/fangxin-skills#个人使用与商业授权)，确认授权范围。

更多实战工具见 [FangXin Skills](https://github.com/Fangx-AI/fangxin-skills)。
