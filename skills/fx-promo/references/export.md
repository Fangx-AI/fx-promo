# 本地制作与导出

在用户项目里建独立工作目录，以下 SKILL_DIR 替换成这个 Skill 的实际目录。检查依赖是否已有，勿把示例目录当项目目录写入。两个脚本不上传素材，也不包含生成模型或付费 API。可以用现有剪辑软件替代。

## 实拍素材粗剪

需要 Python 3.9+、FFmpeg（含 libx264）和 ffprobe。用 ffprobe 检查每段视频能否解码及时长。把剪辑表和媒体放在工作目录，保存为 edit.json，例如：

```json
{
  "size":[1920,1080], "fps":30,
  "shots":[
    {"src":"工序.mp4","in":1.2,"frames":75,"fit":"cover"},
    {"src":"成品.jpg","frames":45,"fit":"contain"}
  ],
  "music":"配乐.wav"
}
```

运行 `python SKILL_DIR/scripts/cut.py edit.json rough.mp4`。输入路径相对清单，in 以秒计，frames 为正整数帧数。cover 中心裁切，contain 保留全画面补黑边。示例共 120 帧即 4 秒。配乐从头铺设，太短会补静音，末尾淡出。**此工具仅直切，默认丢弃原片声音**，省略 music 得到无声粗剪。要保留人声、现场声，应单独按剪辑表截取原声并混音。需要字幕、品牌字标或特殊转场时，在后续合成阶段按项目定制，别把粗剪冒充精剪。仅支持本地 SDR 常规素材，先将特殊格式转成工作副本。

## 矢量动画与产品概念片

可直接打开 assets/study.html 看静音动画预览。复制到项目后再改，换主题时重写画面和动作，不能只替换标题。文件内的 draw(t) 以秒控制灯臂、转轴、灯罩与光斑，score() 生成原创配乐，均可独立替换。导出需要 Node.js 18+、playwright-core、Chrome / Chromium / Edge 和 FFmpeg。若本项目没有 playwright-core，可在独立工作目录安装 `npm install --no-save playwright-core`。自动寻找常见浏览器路径，或将 CHROME_PATH 设为浏览器可执行文件绝对路径。

```sh
node SKILL_DIR/scripts/render.cjs scene.html demo.mp4
```

第三个参数可提供本地配乐替换内置音乐。如未提供音轨也未定义 score，输出无声。渲染器执行本地代码，限本人编写或已检查的可信工程。网络请求被禁用。场景应提供 window.film={width:1600,height:900,fps:30,seconds:16}、唯一 canvas、可按任意时间调用的 window.draw(t)。每帧完全重绘。URL 含 ?render=1 时停止网页实时播放，避免与导出冲突。无界面环境需可用中文字体。帧画面不含 canvas 外部的 DOM。

## 检查

`ffprobe -v error -show_entries stream=codec_name,width,height,duration,nb_frames -of json demo.mp4`。抽看首帧、中间动作、每处剪切的前后帧与片尾。核对字幕、产品几何、音量和总时长，记录实际执行的检查。脚本都拒绝覆盖已有成片，改版请用新文件名。
