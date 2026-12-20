# Arsenan ZZ 网站维护

英文首页是 /，中文首页是 /zh/。旧首页在 /legacy.html，旧跑步目录在 /run50/legacy.html。旧版中文目录仍由 /CN/index.html 提供，/CN/?original=1 打开旧版，嵌入地图和目录数据读取均保留。原目录的链接在新版主页中通过 /CN/ 读取。新增跑记会先链接至原文，正式收录后再生成双语页面。

## 新版页面

journal/js/data.js 存放文章、地图、口播、视频的索引与公开历史统计快照。journal/reader 保存按需加载的 gzip 文档。journal/js/voice-data.js 和 journal/reader/voices-*.bin 保存中文口播版本映射与原稿。保留已有文章序号和主路径，新增内容请在列表末尾追加。

修改栏目、配图、文章或脚本后，在仓库根目录运行 `python tools/journal/routes.py` 更新双语目录、页面元数据和 sitemap.xml。提交前检查变更清单。预览可以在工作副本根目录运行 `python -m http.server 8000 --bind 127.0.0.1`。部分原始高清照片来自正式域名。

## 发布与同步

推送 main 后由 Deploy Pages 构建站点。中文站使用「阿森男」的 B 站投稿，英文站使用 ArsenanRunRun 的 YouTube 视频。Check ArsenanRunRun uploads 每天 12:23 UTC 检查两边的公开更新，发现变化才触发构建。B 站暂时无法访问时沿用上次成功的投稿清单。已核实的跨平台视频对应关系保存在 journal/updates/bilibili.js。新片按可确认的画幅放进横屏或竖屏，暂时未知的画幅会单列。首页头条按美国东部时间每日轮换，每天轮播四篇跑记。

## 阅读统计

/readership/ 展示旧版英文跑记的历史阅读量和新版中英文阅读量。正式站在跑记载入并可见时增加公开计数，每个标签页内按文章和语言去重。计数请求只包含文章、语言计数增量和服务器时间。公开地区报告只汇总旧版英文跑记。读者可在「隐私设置」中允许使用 Google Analytics Cookie 统计新版跑记的访问来源和大致地区，允许和拒绝均保存六个月。站长登录 Google Analytics 后，可在「受众特征详情」按国家、省州或城市查看。可在 Google Analytics 导出包含网页路径、会话来源及媒介、浏览量等字段的 CSV，在阅读统计页面本机查看。请勿提交个人报表。

