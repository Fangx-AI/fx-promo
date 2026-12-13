# 方鑫宣传片 · fx-promo

**把手机里的几段素材，剪成一条能反复修改的宣传片。**

`fx-promo` 是给 Codex 用的宣传片 Skill。给它产品照、实拍视频或软件录屏，它会帮你排分镜、列出缺拍的镜头。素材和工具齐备后，你会拿到 **MP4 和可修改的剪辑表**。

**[▶ 看热门宣传片](https://fangx-ai.github.io/fx-promo/)**　·　[安装到 Codex](#安装)　·　[选我的行业](#从哪个行业开始)

[![冰美式广告的三格分镜。冰块特写、咖啡注入、整杯揭晓。点击查看拍摄清单。](docs/coffee/board.webp)](docs/coffee/README.md)

**15 秒冰美式广告**　先让冰块占满屏幕，再让咖啡沿着冰面淌下。第 10 秒才露出整杯和店名。

上图是 AI 分镜示意。[看参考原片](https://fangx-ai.github.io/fx-promo/#film-381) · [拿走手机拍摄清单和两版剪辑表](docs/coffee/README.md)

## 安装

使用 Codex 且已安装 Node.js 的用户，在终端运行以下命令。装一次，所有项目都能用。

```bash
npx -y skills add Fangx-AI/fx-promo --skill fx-promo -a codex -g
```

重新打开项目，在 Codex 里输入 `$fx-promo`。**没准备素材也能先试**，复制下面这段话就能拿到一张拍摄清单。

```text
$fx-promo 我开了一家咖啡店，明天上新冰美式。
只有一部手机，想拍一条 15 秒竖屏视频。
只用三个镜头，最后 5 秒才露出整杯和店名。
给我一张拍摄清单，写清手机放哪、拍什么、录几秒。
先不生成视频。
```

<details>
<summary>手动安装到单个项目，或找不到 $fx-promo</summary>

[下载 Skill 压缩包](https://github.com/Fangx-AI/fx-promo/releases/download/v0.2.0/fx-promo.zip)，将解压出的 `fx-promo` 文件夹放到项目的 `.agents/skills/` 目录。打开项目后，确认文件没有多套一层目录。

```text
.agents/skills/fx-promo/SKILL.md
```

重新打开 Codex 项目，输入 `$fx-promo`，从列表里选中它，再输入需求。仍未出现时，请在 [Issues](https://github.com/Fangx-AI/fx-promo/issues) 附上系统、安装方式和脱敏后的路径。

</details>

## 拍完以后，怎么改片

把三段视频放进同一个项目，用 Codex 打开。下面两句话可以分两次发。实拍导出需要 [Python 和 FFmpeg](#导出与依赖)，先用无声版看节奏。

**第一遍，定节奏**

```text
$fx-promo 用项目里的三段实拍剪一条 15 秒竖片。
冰块 3 秒，咖啡注入 7 秒，整杯和店名 5 秒。
先检查素材时长和构图，缺什么就告诉我怎么补拍。
先出无声版，保存 coffee.mp4 和 edit.json。
```

**第二遍，只改一个切点**

```text
$fx-promo 开头的冰块少留 1 秒，倒咖啡多留 1 秒。
第 10 秒照常切到整杯。保留原版，另存新版。
```

对照 [初版](docs/coffee/edit.json) 和 [改版](docs/coffee/edit-v2.json)，第一个切点从第 3 秒移到第 2 秒。两份剪辑表用测试视频导出后，都是 15 秒、450 帧，整杯镜头都从第 10 秒开始。

## 从哪个行业开始

**点行业拿制作和返修指令，点片名看参考作品。** 影片来自第三方创作者，供学习镜头设计。

| 我要做 | 看一条片，学一个动作 |
| --- | --- |
| [餐饮上新](skills/fx-promo/references/industries/food.md) | [冰美式](https://fangx-ai.github.io/fx-promo/#film-381) · 最后才露整杯 |
| [电商商品](skills/fx-promo/references/industries/commerce.md) | [LOUD 汽水](https://fangx-ai.github.io/fx-promo/#film-66) · 草图变成包装 |
| [软件发布](skills/fx-promo/references/industries/software.md) | [Voca](https://fangx-ai.github.io/fx-promo/#film-105) · 一枚键帽串起三个画面 |
| [企业介绍](skills/fx-promo/references/industries/company.md) | [Leverage](https://fangx-ai.github.io/fx-promo/#film-877) · 先让客户认出难题 |
| [工厂展示](skills/fx-promo/references/industries/factory.md) | [灯具厂](https://fangx-ai.github.io/fx-promo/#film-lamp) · 跟一件产品到装箱 |
| [汽车展示](skills/fx-promo/references/industries/auto.md) | [跑车环绕](https://fangx-ai.github.io/fx-promo/#film-892) · 绕车一圈不跳轴 |
| [房产带看](skills/fx-promo/references/industries/property.md) | [Zillow](https://fangx-ai.github.io/fx-promo/#film-re) · 沿户型图走一遍 |
| [酒店民宿](skills/fx-promo/references/industries/stay.md) | [Tahoe](https://fangx-ai.github.io/fx-promo/#film-bnb) · 从照片走进房间 |
| [城市文旅](skills/fx-promo/references/industries/city.md) | [杭州](https://fangx-ai.github.io/fx-promo/#film-hz) · 用器物的弧线接桥拱 |
| [教育课程](skills/fx-promo/references/industries/course.md) | [西语课](https://fangx-ai.github.io/fx-promo/#film-889) · 点杯咖啡学一句话 |
| [个人品牌](skills/fx-promo/references/industries/creator.md) | [频道预告](https://fangx-ai.github.io/fx-promo/#film-836) · 长节目剪出看点 |
| [展会活动](skills/fx-promo/references/industries/event.md) | [机器人展台](https://fangx-ai.github.io/fx-promo/#film-expo) · 看同帖第二条 |

<details>
<summary>复制两条现成指令，用在工厂展会或软件发布</summary>

**包装盒工厂 · 展会电视静音循环**

```text
$fx-promo 给包装盒工厂剪 20 秒横片，展会电视静音循环。
先拍盒盖打开，再跟同一个盒子走过一道工序和一次质检。
片尾用资料里的展位号，回到开头时让盒盖合上。
先检查素材，缺镜头就写补拍清单。不要虚构设备或资质。
```

**软件演示 · 让用户看到操作前后有什么变化**

```text
$fx-promo 从这段脱敏录屏剪一条 25 秒的软件发布片。
前三秒先给最终结果，再回到同一份输入。
只保留两次关键操作，结尾并排展示输入和输出。
保留真实界面和光标，最后四秒显示我给的试用入口。
```

</details>

## 更多热门拍法

[**GPT-6.3 Astra 放映室**](https://fangx-ai.github.io/fx-promo/) 收录 **79 条资料**。可以按浏览量或点赞数排序，打开原帖，对照画面复制改写指令。

- **看发布片怎么开场**　[OpenAI 官方发布](https://fangx-ai.github.io/fx-promo/#film-0) · [Astra 卡牌](https://fangx-ai.github.io/fx-promo/#film-20)
- **看软件怎么讲清功能**　[MergeMate](https://fangx-ai.github.io/fx-promo/#film-592) · [Higgsfield](https://fangx-ai.github.io/fx-promo/#film-874)
- **想直接挑拍法**　[24 种制作思路](skills/fx-promo/references/films.md) · [作者原句与改写对照](docs/cases.md) · [下载放映室](https://github.com/Fangx-AI/fx-promo/releases/download/v0.2.0/cases.html)

其中 24 条 X 原帖浏览过万，另有 8 条官方延伸视频、7 条跨平台资料和 40 条其他参考。数字来自 2026 年 12 月 12–13 日的帖子快照，浏览量与视频播放量不同。[分组片单与来源](docs/films.md)

## 导出与依赖

安装 Skill 会添加制作指令、示例和脚本。**只做分镜和拍摄清单，无需安装剪辑工具。** 导出视频时，先请 Codex 检查本机环境。

- **实拍粗剪**需要 Python 3.9+、FFmpeg 和 ffprobe。直切脚本默认丢弃原片声音。要保留碰杯声或对白，请明确指定时间段，另行混音。
- **动画导出**需要 Node.js 18+、playwright-core、Chrome 或 Edge，以及 FFmpeg。两种导出都要求 FFmpeg 支持 libx264。

<details>
<summary>从源码验证动画渲染</summary>

克隆本仓库后，在仓库根目录运行。内置台灯动画用于检验导出环境，输出文件为 `demo.mp4`。如果文件已存在，请换一个名字。

```bash
npm install --no-save playwright-core
node skills/fx-promo/scripts/render.cjs skills/fx-promo/assets/study.html demo.mp4
```

[剪辑表与导出参数](skills/fx-promo/references/export.md) · [本地检查脚本](tests/check.py)

</details>

已验证本地动画导出和视频直切。12 个行业提供参考方案，尚未逐一制作商业成片。第三方原片和配乐未随包分发，播放需联网。

## 遇到问题

**安装报错或导出失败**，到 [Issues](https://github.com/Fangx-AI/fx-promo/issues) 写明系统、命令与报错。请先删去客户资料、账号和密钥。

**片子能播，但不知道哪里该改？** 可以带着具体时间点来问我，比如“第 3 秒到第 7 秒有点拖，哪个动作可以删？”我在 FangXin 实战答疑群里亲自答疑。[查看费用和加入方式](https://github.com/Fangx-AI/fangxin-skills#fangxin实战答疑群)

个人学习与非商业个人使用无需入群。客户交付、企业部署等商业用途请先确认[商业授权](https://github.com/Fangx-AI/fangxin-skills#个人使用与商业授权)。

[查看更多方鑫 Skills](https://github.com/Fangx-AI/fangxin-skills) · [回到放映室](https://fangx-ai.github.io/fx-promo/)
