# 片单维护

在 `films.json` 的 `films` 中维护影片正文、链接和统计快照。每支影片使用稳定且唯一的 `id`，同一条原帖可以对应多支影片。热门组按浏览量降序排列。`card` 仅用于 README，支持短标题 `label`、备用封面 `cover`、宽度百分比 `width` 和可选说明 `note`。

把每个 ID 放入一个位置。`tables` 按 README 现有表格顺序指定列数和卡片，`links` 放无封面链接，`archived` 放原帖已删除的记录。保留表格前后的手写说明。改变分区或表格数量时，同步调整模板。

在仓库根目录运行 `python scripts/build_gallery.py`，然后用 `python scripts/build_gallery.py --check` 确认五个文件与数据一致。检查手写日期、出处和生成差异，再运行 `python tests/check.py` 验证片单、链接和剪辑。生成器不联网，无法确认外部媒体是否仍可播放。
