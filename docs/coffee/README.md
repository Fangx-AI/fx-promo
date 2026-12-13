# 用手机拍一条 15 秒冰美式广告

[← 回到方鑫宣传片](../../README.md) · [看灵感来源](https://fangx-ai.github.io/fx-promo/#film-381) · [餐饮行业指令](../../skills/fx-promo/references/industries/food.md)

![从冰块、咖啡入杯到成品的三幅原创分镜示意](board.webp)

**观众先看见冰，最后才看清卖的是什么。** 这张 AI 分镜图用来对照景别。下面的剪辑表用你自己拍的三段竖屏视频，不会把这张图放进成片。

## 拍三段，给剪辑留一秒

手机竖拍，杯子放在窗边，让光从杯子后侧透过来。把手机靠稳，长按杯沿锁定对焦和曝光。每次开拍先稳一秒，再开始动作。

| 文件名 | 怎么拍 | 建议录制 |
| --- | --- | --- |
| `ice.mp4` | 镜头贴近杯口，只露冰块。让第一下碰杯发生在前两秒。 | 4 秒 |
| `pour.mp4` | 对准冰块，先留一秒静止，再让咖啡沿冰面淌下。等气泡浮上来再停。 | 9 秒 |
| `cup.mp4` | 退后到整杯入画。把写着店名的小卡放在杯子旁边，开拍前摆好。 | 6 秒 |

把需要的内容留在画面中间，模板会居中裁成 9∶16。三个镜头都用同一只杯子。若手机拍的是 MOV，改剪辑表里的文件名即可。

## 先把素材交给 Codex

用 Codex 打开存放这三段素材的文件夹。装好 [fx-promo](https://github.com/Fangx-AI/fx-promo#安装) 后，复制下面的要求。装了 Skill 就能按这段话新建剪辑表，无需另下模板。

```text
$fx-promo 用当前目录的三个视频做冰美式上新片。
先检查文件时长、画幅、主体位置和导出依赖。
剪成 1080×1920，30 帧/秒，先做无声版。
ice.mp4 取开头 3 秒。
pour.mp4 从第 1 秒开始取 7 秒。
cup.mp4 取开头 5 秒。
请交付 edit.json 和 coffee.mp4，保留原文件。
若片段不够长，列出缺几秒和补拍动作，别补黑帧。
```

### 试一次局部返修

假如开头太慢，先改一个切点。两版都在第 10 秒露出整杯，末尾的店名仍有 5 秒可读。

```text
$fx-promo 冰块缩短到 2 秒，倒咖啡从原素材开头取 8 秒。
第 10 秒仍切到同一段整杯镜头，总长仍是 15 秒。
另存 edit-v2.json 和 coffee-v2.mp4。对照两版的切点。
```

| 画面 | [初版剪辑表](edit.json) | [改版剪辑表](edit-v2.json) |
| --- | --- | --- |
| 冰块 | 0–3 秒 | 0–2 秒 |
| 咖啡入杯 | 3–10 秒 | 2–10 秒 |
| 整杯和店名 | 10–15 秒 | 10–15 秒 |

**需要保留声音时**，先告诉 Codex 哪一声不能丢。下方脚本默认静音，只做直切。原声、配乐和字幕需另外处理。若手里只有照片，可以先做静态分镜，把缺少的倒入动作列为补拍项。

<details>
<summary>不通过 Codex，直接用两份 JSON 导出</summary>

克隆或下载并解压仓库。在仓库根目录操作，把三个视频放在 `docs/coffee/`，与剪辑表放在一起。需要 Python 3.9+、带 libx264 的 FFmpeg 和 ffprobe。

```bash
python skills/fx-promo/scripts/cut.py docs/coffee/edit.json coffee.mp4
python skills/fx-promo/scripts/cut.py docs/coffee/edit-v2.json coffee-v2.mp4
```

输出在仓库根目录。脚本拒绝覆盖已有的 MP4，再次运行请换输出名。两份剪辑表已用测试视频核对，均为 450 帧。第一次切换分别在第 3 秒和第 2 秒，第二次均在第 10 秒。测试验证了时长和切点，实际画面取决于你的素材。

[剪辑表的字段与配乐选项](../../skills/fx-promo/references/export.md)

</details>

<details>
<summary>复制这张分镜图的英文提示词</summary>

插图由内置 ImageGen 生成。下文是这张示意图的制作指令，原视频作者的公开指令见[餐饮案例](../../skills/fx-promo/references/industries/food.md)。

```text
Create a SINGLE ultra-wide cinematic strip image for a design-conscious film production GitHub README, ratio 3.6:1 wide landscape panoramic, edge-to-edge still photography, no borders outside. It is a contact sheet of THREE equal-width photographs perfectly aligned side by side in ONE horizontal row, separated by two hairline black straight vertical rules. Absolutely no text, no watermark, no lettering, no stamps, no labels, no overlaid controls, no hands, no people. A striking high-budget espresso commercial set at a dark cobalt blue studio with a beam of hard sunlight from rear right and a rich warm amber drink. The same plain straight-sided tall clear glass tumbler without logo and same crystal square ice in all three. The photos progress in scale dramatically: LEFT photograph: super macro sculptural extreme close-up of just two brilliantly clear, translucent solid blocks of ice, cold icy silver-blue faceted light and tiny bubbles, one cube arrested mid-air at a diagonal, dark blue background, fleeting water droplets frozen in motion, almost abstract. MIDDLE photograph: extreme macro tight crop of a thin amber espresso stream cascading from above and curling like golden silk over ice inside the rim of the tumbler, a moment of richly detailed golden turbulence, in focus tiny coffee bubbles, foamy highlights against nearly black. No milk, no dairy. RIGHT photograph: zoomed out, completed iced americano hero shot, entire clear glass standing upright fully visible with space above and below on matte deep cobalt blue countertop against a sophisticated dark ultramarine blue backdrop. Hard side backlight through the amber liquid casts a luminous long golden caustic across the surface toward lower left. Bright rim light on condensation, glossy ice, subtle atmospheric haze, premium still life. A distinct visual story in 3 frames, extremely photorealistic food photography, glossy magazine fine cinematic grain, crushed blacks, rich golden brown and jewel-like blue, high contrast, exciting even at very small size. Wide-short horizontal strip, one row only.
```

</details>
