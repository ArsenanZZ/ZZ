# 跑记读者地区汇总

在阿里云香港的函数计算 FC 3.0 中运行 `zz-journal-geo`。函数从 HTTP 触发器提供的来源地址在本地估算国家、省州和城市，再向私有 OSS 中对应地区的计数器加一。数据库来自 [DB-IP City Lite](https://db-ip.com/)（[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）。每月 5 日工作流会下载当月数据库，验证后更新函数。查不到的地区计入未知。

## 一次性设置

1. 在阿里云 RAM 创建服务角色 `zz-journal-geo-runtime`，信任服务主体 `fc.aliyuncs.com`。给该角色 `oss:ListObjects`，仅限桶 `zz-journal-geo-1345991126593546` 和前缀 `v1/`（条件 `oss:Prefix` 为 `v1/`）。给同一角色 `oss:GetObject` 和 `oss:PutObject`，仅限该桶的 `v1/*`。代码压缩包另外存放于该桶的 `deploy/journal-geo.zip`。
2. GitHub Actions 使用已有 OIDC 提供商 `github-actions-zz` 和临时 STS 凭证。默认尝试现有发布角色 `zz-oss-publisher` 的已有权限。若缺少权限，使用独立的部署身份，并将其角色名称填入仓库 Actions 变量 `JOURNAL_GEO_DEPLOY_ROLE`。信任策略应限制为本仓库 `main` 分支和受众 `sts.aliyuncs.com`。工作流不会修改 RAM 权限。
3. 部署账号需要获取、创建、更新该函数，获取和创建 `journal-http` 触发器，以及仅向 FC 传递上述运行角色的权限。私有桶需要 `oss:GetBucketAcl`、`oss:GetBucketLogging`、`oss:GetBucketPublicAccessBlock` 和对单一部署对象的读写权限。首次建桶另需 `oss:PutBucket` 和 `oss:PutBucketPublicAccessBlock`。也可预先在香港创建该专用桶，选择私有、阻止公共访问，关闭访问日志。如果部署身份无法得到适当范围的 FC 管理权限，可用已有管理身份执行下方部署命令。工作流不会为 OSS 镜像角色授予账号级权限。具体操作的 RAM 资源范围见[阿里云文档](https://help.aliyun.com/zh/functioncompute/api-fc-2023-03-30-ram)。
4. 运行 GitHub Actions 的 **Deploy journal reader geography**。工作流从当前发布路由生成文章名单，打包函数、OSS V4 SDK 和地区数据库，并验证香港测试地址的 `GET /health` 返回 `{"ok":true}`。首次部署不启用前端。函数采用按量实例、每实例 0.5 vCPU、512 MB 内存和 30 秒超时。
5. 在函数详情的「配额中心」将并发实例上限设为 **4**，确认最小预留实例数为 **0**。在香港 FC 的「自定义域名」为 `stats.zhennanzhang.com` 绑定覆盖该子域名的有效 HTTPS 证书，将 `/*` 路由到 `zz-journal-geo` 的 `LATEST`，关闭请求日志和链路追踪。只为未占用的 `stats` 主机名添加一条 CNAME，指向控制台给出的香港公网 CNAME。保留现有网站和邮箱记录。[域名配置](https://www.alibabacloud.com/help/en/functioncompute/configure-custom-domain-names) · [并发配额](https://www.alibabacloud.com/help/en/functioncompute/overview-of-configuring-the-maximum-number-of-on-demand-instances)
6. 验证 `curl --fail https://stats.zhennanzhang.com/health` 返回 `{"ok":true}`，公开访问 `/report` 返回 404，匿名 POST 私有报告指令无法读取数据。检查函数的 SLS 日志和请求指标均关闭，私有桶的阻止公共访问已启用。随后才把 `journal/geo-config.json` 中的 `endpoint` 改为 `https://stats.zhennanzhang.com` 并发布 Pages。设回空字符串可停用地区请求，原有阅读总数会继续累计。阿里云的默认 `*.fcapp.run` 地址只用于测试。

## 查看地区

使用具有此函数 `fc:InvokeFunction` 权限的站长身份登录 FC 控制台，选中国香港和 `zz-journal-geo`，在「测试」中直接执行自定义事件 `{"action":"owner-report"}`。这是函数直接调用，不经过 HTTP 触发器。返回结果包含 `total`（总阅读次数）、`countries`（国家）、`regions`（国家与省州）和 `places`（国家、省州和城市）。`views` 为次数，空名称表示未知。浏览器公开入口仅提供健康检查和单篇跑记计数。

## 手工部署

在仓库根目录使用 Python 3.10 和已授权的短期 STS 环境变量 `ALIBABA_CLOUD_ACCESS_KEY_ID`、`ALIBABA_CLOUD_ACCESS_KEY_SECRET`、`ALIBABA_CLOUD_SECURITY_TOKEN` 运行以下命令。构建需要访问 DB-IP 下载站和 PyPI。

```sh
python -m pip install -r tools/journal/geo/requirements.txt oss2==2.19.1 alibabacloud-fc20230330==4.8.4
node --test tools/journal/geo/test_client.cjs
python -m unittest discover -s tools/journal/geo -p 'test*.py'
python tools/journal/geo/package.py /tmp/journal-geo.zip
python tools/journal/geo/deploy.py /tmp/journal-geo.zip
```
