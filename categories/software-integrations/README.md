# 软件与生活服务接入：MCP、CLI 与 Skill

[返回 Awesome Picks](../../README.md) · [结构化数据](../../data/software-integrations.json) · [来源与许可](SOURCES.md)

按“想用哪个软件、做什么事”查找接入方式。优先覆盖国内日常软件，同时补充常见国际办公、开发与云服务。

整理日期：**2026-12-07**。共 **206 条记录、19 类**，其中服务／工具 200 条、聚合目录 6 条。

形态覆盖：**MCP 171 · CLI 40 · Skill 69**。一条记录可有多个形态，不能相加当成服务数量；不同实现可能面向同一个软件。

本清单是收藏与接入导航，**未逐项安装、登录或调用实测**。它不是“装一次就能使用所有软件”的平台，也不声称覆盖全球全部 MCP。

- **MCP**：有对应服务器或产品接入；**CLI**：命令行程序；**Skill**：Agent 使用步骤或技能包。只有 CLI／Skill 的条目不计入 MCP 数量。
- **官方**：有直接官方来源；**目录标注官方**：供应商身份沿用引用目录，未逐条独立认证；**社区**：第三方实现。目录维护者不等于软件厂商。
- **仓库文档已读取／页面可读取**：此次取得公开内容，页面可读取不等于能力已验证；**页面待复核**：被拦截、动态页面、超时或未取到有效正文，保留目录线索，不宣称服务失效。
- 登录、API Key、会员、商家身份和组织管理员权限因服务而异；“有 MCP”不等于个人免费可用。

瑞幸、麦当劳等消费服务与美团、拼多多商家接口分开描述。下单、付款、发消息、发布内容和数据库写入，仍需针对具体操作授权。

<a id="目录"></a>

## 目录

- [聚合目录与发现](#directories)（6 条，MCP 0）
- [统一调用与服务管理](#access)（3 条，MCP 1）
- [餐饮与本地生活](#life)（5 条，MCP 3）
- [地图、天气与出行](#travel)（11 条，MCP 10）
- [电商与商家服务](#commerce)（8 条，MCP 8）
- [内容平台与社交](#social)（11 条，MCP 11）
- [办公、协作与消息](#office)（22 条，MCP 20）
- [笔记、文档与网盘](#notes)（20 条，MCP 15）
- [搜索与网页采集](#search)（11 条，MCP 11）
- [学术、法律与企业资料](#research)（10 条，MCP 10）
- [设计、图表与三维](#design)（9 条，MCP 8）
- [图片、音频与视频](#media)（15 条，MCP 11）
- [金融数据与支付](#finance)（14 条，MCP 9）
- [开发、代码与接口](#dev)（10 条，MCP 10）
- [云平台与部署](#cloud)（19 条，MCP 15）
- [数据库与数据工具](#data)（20 条，MCP 17）
- [日志、监控与分析](#observe)（5 条，MCP 5）
- [浏览器与自动化](#browser)（4 条，MCP 4）
- [智能家居与物联网](#home)（3 条，MCP 3）

## 文档读取情况

以下只统计公开文档读取，不表示接口连通、账号授权或生产可用性。每条记录的来源日期与本轮整理日期分开保留在 JSON 中。

| 情况 | 条数 |
| --- | --- |
| 仓库文档已读取 | 94 |
| 页面可读取 | 78 |
| 目录收录；页面待复核 | 34 |
| 仓库已归档 | 0 |

<a id="directories"></a>

## 聚合目录与发现

| 软件／工具 | 形态与提供方 | 用途 | 接入条件与边界 | 来源与读取情况 |
| --- | --- | --- | --- | --- |
| <a id="service-official-registry"></a>[MCP 官方 Registry](https://github.com/modelcontextprotocol/registry) | 目录<br>官方 | 发现已登记的 MCP 服务及其发布信息。 | 注册记录不等于逐项安全审核或稳定性保证。 未安装或调用实测。 | [来源](https://github.com/modelcontextprotocol/registry) · [接入文档](https://github.com/modelcontextprotocol/registry)<br>仓库文档已读取 |
| <a id="service-awesome-agent-mcp"></a>[国内官方 MCP／CLI／Skill 索引](https://github.com/guanmo-ai/awesome-agent-mcp) | 目录<br>社区 | 按国内服务分类收集接入文档、权限和安装信息。 | 导航清单，不会自动连接所有服务；本专题复用了其公开目录事实。 未安装或调用实测。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp) · [接入文档](https://github.com/guanmo-ai/awesome-agent-mcp)<br>仓库文档已读取 |
| <a id="service-awesome-china-mcp"></a>[Awesome China MCP](https://github.com/zackchewa/awesome-china-mcp) | 目录<br>社区 | 整理中国应用的官方与社区 MCP，并注明其他接入形态。 | MCP、Skill 和仅有 API 的历史线索需分别判断。 未安装或调用实测。 | [来源](https://github.com/zackchewa/awesome-china-mcp) · [接入文档](https://github.com/zackchewa/awesome-china-mcp)<br>仓库文档已读取 |
| <a id="service-awesome-cn"></a>[国内 MCP 服务简表](https://github.com/LeslieLeung/awesome-mcp-server-cn) | 目录<br>社区 | 国内常见服务的 MCP 链接清单。 | README 标注更新于 2025-04-30，适合补充线索。 未安装或调用实测。 | [来源](https://github.com/LeslieLeung/awesome-mcp-server-cn) · [接入文档](https://github.com/LeslieLeung/awesome-mcp-server-cn)<br>仓库文档已读取 |
| <a id="service-awesome-zh"></a>[Awesome MCP ZH](https://github.com/yzfly/Awesome-MCP-ZH) | 目录<br>社区 | 中文 MCP 服务器、客户端和学习资源集合。 | 综合资源导航，不是单一软件接入服务。 未安装或调用实测。 | [来源](https://github.com/yzfly/Awesome-MCP-ZH) · [接入文档](https://github.com/yzfly/Awesome-MCP-ZH)<br>仓库文档已读取 |
| <a id="service-official-list"></a>[Official MCP Servers](https://github.com/VoltAgent/official-mcp-servers) | 目录<br>社区 | 按领域收集供应商 MCP 文档和仓库。 | 官方身份为目录维护者标注，使用时仍需回到供应商文档核实。 未安装或调用实测。 | [来源](https://github.com/VoltAgent/official-mcp-servers) · [接入文档](https://github.com/VoltAgent/official-mcp-servers)<br>仓库文档已读取 |

[返回目录](#目录)

<a id="access"></a>

## 统一调用与服务管理

| 软件／工具 | 形态与提供方 | 用途 | 接入条件与边界 | 来源与读取情况 |
| --- | --- | --- | --- | --- |
| <a id="service-opencli"></a>[OpenCLI](https://github.com/jackwener/OpenCLI) | CLI · Skill<br>社区 | 用统一命令调用大众点评、B站、知乎、小红书等网站，并提供通用浏览器操作。 | 浏览器类命令需要 Chrome、桥接扩展及对应网站登录；各适配器能力不同。 未安装或调用实测。 | [来源](https://github.com/jackwener/OpenCLI) · [接入文档](https://github.com/jackwener/OpenCLI)<br>仓库文档已读取 |
| <a id="service-agent-access"></a>[Agent Access](https://github.com/r266-tech/agent-access) | CLI · Skill<br>社区 | 发现和调用微信、小宇宙、豆瓣、大众点评、小红书等 companion CLI。 | 部分工具内置，部分需单独安装；有能力契约不等于已安装可用。 未安装或调用实测。 | [来源](https://github.com/r266-tech/agent-access) · [接入文档](https://github.com/r266-tech/agent-access)<br>仓库文档已读取 |
| <a id="service-docker-gateway"></a>[Docker MCP Gateway](https://github.com/docker/mcp-gateway) | MCP<br>目录标注官方 | 在容器中管理和运行多个 MCP 服务。 | 是运行与聚合层，具体软件仍需各自的服务和授权。 未安装或调用实测。 | [来源](https://github.com/docker/mcp-gateway) · [接入文档](https://github.com/docker/mcp-gateway)<br>仓库文档已读取 |

[返回目录](#目录)

<a id="life"></a>

## 餐饮与本地生活

| 软件／工具 | 形态与提供方 | 用途 | 接入条件与边界 | 来源与读取情况 |
| --- | --- | --- | --- | --- |
| <a id="service-mcdonalds-cn"></a>[麦当劳中国](https://open.mcd.cn/mcp/doc) | MCP<br>官方 | 麦乐送、到店取餐、团餐、积分兑换券和活动日历查询。 | 需账号授权；需 API Key / Token。 可能涉及订单、支付或付费资源，接入前核对具体工具。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/M-China/mcd-mcp-server)<br>仓库文档已读取 |
| <a id="service-luckin"></a>[瑞幸](https://open.lkcoffee.com/docs) | MCP · CLI · Skill<br>官方 | 咖啡点单与门店查询。 | 需账号授权；需 API Key / Token。 可能涉及订单、支付或付费资源，接入前核对具体工具。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://open.lkcoffee.com/docs)<br>页面可读取 |
| <a id="service-dp-mcp"></a>[大众点评 · dp-mcp](https://github.com/qianwj/dp-mcp) | MCP<br>社区 | 按城市搜索商户，读取店铺详情与精选评价，检查登录会话。 | Node.js 与本机浏览器登录；验证码需要人工处理。 未安装或调用实测。 | [来源](https://github.com/qianwj/dp-mcp) · [接入文档](https://github.com/qianwj/dp-mcp)<br>仓库文档已读取 |
| <a id="service-smart-luckin"></a>[瑞幸 · smart-luckin](https://github.com/AD207warlord/smart-luckin) | CLI<br>社区 | 基于瑞幸官方 MCP 封装菜单搜索、规格选择和点单命令。 | 复用官方授权；社区 CLI，不是额外的官方 MCP；外送支持须看当前限制。 未安装或调用实测。 | [来源](https://github.com/AD207warlord/smart-luckin) · [接入文档](https://github.com/AD207warlord/smart-luckin)<br>仓库文档已读取 |
| <a id="service-openluckin"></a>[瑞幸 · OpenLuckin](https://github.com/shupianx/openluckin) | CLI · Skill<br>社区 | 把瑞幸门店查询和咖啡点单流程封装给 Agent。 | 非官方工具；需要瑞幸授权，订单与付款分开确认。 未安装或调用实测。 | [来源](https://github.com/shupianx/openluckin) · [接入文档](https://github.com/shupianx/openluckin)<br>仓库文档已读取 |

[返回目录](#目录)

<a id="travel"></a>

## 地图、天气与出行

| 软件／工具 | 形态与提供方 | 用途 | 接入条件与边界 | 来源与读取情况 |
| --- | --- | --- | --- | --- |
| <a id="service-amap"></a>[高德地图](https://developer.amap.com/api/mcp-server/summary) | MCP · Skill · CLI<br>目录标注官方 | 地点与天气查询、路线规划、地图生成和地图开发。 | 需账号授权；需 API Key / Token。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://developer.amap.com/api/mcp-server/gettingstarted)<br>页面可读取 |
| <a id="service-baidu-map"></a>[百度地图](https://lbs.baidu.com/docs/ai?title=mcpserver/base) | MCP<br>目录标注官方 | 地点检索、地理编码与路线规划。 | 需 API Key / Token。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://lbs.baidu.com/docs/ai?title=mcpserver%2Fquickstart)<br>页面可读取 |
| <a id="service-tencent-map"></a>[腾讯地图](https://lbs.qq.com/service/MCPServer/MCPServerGuide/overview) | MCP<br>目录标注官方 | 地点搜索、路线规划与位置服务。 | 需 API Key / Token。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://lbs.qq.com/service/MCPServer/MCPServerGuide/userGuide)<br>页面可读取 |
| <a id="service-didi"></a>[滴滴](https://mcp.didichuxing.com/) | MCP · Skill<br>目录标注官方 | 叫车、估价与行程查询。 | 需账号授权；需 API Key / Token。 可能涉及订单、支付或付费资源，接入前核对具体工具。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://mcp.didichuxing.com/api)<br>页面可读取 |
| <a id="service-fliggy"></a>[飞猪](https://github.com/alibaba-flyai/flyai-skill) | Skill · CLI<br>目录标注官方 | 机票、酒店和景点搜索，返回价格与预订跳转链接。 | 上游标注可免费使用。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/alibaba-flyai/flyai-skill)<br>仓库文档已读取 |
| <a id="service-ly-tmc"></a>[同程商旅](https://tmc.ly.com/zh/resources/updates/open-mcp-skills-cli) | MCP · Skill · CLI<br>目录标注官方 | 企业差旅资源查询、差旅政策校验与方案推荐。 | 需账号授权；需申请开通。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://tmc.ly.com/zh/resources/updates/open-mcp-skills-cli)<br>页面可读取 |
| <a id="service-caiyun-weather"></a>[彩云天气](https://github.com/caiyunapp/mcp-caiyun-weather) | MCP<br>目录标注官方 | 查询实时天气、逐小时预报、空气质量与天气预警。 | 需 API Key / Token。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/caiyunapp/mcp-caiyun-weather)<br>仓库文档已读取 |
| <a id="service-variflight"></a>[飞常准](https://ai.variflight.com/zh/docs/aviation) | MCP<br>目录标注官方 | 查询航班动态、中转方案、机票价格、机场天气与飞机位置。 | 需 API Key / Token；需账号授权；会员或付费条件。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://ai.variflight.com/zh/docs/aviation)<br>页面可读取 |
| <a id="service-tuniu"></a>[途牛](https://open.tuniu.com/mcp/docs/guide/mcp-auth.html) | MCP · Skill · CLI<br>目录标注官方 | 搜索并预订酒店、机票、火车票、门票、邮轮与度假产品。 | 需账号授权；需 API Key / Token。 可能涉及订单、支付或付费资源，接入前核对具体工具。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/tuniucorp/tuniu-cli)<br>页面可读取 |
| <a id="service-ctrip-business"></a>[携程商旅](https://openapi.ctripbiz.com/#/advertise/mcp) | MCP<br>目录标注官方 | 查询差旅政策、机票酒店与行程方案，读取差旅和合规数据。 | 需账号授权；需申请开通。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://ct.ctrip.com/thinktanks/235566117077549)<br>目录收录；页面待复核 |
| <a id="service-train-12306"></a>[12306 火车票](https://github.com/Joooook/12306-mcp) | MCP<br>社区 | 查询列车、余票、票价和中转方案。 | 社区查询工具；不能据此推断支持购票与支付。 未安装或调用实测。 | [来源](https://github.com/Joooook/12306-mcp) · [接入文档](https://github.com/Joooook/12306-mcp)<br>仓库文档已读取 |

[返回目录](#目录)

<a id="commerce"></a>

## 电商与商家服务

| 软件／工具 | 形态与提供方 | 用途 | 接入条件与边界 | 来源与读取情况 |
| --- | --- | --- | --- | --- |
| <a id="service-meituan"></a>[美团](https://developer.meituan.com/ai-hub/mcp-list) | MCP · Skill · CLI<br>目录标注官方 | 官方目录包含旅行助手、商家订单、商品库存、团购核销及广告报表等不同 MCP。 | 需账号授权；需 API Key / Token；需申请开通。 消费者旅行与商家经营是不同服务，逐个核对账号、申请条件和工具范围。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://developer.meituan.com/ai-hub/mcp-list)<br>页面可读取 |
| <a id="service-taobao"></a>[淘宝](https://tblifecdn.taobao.com/taobaopc/skills/taobao-native/SKILL.md) | Skill · MCP<br>目录标注官方 | 商品搜索与购物，需安装桌面客户端。 | 需桌面客户端；需账号授权。 可能涉及订单、支付或付费资源，接入前核对具体工具。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://tblifecdn.taobao.com/taobaopc/skills/taobao-native/SKILL.md)<br>页面可读取 |
| <a id="service-kuaidi100"></a>[快递100](https://api.kuaidi100.com/document/how-to-use-mcp-service) | MCP · Skill<br>目录标注官方 | 查询物流轨迹、预估运费与时效，并支持获授权的上门取件下单。 | 需 API Key / Token；需账号授权；需申请开通。 可能涉及订单、支付或付费资源，接入前核对具体工具。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://api.kuaidi100.com/document/how-to-use-mcp-service)<br>页面可读取 |
| <a id="service-xianyu-readonly"></a>[闲鱼／淘宝／京东／拼多多 · 浏览器只读查询](https://github.com/Subwoofer91/xianyu-mcp) | MCP<br>社区 | 复用本地登录浏览器查询电商商品。 | 平台覆盖与字段可能变化，需真实账号验证；不据仓库名称推断每个平台稳定可用。 未安装或调用实测。 | [来源](https://github.com/Subwoofer91/xianyu-mcp) · [接入文档](https://github.com/Subwoofer91/xianyu-mcp)<br>仓库文档已读取 |
| <a id="service-goofish"></a>[闲鱼 · Goofish MCP](https://github.com/iceycn/goofish-mcp) | MCP<br>社区 | 接入闲鱼商品搜索、收藏、订单和 IM 等接口能力。 | 非官方包装，需要登录；验证码和风控须人工处理。 未安装或调用实测。 | [来源](https://github.com/iceycn/goofish-mcp) · [接入文档](https://github.com/iceycn/goofish-mcp)<br>仓库文档已读取 |
| <a id="service-pdd-merchant"></a>[拼多多 · 商家后台](https://github.com/mingkingss230-hash/PDD-MMS-MCP) | MCP<br>社区 | 查询经营数据、商品数据、评价及客服聊天记录。 | 主要面向商家后台，不能当作普通买家的通用拼多多 MCP。 未安装或调用实测。 | [来源](https://github.com/mingkingss230-hash/PDD-MMS-MCP) · [接入文档](https://github.com/mingkingss230-hash/PDD-MMS-MCP)<br>仓库文档已读取 |
| <a id="service-ali-mcp"></a>[淘宝／闲鱼 · ali-mcp](https://github.com/Tsinglung-Tseng/ali-mcp) | MCP<br>社区 | 提供淘宝与闲鱼的浏览器自动化接入。 | 需要平台登录；具体读写范围以工具列表为准。 未安装或调用实测。 | [来源](https://github.com/Tsinglung-Tseng/ali-mcp) · [接入文档](https://github.com/Tsinglung-Tseng/ali-mcp)<br>仓库文档已读取 |
| <a id="service-shopify"></a>[Shopify · 开发 MCP](https://shopify.dev/docs/apps/build/devmcp) | MCP<br>目录标注官方 | 查询 Shopify 文档、API Schema 并辅助应用开发。 | 不是默认获得商店全部订单与客户数据的连接器。 未安装或调用实测。 | [来源](https://shopify.dev/docs/apps/build/devmcp) · [接入文档](https://shopify.dev/docs/apps/build/devmcp)<br>页面可读取 |

[返回目录](#目录)

<a id="social"></a>

## 内容平台与社交

| 软件／工具 | 形态与提供方 | 用途 | 接入条件与边界 | 来源与读取情况 |
| --- | --- | --- | --- | --- |
| <a id="service-zhihu"></a>[知乎](https://developer.zhihu.com/docs?key=zhihu_cli) | MCP · Skill · CLI<br>目录标注官方 | 搜索知乎与全网、读取热榜和个人内容，检索与上传知识库文件。 | 需账号授权；需 API Key / Token。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://developer.zhihu.com/docs?key=zhihu_cli)<br>目录收录；页面待复核 |
| <a id="service-douyin-open"></a>[抖音开放平台](https://developer.open-douyin.com/docs/resource/zh-CN/dop/ability/mcp-service/mcp-service-desc) | MCP<br>目录标注官方 | 接入抖音官方视频与图文搜索、跳转链接和经营任务等能力。 | 需账号授权；需申请开通。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://developer.open-douyin.com/docs/resource/zh-CN/dop/ability/mcp-service/mcp-service-desc)<br>页面可读取 |
| <a id="service-oceanengine"></a>[巨量引擎](https://open.oceanengine.com/mcp?app_id=1841425772187712) | MCP<br>目录标注官方 | 查询授权的巨量广告账户、投放指标与报表数据。 | 需账号授权；需 API Key / Token。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://open.oceanengine.com/mcp?app_id=1841425772187712)<br>目录收录；页面待复核 |
| <a id="service-xiaohongshu"></a>[小红书](https://github.com/xpzouying/xiaohongshu-mcp) | MCP<br>社区 | 登录后搜索和读取笔记，发布图文或视频并操作互动。 | 需要平台登录；读取、发布和互动属于不同权限与动作。 未安装或调用实测。 | [来源](https://github.com/xpzouying/xiaohongshu-mcp) · [接入文档](https://github.com/xpzouying/xiaohongshu-mcp)<br>仓库文档已读取 |
| <a id="service-rednote"></a>[小红书 · RedNote-MCP](https://github.com/iFurySt/RedNote-MCP) | MCP<br>社区 | 通过浏览器接入小红书内容搜索、阅读等能力。 | 社区实现，需对应浏览器环境和登录；实际工具以仓库为准。 未安装或调用实测。 | [来源](https://github.com/iFurySt/RedNote-MCP) · [接入文档](https://github.com/iFurySt/RedNote-MCP)<br>仓库文档已读取 |
| <a id="service-wenyan"></a>[微信公众号 · 文颜](https://github.com/caol64/wenyan-mcp) | MCP<br>社区 | 将 Markdown 排版后上传到微信公众号。 | 需要公众号 AppID 与 Secret；草稿上传不等于群发成功。 未安装或调用实测。 | [来源](https://github.com/caol64/wenyan-mcp) · [接入文档](https://github.com/caol64/wenyan-mcp)<br>仓库文档已读取 |
| <a id="service-wechat-download"></a>[微信公众号 · 下载工具](https://github.com/qiye45/wechatDownload) | MCP · Skill<br>社区 | 下载和整理公众号文章，提供供 Agent 使用的接入方式。 | 需要微信登录态；桌面工具和 MCP 的覆盖范围不同。 未安装或调用实测。 | [来源](https://github.com/qiye45/wechatDownload) · [接入文档](https://github.com/qiye45/wechatDownload)<br>仓库文档已读取 |
| <a id="service-bilibili"></a>[Bilibili](https://github.com/huccihuang/bilibili-mcp-server) | MCP<br>社区 | 查询视频信息和搜索 B站内容。 | 部分操作需要登录或平台凭据，依工具而定。 未安装或调用实测。 | [来源](https://github.com/huccihuang/bilibili-mcp-server) · [接入文档](https://github.com/huccihuang/bilibili-mcp-server)<br>仓库文档已读取 |
| <a id="service-weibo"></a>[微博](https://github.com/qinyuanpei/mcp-server-weibo) | MCP<br>社区 | 读取微博内容、用户信息与热搜。 | 热搜与个人内容的登录要求不同。 未安装或调用实测。 | [来源](https://github.com/qinyuanpei/mcp-server-weibo) · [接入文档](https://github.com/qinyuanpei/mcp-server-weibo)<br>仓库文档已读取 |
| <a id="service-douyin-publish"></a>[抖音 · 发布工具](https://github.com/lancelin111/douyin-mcp-server) | MCP<br>社区 | 通过浏览器自动化上传和发布抖音视频。 | 需要扫码登录；与抖音官方开放平台的授权和工具不同。 未安装或调用实测。 | [来源](https://github.com/lancelin111/douyin-mcp-server) · [接入文档](https://github.com/lancelin111/douyin-mcp-server)<br>仓库文档已读取 |
| <a id="service-douban"></a>[豆瓣](https://github.com/jackjin1997/douban-mcp) | MCP · CLI<br>社区 | 查询电影、图书和管理个人收藏。 | 个人收藏写入需要登录；先区分查询与评分、标记等写操作。 未安装或调用实测。 | [来源](https://github.com/jackjin1997/douban-mcp) · [接入文档](https://github.com/jackjin1997/douban-mcp)<br>仓库文档已读取 |

[返回目录](#目录)

<a id="office"></a>

## 办公、协作与消息

| 软件／工具 | 形态与提供方 | 用途 | 接入条件与边界 | 来源与读取情况 |
| --- | --- | --- | --- | --- |
| <a id="service-feishu"></a>[飞书](https://github.com/larksuite/cli) | MCP · CLI · Skill<br>目录标注官方 | 消息、文档、日历与多维表格。 | 需账号授权。 链接为飞书 CLI；MCP 是另一个官方实现，二者安装和授权方式不同。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/larksuite/lark-openapi-mcp)<br>仓库文档已读取 |
| <a id="service-dingtalk"></a>[钉钉](https://open.dingtalk.com/document/ai-dev/dingtalk-server-api-mcp-overview) | MCP · CLI<br>目录标注官方 | 消息、文档、表格、日志、日历与待办的查询和操作。 | 需账号授权；需 API Key / Token。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://open.dingtalk.com/document/ai-dev/second-level-node-1)<br>目录收录；页面待复核 |
| <a id="service-wecom"></a>[企业微信](https://work.weixin.qq.com/nl/index/aicli) | CLI · MCP · Skill<br>目录标注官方 | 企业消息、通讯录与办公应用。 | 需账号授权；需 API Key / Token。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://work.weixin.qq.com/nl/index/aicli)<br>目录收录；页面待复核 |
| <a id="service-tencent-docs"></a>[腾讯文档](https://docs.qq.com/open/document/mcp/) | MCP · Skill<br>目录标注官方 | 在线文档与表格的读取和编辑。 | 需账号授权；上游标注可免费使用。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://docs.qq.com/open/document/mcp/)<br>页面可读取 |
| <a id="service-tencent-meeting"></a>[腾讯会议](https://cloud.tencent.com/document/product/1095/133826) | MCP · CLI · Skill<br>目录标注官方 | 预约和管理会议，读取参会信息、录制、转写与纪要。 | 需账号授权。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/TencentCloud/tencentmeeting-cli)<br>目录收录；页面待复核 |
| <a id="service-wps"></a>[WPS](https://open.wps.cn/documents/app-integration-dev/mcp-server/introduction) | MCP<br>目录标注官方 | 通过 WPS 365 API 查询和操作企业文档及协作数据。 | 需账号授权；需申请开通。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://open.wps.cn/documents/app-integration-dev/mcp-server/use-guide)<br>页面可读取 |
| <a id="service-kdocs"></a>[金山文档](https://mp.weixin.qq.com/s/7-u1JnWMiChmjiSFu-zlaA) | Skill<br>目录标注官方 | 搜索、读取和整理云文档，生成文档内容。 | 需账号授权。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://mp.weixin.qq.com/s/7-u1JnWMiChmjiSFu-zlaA)<br>目录收录；页面待复核 |
| <a id="service-qq-mail"></a>[Agently Mail（QQ 邮箱团队）](https://github.com/Tencent/AgentlyMail) | Skill · CLI<br>目录标注官方 | 专供 Agent 的邮箱，支持邮件收发、搜索、整理和附件操作。 | 需账号授权。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/Tencent/AgentlyMail)<br>仓库文档已读取 |
| <a id="service-dida"></a>[滴答清单](https://help.dida365.com/articles/7438132116019216384) | MCP · CLI<br>目录标注官方 | 查询和管理任务、清单、习惯、专注记录与纪念日。 | 需账号授权。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://help.dida365.com/articles/7438132116019216384)<br>页面可读取 |
| <a id="service-feishu-project"></a>[飞书项目](https://project.feishu.cn/b/helpcenter/1ykiuvvj/wzb3ycsc) | MCP<br>目录标注官方 | 按账号权限查询和更新项目、工作项及相关项目数据。 | 需账号授权。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://project.feishu.cn/b/helpcenter/1ykiuvvj/wzb3ycsc)<br>目录收录；页面待复核 |
| <a id="service-jiandaoyun"></a>[简道云](https://hc.finecloud.com/app/open/25090) | MCP<br>目录标注官方 | 查询应用、表单数据和待办，并向获授权的表单新增数据。 | 需账号授权。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://hc.finecloud.com/app/open/25090)<br>页面可读取 |
| <a id="service-jinshuju"></a>[金数据](https://open.jinshuju.net/mcp/) | MCP<br>目录标注官方 | 查询、创建和修改表单，读写提交数据并上传图片与附件。 | 需账号授权。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://open.jinshuju.net/mcp/)<br>页面可读取 |
| <a id="service-pushplus"></a>[pushplus 推送加](https://www.pushplus.plus/doc/guide/mcp.html) | MCP · Skill<br>目录标注官方 | 向微信、邮箱等渠道推送消息，管理订阅设置并发起积分提现。 | 需账号授权；需 API Key / Token。 可能涉及订单、支付或付费资源，接入前核对具体工具。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://www.pushplus.plus/download.html)<br>页面可读取 |
| <a id="service-tapd"></a>[腾讯 TAPD](https://cloud.tencent.com/developer/mcp/server/11474) | MCP<br>目录标注官方 | 查询和管理需求、任务、缺陷、迭代及评论。 | 需账号授权；需 API Key / Token。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://cloud.tencent.com/developer/mcp/server/11474)<br>目录收录；页面待复核 |
| <a id="service-wecom-bot"></a>[企业微信 · 群机器人](https://github.com/loonghao/wecom-bot-mcp-server) | MCP<br>社区 | 向企业微信群机器人发送消息与附件。 | 需要群机器人 Webhook；不等于企业微信通讯录或审批 API。 未安装或调用实测。 | [来源](https://github.com/loonghao/wecom-bot-mcp-server) · [接入文档](https://github.com/loonghao/wecom-bot-mcp-server)<br>仓库文档已读取 |
| <a id="service-notify"></a>[多平台消息推送](https://github.com/aahl/mcp-notify) | MCP<br>社区 | 把通知推送到 Bark、微信、钉钉、飞书、Telegram 等渠道。 | 每个渠道需单独配置；只在用户授权后发送。 未安装或调用实测。 | [来源](https://github.com/aahl/mcp-notify) · [接入文档](https://github.com/aahl/mcp-notify)<br>仓库文档已读取 |
| <a id="service-google-workspace"></a>[Google Workspace · 社区 MCP](https://github.com/taylorwilsdon/google_workspace_mcp) | MCP<br>社区 | 连接 Gmail、日历、Drive、Docs、Sheets 等 Workspace 服务。 | 需要 Google OAuth、API 开通及各应用作用域。 未安装或调用实测。 | [来源](https://github.com/taylorwilsdon/google_workspace_mcp) · [接入文档](https://github.com/taylorwilsdon/google_workspace_mcp)<br>仓库文档已读取 |
| <a id="service-linear"></a>[Linear](https://linear.app/docs/mcp) | MCP<br>目录标注官方 | 查询和维护 Issue、项目与团队工作。 | 需要工作区授权；能力受账号角色限制。 未安装或调用实测。 | [来源](https://linear.app/docs/mcp) · [接入文档](https://linear.app/docs/mcp)<br>页面可读取 |
| <a id="service-slack"></a>[Slack](https://docs.slack.dev/ai/mcp-server) | MCP<br>目录标注官方 | 搜索和操作 Slack 消息与频道。 | 需要组织和用户授权；套餐、管理策略与工具可见性按官方文档确认。 未安装或调用实测。 | [来源](https://docs.slack.dev/ai/mcp-server) · [接入文档](https://docs.slack.dev/ai/mcp-server)<br>页面可读取 |
| <a id="service-atlassian"></a>[Jira／Confluence](https://github.com/atlassian/atlassian-mcp-server) | MCP<br>目录标注官方 | 查询和维护 Jira 工作项及 Confluence 内容。 | 需要 Atlassian 账号和站点授权。 未安装或调用实测。 | [来源](https://github.com/atlassian/atlassian-mcp-server) · [接入文档](https://github.com/atlassian/atlassian-mcp-server)<br>仓库文档已读取 |
| <a id="service-todoist"></a>[Todoist](https://github.com/Doist/todoist-mcp) | MCP<br>目录标注官方 | 查询和管理任务与项目。 | 需要 Todoist 账号授权。 未安装或调用实测。 | [来源](https://github.com/Doist/todoist-mcp) · [接入文档](https://github.com/Doist/todoist-mcp)<br>仓库文档已读取 |
| <a id="service-hubspot"></a>[HubSpot](https://developers.hubspot.com/docs/apps/developer-platform/build-apps/integrate-with-the-remote-hubspot-mcp-server) | MCP<br>目录标注官方 | 连接 CRM 记录和业务上下文。 | 需要 HubSpot 账号授权和相应数据权限。 未安装或调用实测。 | [来源](https://developers.hubspot.com/docs/apps/developer-platform/build-apps/integrate-with-the-remote-hubspot-mcp-server) · [接入文档](https://developers.hubspot.com/docs/apps/developer-platform/build-apps/integrate-with-the-remote-hubspot-mcp-server)<br>页面可读取 |

[返回目录](#目录)

<a id="notes"></a>

## 笔记、文档与网盘

| 软件／工具 | 形态与提供方 | 用途 | 接入条件与边界 | 来源与读取情况 |
| --- | --- | --- | --- | --- |
| <a id="service-yuque"></a>[语雀](https://github.com/yuque/yuque-mcp-server) | MCP<br>目录标注官方 | 知识库与文档的读写。 | 需账号授权；需 API Key / Token。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/yuque)<br>仓库文档已读取 |
| <a id="service-weread"></a>[微信读书](https://weread.qq.com/r/weread-skills) | Skill<br>目录标注官方 | 书架、笔记与划线。 | 需账号授权；需 API Key / Token。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://weread.qq.com/r/weread-skills)<br>页面可读取 |
| <a id="service-ima"></a>[腾讯 ima](https://ima.qq.com/agent-interface) | Skill<br>目录标注官方 | 个人知识库的搜索与读写。 | 需账号授权；需 API Key / Token。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://ima.qq.com/agent-interface)<br>目录收录；页面待复核 |
| <a id="service-get-biji"></a>[得到大脑（原 Get 笔记）](https://www.biji.com/openapi) | MCP · Skill · CLI<br>目录标注官方 | 笔记的记录与检索。 | 需账号授权；会员或付费条件。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://doc.biji.com/docs/FmYfw0yXsiXdTtkVzhLcuX8lnxd)<br>页面可读取 |
| <a id="service-flomo"></a>[flomo](https://help.flomoapp.com/advance/mcp/) | MCP<br>目录标注官方 | 卡片笔记的记录与检索。 | 需账号授权；会员或付费条件。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://help.flomoapp.com/advance/mcp/connect-cursor.html)<br>页面可读取 |
| <a id="service-yinxiang"></a>[印象笔记](https://guide.yinxiang.com/docs/yxai/skill.html) | Skill<br>目录标注官方 | 笔记的创建、搜索与整理。 | 需账号授权；会员或付费条件。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://guide.yinxiang.com/docs/yxai/skill.html)<br>页面可读取 |
| <a id="service-youdao-note"></a>[有道云笔记](https://note.youdao.com/help-center/skill-guide.html) | Skill · CLI<br>目录标注官方 | 笔记读写与搜索、待办管理和网页剪藏。 | 需账号授权；需 API Key / Token。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://note.youdao.com/help-center/cli-install-guide.html)<br>页面可读取 |
| <a id="service-quark-drive"></a>[夸克网盘](https://www.quark.cn/documents/help/quark-drive-skill) | Skill<br>目录标注官方 | 网盘文件的搜索与管理。 | 需账号授权。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://www.quark.cn/documents/help/quark-drive-skill)<br>页面可读取 |
| <a id="service-weiyun"></a>[腾讯微云](https://www.weiyun.com/act/openclaw) | MCP · Skill<br>目录标注官方 | 网盘文件的搜索与管理。 | 需账号授权；需 API Key / Token。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://www.weiyun.com/act/openclaw)<br>页面可读取 |
| <a id="service-baidu-netdisk"></a>[百度网盘](https://pan.baidu.com/union/doc/mcp-server/使用概述/) | MCP<br>目录标注官方 | 网盘文件的搜索、上传与管理。 | 需账号授权。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://pan.baidu.com/union/doc/mcp-server/%E6%93%8D%E4%BD%9C%E6%8C%87%E5%8D%97/%E5%9C%A8-agent-%E4%B8%AD%E8%87%AA%E5%AE%9A%E4%B9%89%E4%BD%BF%E7%94%A8/)<br>页面可读取 |
| <a id="service-lexiang"></a>[腾讯乐享](https://github.com/tencent-lexiang/lexiang-mcp-skill) | MCP · Skill<br>目录标注官方 | 搜索和编辑知识库文档、智能表格，管理文件并导入会议资料。 | 需账号授权；需 API Key / Token。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/tencent-lexiang/lexiang-mcp-skill)<br>仓库文档已读取 |
| <a id="service-textin"></a>[TextIn](https://www.textin.com/news/20250707161156842) | MCP<br>目录标注官方 | 识别图片与文档文字，提取字段表格，并把文档转换为 Markdown。 | 需 API Key / Token。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/intsig-textin/textin-mcp)<br>页面可读取 |
| <a id="service-mineru"></a>[MinerU](https://github.com/opendatalab/MinerU-Ecosystem) | MCP · Skill · CLI<br>目录标注官方 | 将 PDF、Office、图片与网页解析为 Markdown 和结构化数据。 | 上游标注可免费使用；需 API Key / Token。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/opendatalab/MinerU-Ecosystem)<br>仓库文档已读取 |
| <a id="service-doc2x"></a>[Doc2X](https://doc2x.noedgeai.com/help/en/api/doc2x-mcp.html) | MCP · Skill<br>目录标注官方 | 解析 PDF 和图片，提取公式表格，并导出 Markdown、Word 等文件。 | 需 API Key / Token；会员或付费条件。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://doc2x.noedgeai.com/help/en/api/doc2x-mcp.html)<br>页面可读取 |
| <a id="service-weread-community"></a>[微信读书 · 社区 MCP](https://github.com/freestylefly/mcp-server-weread) | MCP<br>社区 | 读取书籍、笔记和划线内容。 | 需要微信读书 Cookie；与官方 Skill 分开收录。 未安装或调用实测。 | [来源](https://github.com/freestylefly/mcp-server-weread) · [接入文档](https://github.com/freestylefly/mcp-server-weread)<br>仓库文档已读取 |
| <a id="service-shimo"></a>[石墨文档](https://github.com/kanyun-inc/rush-shimo-cli) | MCP · CLI<br>社区 | 读取石墨文档，提供 CLI、SDK 与 MCP 接口。 | 需要石墨访问权限和相应凭据。 未安装或调用实测。 | [来源](https://github.com/kanyun-inc/rush-shimo-cli) · [接入文档](https://github.com/kanyun-inc/rush-shimo-cli)<br>仓库文档已读取 |
| <a id="service-wolai"></a>[我来 wolai](https://github.com/LittlePeter52012/wolai-mcp) | MCP<br>社区 | 通过开放接口读写知识库。 | 需要应用凭据和文档权限。 未安装或调用实测。 | [来源](https://github.com/LittlePeter52012/wolai-mcp) · [接入文档](https://github.com/LittlePeter52012/wolai-mcp)<br>仓库文档已读取 |
| <a id="service-flomo-community"></a>[flomo · 社区写入工具](https://github.com/chatmcp/mcp-server-flomo) | MCP<br>社区 | 通过 flomo API 写入笔记。 | 以写入为主；不能把它当作官方 MCP 的完整读写能力。 未安装或调用实测。 | [来源](https://github.com/chatmcp/mcp-server-flomo) · [接入文档](https://github.com/chatmcp/mcp-server-flomo)<br>仓库文档已读取 |
| <a id="service-notion"></a>[Notion](https://github.com/makenotion/notion-mcp-server) | MCP<br>目录标注官方 | 读取和编辑 Notion 页面、数据库及内容。 | 自托管服务器与官方远程 MCP 是不同接入路径；需要授权页面。 未安装或调用实测。 | [来源](https://github.com/makenotion/notion-mcp-server) · [接入文档](https://github.com/makenotion/notion-mcp-server)<br>仓库文档已读取 |
| <a id="service-markitdown"></a>[MarkItDown](https://github.com/microsoft/markitdown/tree/main/packages/markitdown-mcp) | MCP<br>目录标注官方 | 把文档等文件转换为 Markdown。 | 转换范围和可选依赖按文件格式不同；远程文件与本地文件权限需区分。 未安装或调用实测。 | [来源](https://github.com/microsoft/markitdown/tree/main/packages/markitdown-mcp) · [接入文档](https://github.com/microsoft/markitdown/tree/main/packages/markitdown-mcp)<br>仓库文档已读取 |

[返回目录](#目录)

<a id="search"></a>

## 搜索与网页采集

| 软件／工具 | 形态与提供方 | 用途 | 接入条件与边界 | 来源与读取情况 |
| --- | --- | --- | --- | --- |
| <a id="service-bocha"></a>[博查搜索](https://github.com/BochaAI/bocha-search-mcp) | MCP<br>目录标注官方 | 面向 AI 的中文网页搜索。 | 需账号授权；需 API Key / Token。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/BochaAI)<br>仓库文档已读取 |
| <a id="service-zhipu"></a>[智谱](https://docs.bigmodel.cn/cn/coding-plan/mcp/search-mcp-server) | MCP<br>目录标注官方 | 联网搜索与实时信息检索，面向 GLM Coding Plan 用户。 | 需账号授权；会员或付费条件；需 API Key / Token。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://docs.bigmodel.cn/cn/coding-plan/mcp/search-mcp-server)<br>页面可读取 |
| <a id="service-aihot"></a>[AIHOT](https://aihot.news/agent?tab=mcp) | MCP · Skill<br>目录标注官方 | 检索中文 AI 资讯、热点事件时间线及日报、周报和月报。 | 上游标注可免费使用。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://aihot.news/agent?tab=mcp)<br>页面可读取 |
| <a id="service-metaso"></a>[秘塔 AI 搜索](https://metaso.cn/search-api/playground) | MCP<br>目录标注官方 | 搜索网页并读取内容，为研究和问答提供外部资料。 | 需 API Key / Token。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://metaso.cn/search-api/playground)<br>目录收录；页面待复核 |
| <a id="service-yuanbao-search"></a>[腾讯元宝搜索](https://cloud.tencent.com/developer/mcp/server/11764) | MCP<br>目录标注官方 | 检索实时网页与垂直信息，可限定站点、时效和结果数量。 | 需账号授权；需 API Key / Token。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://cloud.tencent.com/developer/mcp/server/11764)<br>目录收录；页面待复核 |
| <a id="service-baidu-search"></a>[百度 AI 搜索](https://cloud.baidu.com/doc/BAIDU_AI_SEARCH/index.html) | MCP<br>目录标注官方 | 搜索实时网页、图片和视频，并按站点或结果类型筛选。 | 需账号授权。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://cloud.baidu.com/doc/qianfan/s/tmh4stryt)<br>目录收录；页面待复核 |
| <a id="service-baidu-baike"></a>[百度百科](https://cloud.baidu.com/product-s/qianfan_home) | MCP<br>目录标注官方 | 查询百科词条义项、详情和秒懂百科视频。 | 授权与费用请核对接入文档。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://cloud.baidu.com/doc/qianfan/s/tmh4stryt)<br>目录收录；页面待复核 |
| <a id="service-firecrawl"></a>[Firecrawl](https://github.com/firecrawl/firecrawl-mcp-server) | MCP<br>目录标注官方 | 搜索、抓取和爬取网页内容。 | 需要服务授权或自建环境；配额以部署方式为准。 未安装或调用实测。 | [来源](https://github.com/firecrawl/firecrawl-mcp-server) · [接入文档](https://github.com/firecrawl/firecrawl-mcp-server)<br>仓库文档已读取 |
| <a id="service-exa"></a>[Exa](https://github.com/exa-labs/exa-mcp-server) | MCP<br>目录标注官方 | 网络搜索、内容读取与代码上下文检索。 | 托管和自建接入方式不同，免费范围与额度需看当前文档。 未安装或调用实测。 | [来源](https://github.com/exa-labs/exa-mcp-server) · [接入文档](https://github.com/exa-labs/exa-mcp-server)<br>仓库文档已读取 |
| <a id="service-tavily"></a>[Tavily](https://github.com/tavily-ai/tavily-mcp) | MCP<br>目录标注官方 | 网页搜索、内容提取和研究数据获取。 | 需要 API Key 与账户额度。 未安装或调用实测。 | [来源](https://github.com/tavily-ai/tavily-mcp) · [接入文档](https://github.com/tavily-ai/tavily-mcp)<br>仓库文档已读取 |
| <a id="service-brave"></a>[Brave Search](https://github.com/brave/brave-search-mcp-server) | MCP<br>目录标注官方 | 网页、本地信息、图片等搜索。 | 需要 Brave Search API Key，工具能力由套餐决定。 未安装或调用实测。 | [来源](https://github.com/brave/brave-search-mcp-server) · [接入文档](https://github.com/brave/brave-search-mcp-server)<br>仓库文档已读取 |

[返回目录](#目录)

<a id="research"></a>

## 学术、法律与企业资料

| 软件／工具 | 形态与提供方 | 用途 | 接入条件与边界 | 来源与读取情况 |
| --- | --- | --- | --- | --- |
| <a id="service-qcc"></a>[企查查](https://agent.qcc.com/guide) | MCP · CLI<br>目录标注官方 | 企业工商与风险信息查询。 | 需账号授权；需 API Key / Token。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://agent.qcc.com/guide)<br>页面可读取 |
| <a id="service-tianyancha"></a>[天眼查](https://github.com/tyc-tech/tyc-cli) | MCP · CLI · Skill<br>目录标注官方 | 企业工商与关系信息查询。 | 需账号授权。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://www.tianyancha.com/ai/guide.md)<br>仓库文档已读取 |
| <a id="service-yuandian"></a>[华宇元典](https://open.chineselaw.com/mcp-config/) | MCP · Skill<br>目录标注官方 | 检索法律法规、案例、企业和证券合规资料，并校验法律幻觉。 | 需 API Key / Token。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://open.chineselaw.com/mcp-config/)<br>页面可读取 |
| <a id="service-patsnap"></a>[智慧芽](https://open.zhihuiya.com/devportal/guides/mcp-installation) | MCP · Skill<br>目录标注官方 | 检索专利与科技情报，并使用专利分析和研发研究工作流。 | 需 API Key / Token。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://open.zhihuiya.com/devportal/guides/mcp-installation)<br>页面可读取 |
| <a id="service-niutrans"></a>[小牛翻译](https://github.com/NiuTrans/MCP-TextTranslation) | MCP<br>目录标注官方 | 翻译文本，并查询支持的语言名称与代码。 | 需 API Key / Token；上游标注可免费使用。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/NiuTrans)<br>仓库文档已读取 |
| <a id="service-paper-search"></a>[多源论文检索](https://github.com/openags/paper-search-mcp) | MCP<br>社区 | 搜索和下载 arXiv、PubMed 等来源的论文。 | 部分来源需要 Key、订阅或受下载限制。 未安装或调用实测。 | [来源](https://github.com/openags/paper-search-mcp) · [接入文档](https://github.com/openags/paper-search-mcp)<br>仓库文档已读取 |
| <a id="service-cnki"></a>[知网 · 社区检索](https://github.com/xxxxchaos/cnki-mcp-server) | MCP<br>社区 | 查询中文学术文献线索。 | 搜索与全文下载权限分开；不承诺绕过订阅。 未安装或调用实测。 | [来源](https://github.com/xxxxchaos/cnki-mcp-server) · [接入文档](https://github.com/xxxxchaos/cnki-mcp-server)<br>仓库文档已读取 |
| <a id="service-aminer"></a>[AMiner · 社区 MCP](https://github.com/huanghuoguoguo/aminer-mcp) | MCP<br>社区 | 查询学者、论文和专利信息。 | 需要 AMiner 授权或 Token；额度按上游账号计算。 未安装或调用实测。 | [来源](https://github.com/huanghuoguoguo/aminer-mcp) · [接入文档](https://github.com/huanghuoguoguo/aminer-mcp)<br>仓库文档已读取 |
| <a id="service-legal-tools"></a>[中国法律与案例 · 社区工具](https://github.com/moyupeng0422/legal-tools) | MCP · Skill<br>社区 | 检索中国法律法规和案例资料。 | 检索结果需核对现行原文，不等于专业法律意见。 未安装或调用实测。 | [来源](https://github.com/moyupeng0422/legal-tools) · [接入文档](https://github.com/moyupeng0422/legal-tools)<br>仓库文档已读取 |
| <a id="service-leetcode"></a>[LeetCode](https://github.com/jinzcdev/leetcode-mcp-server) | MCP<br>社区 | 查询题目、用户信息与提交记录。 | 个人数据需登录态；站点与工具支持范围按仓库确认。 未安装或调用实测。 | [来源](https://github.com/jinzcdev/leetcode-mcp-server) · [接入文档](https://github.com/jinzcdev/leetcode-mcp-server)<br>仓库文档已读取 |

[返回目录](#目录)

<a id="design"></a>

## 设计、图表与三维

| 软件／工具 | 形态与提供方 | 用途 | 接入条件与边界 | 来源与读取情况 |
| --- | --- | --- | --- | --- |
| <a id="service-mastergo"></a>[MasterGo](https://mastergo.com/help/ai-features/magic-mcp.html) | MCP<br>目录标注官方 | 读取设计稿，辅助生成代码。 | 需账号授权；会员或付费条件；需 API Key / Token。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://mastergo.com/help/ai-features/magic-mcp.html)<br>页面可读取 |
| <a id="service-modao"></a>[墨刀](https://modao.cc/feature/ai-mcp.html) | MCP<br>目录标注官方 | 生成和修改原型、PRD、应用与图片，读取并导出已有原型。 | 需账号授权；需 API Key / Token。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://modao.cc/feature/ai-mcp.html)<br>页面可读取 |
| <a id="service-pixso"></a>[Pixso](https://pixso.net/developer/zh/mcp/remote-mcp.html) | MCP · Skill<br>目录标注官方 | 读写设计稿、样式和变量，支持设计转代码与代码转设计。 | 需账号授权；会员或付费条件。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://pixso.net/developer/zh/mcp/tools.html)<br>页面可读取 |
| <a id="service-meshy"></a>[Meshy](https://docs.meshy.ai/zh/webapp/plugins/deepseek-harness/introduction) | MCP · Skill · CLI<br>目录标注官方 | 生成和编辑三维模型、纹理与动画，准备可打印的三维文件。 | 需账号授权；需 API Key / Token；会员或付费条件。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://docs.meshy.ai/zh/webapp/plugins/deepseek-harness/introduction)<br>页面可读取 |
| <a id="service-antv"></a>[AntV](https://github.com/antvis/mcp-server-chart) | MCP · Skill<br>目录标注官方 | 把结构化数据生成为图表，并按分析场景选择适合的可视化形式。 | 上游标注可免费使用。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/antvis/mcp-server-chart)<br>仓库文档已读取 |
| <a id="service-aippt"></a>[AiPPT](https://open.aippt.cn/docs/zh/claw/docs.html) | Skill<br>目录标注官方 | 从主题、文本、文档或链接生成演示文稿，并下载 PPTX 文件。 | 需申请开通；需 API Key / Token。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://open.aippt.cn/docs/zh/claw/docs.html)<br>页面可读取 |
| <a id="service-tripo"></a>[Tripo3D](https://github.com/Tripo-Developer/tripo-mcp) | MCP<br>目录标注官方 | 生成三维资产并与 Blender 工作流联动。 | 需要 Tripo 授权；部分功能依赖 Blender 与插件。 未安装或调用实测。 | [来源](https://github.com/Tripo-Developer/tripo-mcp) · [接入文档](https://github.com/Tripo-Developer/tripo-mcp)<br>仓库文档已读取 |
| <a id="service-figma"></a>[Figma](https://github.com/figma/mcp-server-guide) | MCP<br>目录标注官方 | 读取设计上下文，辅助设计转代码。 | 需要设计稿访问权限；远程与桌面接入的前提不同。 未安装或调用实测。 | [来源](https://github.com/figma/mcp-server-guide) · [接入文档](https://github.com/figma/mcp-server-guide)<br>仓库文档已读取 |
| <a id="service-canva"></a>[Canva](https://www.canva.dev/docs/apps/mcp/) | MCP<br>目录标注官方 | 为 Canva 应用开发提供文档、工具和开发上下文。 | 开发用 MCP 与面向用户的设计编辑连接器不同，不能混同。 未安装或调用实测。 | [来源](https://www.canva.dev/docs/apps/mcp/) · [接入文档](https://www.canva.dev/docs/apps/mcp/)<br>页面可读取 |

[返回目录](#目录)

<a id="media"></a>

## 图片、音频与视频

| 软件／工具 | 形态与提供方 | 用途 | 接入条件与边界 | 来源与读取情况 |
| --- | --- | --- | --- | --- |
| <a id="service-kling"></a>[可灵](https://github.com/klingai-tech/skills) | MCP · CLI · Skill<br>官方 | AI 视频与图片生成。 | 需账号授权。 官方托管 MCP、CLI 与 Skill 为不同路径；国内和国际账户及额度分开。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://klingai.com/app/mcp)<br>页面可读取 |
| <a id="service-minimax"></a>[MiniMax](https://github.com/MiniMax-AI/MiniMax-MCP) | MCP · CLI · Skill<br>目录标注官方 | 语音合成与克隆、图片和视频生成，CLI 另提供文本与搜索。 | 需账号授权；需 API Key / Token；会员或付费条件。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/MiniMax-AI/MiniMax-MCP)<br>仓库文档已读取 |
| <a id="service-netease-music"></a>[网易云音乐](https://music.163.com/st/ncmcli) | CLI · Skill<br>目录标注官方 | 音乐搜索与播放、歌单管理、网盘上传和图文笔记发布。 | 需账号授权；需 API Key / Token。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://music.163.com/st/ncmcli)<br>页面可读取 |
| <a id="service-libtv"></a>[LibTV](https://github.com/libtv-labs/libtv-skills) | Skill<br>目录标注官方 | 通过创作会话生成图片和视频，上传资料并查询和下载生成结果。 | 需 API Key / Token。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/libtv-labs)<br>仓库文档已读取 |
| <a id="service-flova"></a>[Flova](https://www.flova.ai/zh-CN/docs/features/cli/) | MCP · Skill · CLI<br>目录标注官方 | 创建和续作视频项目，上传素材、推进创作、管理 Skill 并导出成片。 | 需账号授权；会员或付费条件。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://www.flova.ai/zh-CN/docs/features/cli/)<br>页面可读取 |
| <a id="service-meituhub"></a>[美图 MeituHub](https://www.meituhub.com/zh-cn/docs?id=150) | CLI<br>目录标注官方 | 用命令行调用图片、视频和音频创作能力，支持本地批量处理。 | 需 API Key / Token；会员或付费条件。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://www.meituhub.com/zh-cn/docs?id=150)<br>页面可读取 |
| <a id="service-hunyuan-image"></a>[腾讯混元生图](https://cloud.tencent.com/developer/mcp/server/11765) | MCP<br>目录标注官方 | 生成图片、图生图、扩图与清晰度增强。 | 需账号授权；需 API Key / Token。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://cloud.tencent.com/developer/mcp/server/11765)<br>目录收录；页面待复核 |
| <a id="service-volc-veimagex"></a>[火山引擎 veImageX](https://github.com/volcengine/mcp-server/tree/main/server/mcp_server_veimagex) | MCP<br>目录标注官方 | 查询和上传图片资产，生成图片、增强画质、扩图与文字识别。 | 需账号授权；需 API Key / Token。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/volcengine/mcp-server/tree/main/server/mcp_server_veimagex)<br>仓库文档已读取 |
| <a id="service-aliyun-ims"></a>[阿里云智能媒体服务 IMS](https://skills.aliyun.com/skills/alibabacloud-video-translation) | Skill<br>目录标注官方 | 提取视频字幕并翻译，支持语音合成和配音替换。 | 需账号授权。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://raw.githubusercontent.com/aliyun/alibabacloud-aiops-skills/master/skills/mediaservices/ice/alibabacloud-video-translation/SKILL.md)<br>目录收录；页面待复核 |
| <a id="service-volcengine-vod"></a>[火山引擎视频点播](https://docs.volcengine.com/docs/video_on_demand/VODMCPAccessGuide) | MCP<br>目录标注官方 | 通过 MCP 裁剪、拼接视频，添加字幕并处理媒资。 | 需账号授权；需 API Key / Token。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/volcengine/mcp-server/blob/main/server/mcp_server_vod/README_zh.md)<br>页面可读取 |
| <a id="service-netease-community"></a>[网易云音乐 · 社区 MCP](https://github.com/Cheiineeey/netease-music-mcp) | MCP<br>社区 | 音乐播放、歌词与歌单管理。 | 需要登录态；音乐版权与播放能力仍受平台限制。 未安装或调用实测。 | [来源](https://github.com/Cheiineeey/netease-music-mcp) · [接入文档](https://github.com/Cheiineeey/netease-music-mcp)<br>仓库文档已读取 |
| <a id="service-meting"></a>[网易云／QQ音乐／酷狗／酷我](https://github.com/ELDment/Meting-Agent) | MCP<br>社区 | 通过音乐服务代理向 Agent 提供多平台音乐查询。 | 各平台接口和可播放资源可能变化。 未安装或调用实测。 | [来源](https://github.com/ELDment/Meting-Agent) · [接入文档](https://github.com/ELDment/Meting-Agent)<br>仓库文档已读取 |
| <a id="service-vidu"></a>[Vidu](https://github.com/shengshu-ai/vidu-mcp) | MCP<br>目录标注官方 | 提交文生视频、图生视频及参考视频生成任务。 | 需要 API Key 与生成额度。 未安装或调用实测。 | [来源](https://github.com/shengshu-ai/vidu-mcp) · [接入文档](https://github.com/shengshu-ai/vidu-mcp)<br>仓库文档已读取 |
| <a id="service-mureka"></a>[Mureka](https://github.com/SkyworkAI/Mureka-mcp) | MCP<br>目录标注官方 | 生成歌词、歌曲和纯音乐。 | 需要 API Key 和额度，国内与国际服务账号可能不同。 未安装或调用实测。 | [来源](https://github.com/SkyworkAI/Mureka-mcp) · [接入文档](https://github.com/SkyworkAI/Mureka-mcp)<br>仓库文档已读取 |
| <a id="service-elevenlabs"></a>[ElevenLabs](https://elevenlabs.io/docs/agents-platform/operate/hosted-mcp) | MCP<br>官方 | 调用语音合成、声音和音频相关工具。 | 官方托管 MCP 使用 OAuth；需要账户授权及额度。 旧本地仓库已归档并推荐迁移到托管服务。 | [来源](https://github.com/elevenlabs/elevenlabs-mcp) · [接入文档](https://elevenlabs.io/docs/agents-platform/operate/hosted-mcp)<br>页面可读取 |

[返回目录](#目录)

<a id="finance"></a>

## 金融数据与支付

| 软件／工具 | 形态与提供方 | 用途 | 接入条件与边界 | 来源与读取情况 |
| --- | --- | --- | --- | --- |
| <a id="service-alipay"></a>[支付宝](https://aipay.alipay.com/merchant-guide) | Skill · CLI<br>目录标注官方 | 支付授权、交易支付与状态查询，辅助应用收款接入。 | 需账号授权。 可能涉及订单、支付或付费资源，接入前核对具体工具。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://aipay.alipay.com/merchant-guide)<br>页面可读取 |
| <a id="service-wechat-pay"></a>[微信支付](https://pay.weixin.qq.com/doc/v3/merchant/4019638116) | Skill · CLI<br>目录标注官方 | 提供支付接入指导、工程编码与查单排障；读资料无需商户凭据，真实查单需授权。 | 授权与费用请核对接入文档。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/wechatpay-apiv3/wechatpay-skills/blob/main/wechatpay-payment-integration/references/APIv3%E6%8E%A5%E5%8F%A3%E5%8A%A8%E6%80%81%E6%8E%92%E9%9A%9C.md)<br>页面可读取 |
| <a id="service-unionpay"></a>[银联](https://open.unionpay.com/tjweb/solution/detail?solId=613) | MCP<br>目录标注官方 | 让智能体通过 MCP 接入银联支付服务。 | 需账号授权；需申请开通。 可能涉及订单、支付或付费资源，接入前核对具体工具。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://yun.unionpay.com/solution/page/mcp)<br>目录收录；页面待复核 |
| <a id="service-ifind"></a>[同花顺 iFinD](https://mcp.51ifind.com/) | MCP · Skill<br>目录标注官方 | 查询行情、财务、公告、宏观等金融数据。 | 需账号授权；需 API Key / Token；会员或付费条件。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://s.thsi.cn/cd/ifind-java-ds-bff-web-container/ifind-mcp-web/llms-full.txt)<br>目录收录；页面待复核 |
| <a id="service-iwencai"></a>[同花顺问财](https://search.10jqka.com.cn/skillhub) | Skill · CLI<br>目录标注官方 | 通过官方技能查询行情、公告、研报和宏观数据，进行条件筛选。 | 需账号授权；需 API Key / Token。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://www.iwencai.com/skillhub/static/0.0.4/download_and_install.sh)<br>目录收录；页面待复核 |
| <a id="service-eastmoney-miaoxiang"></a>[东方财富妙想](https://ai.eastmoney.com/skills) | Skill<br>目录标注官方 | 金融资讯与数据分析、选股，以及自选和模拟组合管理。 | 需账号授权；需 API Key / Token。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://ai.eastmoney.com/skills)<br>目录收录；页面待复核 |
| <a id="service-lava"></a>[熔岩](https://lava.ai-dolphin.com/subscribe/docs) | MCP · Skill<br>目录标注官方 | 查询 A 股个股与概念板块的消息热度、机构覆盖和首提线索。 | 需 API Key / Token；需账号授权；会员或付费条件。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://lava.ai-dolphin.com/subscribe/docs)<br>页面可读取 |
| <a id="service-guosen"></a>[国信证券小信](https://www.guosen.com.cn/gs/xxskills/index.html) | Skill<br>目录标注官方 | 查询宏观、行情与财务数据，进行基金对比、选股和 ETF 筛选。 | 需账号授权；需 API Key / Token。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://www.guosen.com.cn/gs/xxskills/index.html)<br>页面可读取 |
| <a id="service-finance-community"></a>[FinanceMCP](https://github.com/guangxiangdebizi/FinanceMCP) | MCP<br>社区 | 聚合 Tushare、Binance 等金融数据源。 | 数据源 Token、配额和覆盖市场各不相同。 未安装或调用实测。 | [来源](https://github.com/guangxiangdebizi/FinanceMCP) · [接入文档](https://github.com/guangxiangdebizi/FinanceMCP)<br>仓库文档已读取 |
| <a id="service-akshare"></a>[AKShare · aktools](https://github.com/aahl/mcp-aktools) | MCP<br>社区 | 通过 AKTools 提供金融行情与数据查询。 | 需运行或连接 AKTools；第三方数据源可用性会变化。 未安装或调用实测。 | [来源](https://github.com/aahl/mcp-aktools) · [接入文档](https://github.com/aahl/mcp-aktools)<br>仓库文档已读取 |
| <a id="service-eastmoney-community"></a>[东方财富 · 社区 MCP](https://github.com/27dream/mcp-eastmoney) | MCP<br>社区 | 查询东方财富行情和金融资讯。 | 非券商交易授权；具体数据覆盖和费用以仓库为准。 未安装或调用实测。 | [来源](https://github.com/27dream/mcp-eastmoney) · [接入文档](https://github.com/27dream/mcp-eastmoney)<br>仓库文档已读取 |
| <a id="service-longbridge"></a>[长桥证券](https://github.com/longbridge/longbridge-mcp) | MCP<br>目录标注官方 | 查询行情、账户、持仓、自选及订单。 | 需要账户授权；包含交易能力，不能默认当作只读工具。 未安装或调用实测。 | [来源](https://github.com/longbridge/longbridge-mcp) · [接入文档](https://github.com/longbridge/longbridge-mcp)<br>仓库文档已读取 |
| <a id="service-stripe"></a>[Stripe](https://docs.stripe.com/mcp) | MCP<br>官方 | 通过 Stripe 官方托管 MCP 连接支付和业务工具。 | 通过 OAuth 授权 Stripe 账号，区分测试和生产模式。 旧 @stripe/mcp 与 agent-toolkit 已弃用。 | [来源](https://github.com/stripe/ai) · [接入文档](https://docs.stripe.com/mcp)<br>页面可读取 |
| <a id="service-paypal"></a>[PayPal](https://github.com/paypal/agent-toolkit) | MCP<br>目录标注官方 | 提供支付和商务相关 Agent 工具。 | 需要商户或应用授权；具体交易能力受账号限制。 未安装或调用实测。 | [来源](https://github.com/paypal/agent-toolkit) · [接入文档](https://github.com/paypal/agent-toolkit)<br>仓库文档已读取 |

[返回目录](#目录)

<a id="dev"></a>

## 开发、代码与接口

| 软件／工具 | 形态与提供方 | 用途 | 接入条件与边界 | 来源与读取情况 |
| --- | --- | --- | --- | --- |
| <a id="service-gitee"></a>[Gitee](https://gitee.com/oschina/mcp-gitee) | MCP<br>目录标注官方 | 代码仓库、Issue 与 PR 管理。 | 需账号授权；需 API Key / Token。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://gitee.com/oschina/mcp-gitee)<br>页面可读取 |
| <a id="service-jihulab"></a>[极狐 GitLab](https://docs.gitlab.cn/docs/jh/user/model_context_protocol/mcp_server/) | MCP<br>目录标注官方 | 代码仓库与 DevOps 管理。 | 需账号授权。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://docs.gitlab.cn/docs/jh/user/model_context_protocol/mcp_server/)<br>页面可读取 |
| <a id="service-apifox"></a>[Apifox](https://docs.apifox.com/apifox-mcp-server) | MCP · CLI<br>目录标注官方 | 读取接口文档，并通过命令行运行接口测试。 | 授权与费用请核对接入文档。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://docs.apifox.com/6327888m0)<br>页面可读取 |
| <a id="service-apisix"></a>[API7 APISIX](https://docs.api7.ai/apisix/reference/apisix-mcp) | MCP<br>目录标注官方 | 查询和管理 API 网关路由、上游、插件、消费者与证书配置。 | 需 API Key / Token。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://docs.api7.ai/apisix/reference/apisix-mcp)<br>页面可读取 |
| <a id="service-higress"></a>[Higress](https://github.com/higress-group/higress-ops-mcp-server) | MCP<br>目录标注官方 | 通过 MCP 查询和管理 Higress 网关的路由、服务与配置。 | 需账号授权。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/higress-group)<br>仓库文档已读取 |
| <a id="service-tencent-tca"></a>[腾讯云代码分析 TCA](https://cloud.tencent.com/developer/mcp/server/11709) | MCP<br>目录标注官方 | 发起代码分析，查询代码质量、安全缺陷与分析报告。 | 需账号授权；需 API Key / Token；需申请开通。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://cloud.tencent.com/developer/mcp/server/11709)<br>目录收录；页面待复核 |
| <a id="service-tdesign"></a>[腾讯 TDesign](https://cloud.tencent.com/developer/mcp/server/11721) | MCP<br>目录标注官方 | 检索组件列表、文档、DOM 结构和版本变更，辅助界面开发。 | 上游标注可免费使用。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/TencentCloudCommunity/mcp-server/tree/main/src/tdesign-mcp-server)<br>目录收录；页面待复核 |
| <a id="service-coding"></a>[腾讯 CODING DevOps](https://cloud.tencent.com/developer/mcp/server/11722) | MCP<br>目录标注官方 | 管理研发项目、工作项、代码仓库与合并请求。 | 需账号授权；需 API Key / Token。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://cloud.tencent.com/developer/mcp/server/11722)<br>目录收录；页面待复核 |
| <a id="service-github"></a>[GitHub](https://github.com/github/github-mcp-server) | MCP<br>目录标注官方 | 访问代码仓库、Issue、PR 与工作流。 | 需要账号授权并限制工具集；读权限不等于写权限。 未安装或调用实测。 | [来源](https://github.com/github/github-mcp-server) · [接入文档](https://github.com/github/github-mcp-server)<br>仓库文档已读取 |
| <a id="service-gitlab"></a>[GitLab](https://docs.gitlab.com/user/model_context_protocol/mcp_server/) | MCP<br>目录标注官方 | 操作 GitLab 项目、Issue 与合并请求。 | 版本、套餐、实例配置和认证要求以官方文档为准。 未安装或调用实测。 | [来源](https://docs.gitlab.com/user/model_context_protocol/mcp_server/) · [接入文档](https://docs.gitlab.com/user/model_context_protocol/mcp_server/)<br>页面可读取 |

[返回目录](#目录)

<a id="cloud"></a>

## 云平台与部署

| 软件／工具 | 形态与提供方 | 用途 | 接入条件与边界 | 来源与读取情况 |
| --- | --- | --- | --- | --- |
| <a id="service-aliyun"></a>[阿里云](https://help.aliyun.com/zh/openapi/user-guide/openapi-mcp-server-guide) | MCP · Skill<br>目录标注官方 | 通过 MCP 与官方 Skill 查询、诊断和管理云资源。 | 需账号授权。 可能涉及订单、支付或付费资源，接入前核对具体工具。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/aliyun/alibabacloud-aiops-skills)<br>页面可读取 |
| <a id="service-tencent-cloud"></a>[腾讯云](https://cloud.tencent.com/document/product/1278/131433) | Skill · CLI<br>目录标注官方 | 云资源查询与管理。 | 需账号授权。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://cloud.tencent.com/document/product/1278/131433)<br>目录收录；页面待复核 |
| <a id="service-huawei-cloud"></a>[华为云](https://github.com/huaweicloud/huaweicloud-mcp) | MCP · Skill<br>目录标注官方 | 云资源查询与管理。 | 需账号授权；需 API Key / Token。 可能涉及订单、支付或付费资源，接入前核对具体工具。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/huaweicloud/huaweicloud-mcp/tree/main/server/mcp_server_rfs)<br>仓库文档已读取 |
| <a id="service-volcengine"></a>[火山引擎](https://github.com/volcengine/mcp-server) | MCP · Skill · CLI<br>目录标注官方 | 通过 MCP、ve CLI 与产品 Skill 查询、诊断、部署和管理云资源。 | 需账号授权；需 API Key / Token。 可能涉及订单、支付或付费资源，接入前核对具体工具。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/volcengine/volcengine-cli)<br>仓库文档已读取 |
| <a id="service-baidu-cloud"></a>[百度智能云](https://ai.baidu.com/ai-doc/REFERENCE/mm9tjwod0) | MCP · Skill<br>目录标注官方 | 通过 MCP 与 Skill 使用文字识别、文档解析、搜索、图像和语音能力。 | 需账号授权；需 API Key / Token。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://ai.baidu.com/ai-doc/REFERENCE/mm9tjwod0)<br>页面可读取 |
| <a id="service-qiniu"></a>[七牛云](https://github.com/qiniu/qiniu-mcp-server) | MCP<br>目录标注官方 | 对象存储读写、图片处理、CDN 刷新预取与直播管理。 | 需账号授权；需 API Key / Token。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://developer.qiniu.com/kodo/12914/mcp-aimodel-kodo)<br>仓库文档已读取 |
| <a id="service-edgeone-makers"></a>[腾讯 EdgeOne Makers](https://edgeone.cloud.tencent.com/pages/document/173172415568367616) | MCP · Skill · CLI<br>目录标注官方 | 部署静态网站、全栈应用与 Agent 项目，并生成公开访问链接。 | 需账号授权。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://edgeone.cloud.tencent.com/pages/document/173172415568367616)<br>页面可读取 |
| <a id="service-sealos"></a>[Sealos](https://sealos.io/docs/AI/mcp/) | MCP<br>目录标注官方 | 创建开发环境，管理数据库，查询账单、性能监控与日志。 | 需账号授权。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://sealos.io/docs/AI/mcp/)<br>页面可读取 |
| <a id="service-rongcloud"></a>[融云](https://github.com/rongcloud/rongcloud-server-mcp-python) | MCP<br>目录标注官方 | 管理即时通讯用户与群组，发送消息并查询聊天记录。 | 需 API Key / Token。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/rongcloud)<br>仓库文档已读取 |
| <a id="service-cloudbase"></a>[腾讯云开发 CloudBase](https://docs.cloudbase.net/ai/cloudbase-ai-toolkit/) | MCP · Skill · CLI<br>目录标注官方 | 管理云数据库、云函数、存储和应用部署，并提供开发工作流。 | 需账号授权。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/TencentCloudBase/CloudBase-AI-ToolKit)<br>页面可读取 |
| <a id="service-dnspod"></a>[腾讯 DNSPod](https://cloud.tencent.com/developer/mcp/server/11743) | MCP<br>目录标注官方 | 查询与管理 DNS 域名，读取解析记录和解析用量。 | 需账号授权；需 API Key / Token。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://cloud.tencent.com/developer/mcp/server/11743)<br>目录收录；页面待复核 |
| <a id="service-tencent-cos"></a>[腾讯云对象存储 COS](https://github.com/Tencent/cos-mcp) | MCP<br>目录标注官方 | 上传、下载和检索云端文件，处理图片、视频与文档。 | 需账号授权；需 API Key / Token。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://cloud.tencent.com/developer/mcp/server/11472)<br>仓库文档已读取 |
| <a id="service-xfyun"></a>[讯飞云](https://www.xfyun.cn/xfyun-cli/doc) | Skill · CLI<br>目录标注官方 | 管理讯飞应用与用量，调用语音、OCR、翻译、图片和数字人等能力。 | 需账号授权。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://www.xfyun.cn/xfyun-cli/doc)<br>页面可读取 |
| <a id="service-aliyun-bailian"></a>[阿里云百炼](https://docs.agent.bailian.aliyun.com/en/bailian-cli/getting-started/installation) | Skill · CLI<br>目录标注官方 | 调用图像、视频等模型能力，管理百炼应用、任务和平台资源。 | 需账号授权。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://docs.agent.bailian.aliyun.com/en/bailian-cli/getting-started/installation)<br>页面可读取 |
| <a id="service-aliyun-oss"></a>[阿里云对象存储 OSS](https://help.aliyun.com/zh/oss/developer-reference/oss-mcp-server-alpha) | MCP<br>目录标注官方 | 通过 MCP 查询 OSS 存储空间列表、属性、容量与文件数量。 | 需账号授权；需 API Key / Token。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://help.aliyun.com/zh/oss/developer-reference/oss-mcp-server-alpha)<br>页面可读取 |
| <a id="service-aliyun-pai-dlc"></a>[阿里云 PAI-DLC](https://skills.aliyun.com/skills/alibabacloud-pai-dlc-job) | Skill<br>目录标注官方 | 创建、查询、更新和停止分布式训练任务，查看日志、事件与计算健康检查。 | 需账号授权。 可能涉及订单、支付或付费资源，接入前核对具体工具。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://raw.githubusercontent.com/aliyun/alibabacloud-aiops-skills/master/skills/aiml/learn/alibabacloud-pai-dlc-job/SKILL.md)<br>目录收录；页面待复核 |
| <a id="service-cloudflare"></a>[Cloudflare](https://github.com/cloudflare/mcp) | MCP<br>官方 | 管理 Workers、KV、R2、D1 等 Cloudflare 服务。 | 需要账号授权；不同服务器开放不同资源权限。 广泛 API 访问优先使用新服务器；旧仓库中部分专用服务器已弃用。 | [来源](https://github.com/cloudflare/mcp-server-cloudflare) · [接入文档](https://github.com/cloudflare/mcp)<br>仓库文档已读取 |
| <a id="service-google-mcp"></a>[Google／Google Cloud](https://github.com/google/mcp) | MCP<br>目录标注官方 | 汇总 Google 官方远程与本地 MCP 服务及接入示例。 | 这是官方服务集合；需按具体产品启用 API 和认证。 未安装或调用实测。 | [来源](https://github.com/google/mcp) · [接入文档](https://github.com/google/mcp)<br>仓库文档已读取 |
| <a id="service-azure"></a>[Microsoft／Azure](https://github.com/microsoft/mcp) | MCP<br>目录标注官方 | 连接 Azure 等 Microsoft 服务的 MCP 实现集合。 | 需要对应租户、订阅与角色权限。 未安装或调用实测。 | [来源](https://github.com/microsoft/mcp) · [接入文档](https://github.com/microsoft/mcp)<br>仓库文档已读取 |

[返回目录](#目录)

<a id="data"></a>

## 数据库与数据工具

| 软件／工具 | 形态与提供方 | 用途 | 接入条件与边界 | 来源与读取情况 |
| --- | --- | --- | --- | --- |
| <a id="service-greptimedb"></a>[GreptimeDB](https://docs.greptime.cn/user-guide/integrations/mcp/) | MCP · Skill<br>目录标注官方 | 查询和分析时序、日志与链路数据，并可按配置管理数据流水线。 | 授权与费用请核对接入文档。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://docs.greptime.cn/user-guide/integrations/mcp/)<br>页面可读取 |
| <a id="service-milvus"></a>[Milvus／Zilliz](https://milvus.io/docs/milvus_and_mcp.md) | MCP<br>目录标注官方 | 检索向量数据，查询数据库结构，并管理集合和数据。 | 授权与费用请核对接入文档。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/zilliztech/mcp-server-milvus)<br>页面可读取 |
| <a id="service-tidb"></a>[TiDB](https://docs.pingcap.com/zh/ai/tidb-mcp-claude-desktop/) | MCP<br>目录标注官方 | 用自然语言查询和修改数据库，管理表结构与数据库用户。 | 授权与费用请核对接入文档。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://docs.pingcap.com/zh/ai/tidb-mcp-claude-desktop/)<br>页面可读取 |
| <a id="service-dolphindb"></a>[DolphinDB](https://docs.dolphindb.cn/zh/mcp/mcp_use_guide.html) | MCP<br>目录标注官方 | 把数据库函数接为 MCP 工具，执行数据分析、指标选股和策略回测。 | 需账号授权。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://docs.dolphindb.cn/zh/mcp/mcp_use_guide.html)<br>页面可读取 |
| <a id="service-tencent-wedata"></a>[腾讯 WeData 指标语义层](https://cloud.tencent.com/developer/mcp/server/11763) | MCP<br>目录标注官方 | 通过企业元数据与语义层检索数据资产和查询业务数据。 | 需账号授权；需 API Key / Token；需申请开通。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://cloud.tencent.com/document/product/1267/126220)<br>目录收录；页面待复核 |
| <a id="service-volc-bytehouse"></a>[火山引擎 ByteHouse](https://github.com/volcengine/mcp-server/tree/main/server/mcp_server_bytehouse) | MCP<br>目录标注官方 | 查询数据库与表结构，执行数据查询及 DML、DDL 语句。 | 需账号授权；需 API Key / Token。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/volcengine/mcp-server/tree/main/server/mcp_server_bytehouse)<br>仓库文档已读取 |
| <a id="service-aliyun-dms"></a>[阿里云 DMS Agent 数据网关](https://help.aliyun.com/zh/dms/use-cases/migrate-from-dms-mcp-to-agent-data-gateway-mcp) | MCP<br>目录标注官方 | 发现数据库资产、查询权限与知识，按授权执行 SQL。 | 需账号授权。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://help.aliyun.com/zh/dms/use-cases/migrate-from-dms-mcp-to-agent-data-gateway-mcp)<br>页面可读取 |
| <a id="service-oceanbase"></a>[OceanBase](https://github.com/oceanbase/awesome-oceanbase-mcp/tree/main/src/oceanbase_mcp_server) | MCP<br>目录标注官方 | 执行数据库 SQL，查询租户与诊断信息，并支持全文、向量检索及可选记忆管理。 | 授权与费用请核对接入文档。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://www.oceanbase.com/docs/common-oceanbase-database-cn-1000000005282562)<br>仓库文档已读取 |
| <a id="service-tencent-postgresql"></a>[腾讯云数据库 PostgreSQL](https://developer.cloud.tencent.com/mcp/server/11830) | MCP · Skill<br>目录标注官方 | 查询与管理 PostgreSQL 云实例、数据库、备份及监控，并提供运维诊断 Skill。 | 需账号授权；需 API Key / Token。 可能涉及订单、支付或付费资源，接入前核对具体工具。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/TencentCloudCommunity/mcp-server/tree/main/src/postgres/skills)<br>页面可读取 |
| <a id="service-tencent-vectordb"></a>[腾讯云向量数据库 VectorDB](https://cloud.tencent.com/developer/mcp/server/11771) | MCP<br>目录标注官方 | 查询向量数据库实例列表、安全组和维护时间窗。 | 需账号授权；需 API Key / Token。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://cloud.tencent.com/developer/mcp/server/11771)<br>目录收录；页面待复核 |
| <a id="service-tencent-ckafka"></a>[腾讯云消息队列 CKafka](https://cloud.tencent.com/developer/mcp/server/11776) | MCP<br>目录标注官方 | 查询 CKafka 主题、消息、消费分组及实例信息。 | 需账号授权；需 API Key / Token。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://cloud.tencent.com/developer/mcp/server/11776)<br>目录收录；页面待复核 |
| <a id="service-tencent-redis"></a>[腾讯云数据库 Redis](https://cloud.tencent.com/developer/mcp/server/11755) | MCP<br>目录标注官方 | 查询 Redis 实例、备份和慢日志，创建实例及管理参数与安全组。 | 需账号授权；需 API Key / Token。 可能涉及订单、支付或付费资源，接入前核对具体工具。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://cloud.tencent.com/developer/mcp/server/11755)<br>目录收录；页面待复核 |
| <a id="service-aliyun-rds-copilot"></a>[阿里云 RDS Copilot](https://skills.aliyun.com/skills/alibabacloud-rds-copilot) | Skill<br>目录标注官方 | 查询 RDS 运维知识、SQL 优化建议和故障诊断结果。 | 需账号授权。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://raw.githubusercontent.com/aliyun/alibabacloud-aiops-skills/master/skills/database/rds/alibabacloud-rds-copilot/SKILL.md)<br>目录收录；页面待复核 |
| <a id="service-aliyun-dataworks"></a>[阿里云 DataWorks](https://skills.aliyun.com/skills/alibabacloud-dataworks-datastudio-develop) | Skill<br>目录标注官方 | 创建、配置和发布数据开发节点与工作流，管理资源和 UDF。 | 需账号授权。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://raw.githubusercontent.com/aliyun/alibabacloud-aiops-skills/master/skills/analyticscomputing/dide/alibabacloud-dataworks-datastudio-develop/SKILL.md)<br>目录收录；页面待复核 |
| <a id="service-aliyun-lindorm"></a>[阿里云 Lindorm](https://skills.aliyun.com/skills/alibabacloud-lindorm-agent-skill) | Skill<br>目录标注官方 | 管理多模数据库实例，分析监控、性能和连接问题，辅助 SQL 与检索开发。 | 需账号授权。 可能涉及订单、支付或付费资源，接入前核对具体工具。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://raw.githubusercontent.com/aliyun/alibabacloud-aiops-skills/master/skills/database/hitsdb/alibabacloud-lindorm-agent-skill/SKILL.md)<br>目录收录；页面待复核 |
| <a id="service-supabase"></a>[Supabase](https://github.com/supabase/mcp) | MCP<br>目录标注官方 | 查询和管理项目、数据库、日志及 Edge Functions。 | 需要授权；建议先限定项目与只读范围。 未安装或调用实测。 | [来源](https://github.com/supabase/mcp) · [接入文档](https://github.com/supabase/mcp)<br>仓库文档已读取 |
| <a id="service-neon"></a>[Neon](https://github.com/neondatabase/mcp-server-neon) | MCP<br>目录标注官方 | 管理 Postgres 项目、分支和数据库。 | 需要 Neon 账号授权；数据库写入与分支操作需分别判断。 未安装或调用实测。 | [来源](https://github.com/neondatabase/mcp-server-neon) · [接入文档](https://github.com/neondatabase/mcp-server-neon)<br>仓库文档已读取 |
| <a id="service-mongodb"></a>[MongoDB／Atlas](https://github.com/mongodb-js/mongodb-mcp-server) | MCP<br>目录标注官方 | 查询 MongoDB 数据并连接 Atlas 管理能力。 | 需连接凭据及数据库权限；可用工具随配置变化。 未安装或调用实测。 | [来源](https://github.com/mongodb-js/mongodb-mcp-server) · [接入文档](https://github.com/mongodb-js/mongodb-mcp-server)<br>仓库文档已读取 |
| <a id="service-redis"></a>[Redis](https://github.com/redis/mcp-redis) | MCP<br>目录标注官方 | 通过 MCP 读取和操作 Redis 数据。 | 需要 Redis 连接信息，写入命令会改变数据。 未安装或调用实测。 | [来源](https://github.com/redis/mcp-redis) · [接入文档](https://github.com/redis/mcp-redis)<br>仓库文档已读取 |
| <a id="service-database-toolbox"></a>[MCP Toolbox for Databases](https://github.com/googleapis/mcp-toolbox) | MCP<br>目录标注官方 | 为多种 SQL 与 NoSQL 数据源配置可调用工具。 | 需要配置数据源与工具；不是所有数据库自动获得统一权限。 未安装或调用实测。 | [来源](https://github.com/googleapis/mcp-toolbox) · [接入文档](https://github.com/googleapis/mcp-toolbox)<br>仓库文档已读取 |

[返回目录](#目录)

<a id="observe"></a>

## 日志、监控与分析

| 软件／工具 | 形态与提供方 | 用途 | 接入条件与边界 | 来源与读取情况 |
| --- | --- | --- | --- | --- |
| <a id="service-tencent-cls"></a>[腾讯云日志服务 CLS](https://cloud.tencent.com/document/product/614/118699) | MCP<br>目录标注官方 | 搜索和分析日志、查询监控指标与告警记录。 | 需账号授权；需 API Key / Token。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/Tencent/cls-mcp-server)<br>目录收录；页面待复核 |
| <a id="service-aliyun-sls"></a>[阿里云日志服务 SLS](https://help.aliyun.com/en/sls/sls-mcp-server) | MCP<br>目录标注官方 | 检索日志项目与 LogStore，查询分析日志并诊断告警。 | 需账号授权。 主要为查询；部分 CLI / Skill 可能有不同能力。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://help.aliyun.com/en/sls/sls-mcp-server)<br>页面可读取 |
| <a id="service-sentry"></a>[Sentry](https://github.com/getsentry/sentry-mcp) | MCP<br>目录标注官方 | 查询错误、Issue 和诊断上下文。 | 需要组织与项目授权。 未安装或调用实测。 | [来源](https://github.com/getsentry/sentry-mcp) · [接入文档](https://github.com/getsentry/sentry-mcp)<br>仓库文档已读取 |
| <a id="service-posthog"></a>[PostHog](https://posthog.com/docs/model-context-protocol) | MCP<br>官方 | 查询产品分析、功能开关和错误跟踪信息。 | 需要项目授权，部分工具可修改配置。 旧 PostHog/mcp 仓库已归档；实现迁入 PostHog 主仓库 services/mcp。 | [来源](https://github.com/PostHog/mcp) · [接入文档](https://posthog.com/docs/model-context-protocol)<br>页面可读取 |
| <a id="service-google-analytics"></a>[Google Analytics](https://github.com/googleanalytics/google-analytics-mcp) | MCP<br>目录标注官方 | 读取 Analytics 属性、报表与分析数据。 | 需要 Google 认证和对应属性访问权限。 未安装或调用实测。 | [来源](https://github.com/googleanalytics/google-analytics-mcp) · [接入文档](https://github.com/googleanalytics/google-analytics-mcp)<br>仓库文档已读取 |

[返回目录](#目录)

<a id="browser"></a>

## 浏览器与自动化

| 软件／工具 | 形态与提供方 | 用途 | 接入条件与边界 | 来源与读取情况 |
| --- | --- | --- | --- | --- |
| <a id="service-capybrowser"></a>[百智云浏览器](https://capybrowser.app.baizhi.cloud/docs/installation.md) | MCP · Skill<br>目录标注官方 | 创建和管理云端浏览器运行与存档，配合 CDP 操作网页。 | 需 API Key / Token；会员或付费条件。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://capybrowser.app.baizhi.cloud/docs/installation.md)<br>页面可读取 |
| <a id="service-volc-browser-use"></a>[火山引擎 veFaaS Browser-Use](https://github.com/volcengine/mcp-server/tree/main/server/mcp_server_vefaas_browser_use) | MCP<br>目录标注官方 | 发起云端浏览器操作任务，查询任务状态和结果。 | 需账号授权。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://github.com/volcengine/mcp-server/tree/main/server/mcp_server_vefaas_browser_use)<br>仓库文档已读取 |
| <a id="service-playwright"></a>[Playwright](https://github.com/microsoft/playwright-mcp) | MCP<br>目录标注官方 | 通过浏览器状态操作网页并执行自动化流程。 | 需要浏览器环境；通用浏览器操作不等于平台官方 API。 未安装或调用实测。 | [来源](https://github.com/microsoft/playwright-mcp) · [接入文档](https://github.com/microsoft/playwright-mcp)<br>仓库文档已读取 |
| <a id="service-chrome-devtools"></a>[Chrome DevTools](https://github.com/ChromeDevTools/chrome-devtools-mcp) | MCP<br>目录标注官方 | 检查页面、调试网络和分析浏览器性能。 | 需要 Chrome 调试环境；慎选连接的浏览器会话。 未安装或调用实测。 | [来源](https://github.com/ChromeDevTools/chrome-devtools-mcp) · [接入文档](https://github.com/ChromeDevTools/chrome-devtools-mcp)<br>仓库文档已读取 |

[返回目录](#目录)

<a id="home"></a>

## 智能家居与物联网

| 软件／工具 | 形态与提供方 | 用途 | 接入条件与边界 | 来源与读取情况 |
| --- | --- | --- | --- | --- |
| <a id="service-esp-rainmaker"></a>[乐鑫 ESP RainMaker](https://mcp.espressif.com/) | MCP<br>目录标注官方 | 查询和控制物联网设备，设置设备参数并管理自动化日程。 | 需账号授权。 含写入或配置变更，需核对工具权限。 | [来源](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json) · [接入文档](https://mcp.espressif.com/)<br>页面可读取 |
| <a id="service-mijia"></a>[小米米家](https://github.com/handsomejustin/mijia-control) | MCP<br>社区 | 把米家设备控制接入 MCP 与 HomeKit。 | 需要小米账号登录及设备权限；控制命令会改变真实设备状态。 未安装或调用实测。 | [来源](https://github.com/handsomejustin/mijia-control) · [接入文档](https://github.com/handsomejustin/mijia-control)<br>仓库文档已读取 |
| <a id="service-home-assistant"></a>[Home Assistant](https://www.home-assistant.io/integrations/mcp_server/) | MCP<br>目录标注官方 | 将授权暴露的智能家居实体提供给 MCP 客户端。 | 需要运行 Home Assistant 并明确开放哪些设备。 未安装或调用实测。 | [来源](https://www.home-assistant.io/integrations/mcp_server/) · [接入文档](https://www.home-assistant.io/integrations/mcp_server/)<br>页面可读取 |

[返回目录](#目录)

## 维护

编辑 `data/software-integrations.json` 后运行 `python3 scripts/build_integrations.py`；用 `--check` 检查生成页是否同步。

同一入口去重；同一个软件的官方与社区实现可分别收录。新记录必须注明类型、提供方、用途、接入条件、公开来源、来源日期和读取情况。不要把搜索摘要、目录标注或安装成功改写成实际调用通过。

本页及数据中的上游材料遵循 [SOURCES.md](SOURCES.md) 所列许可；尤其保留 awesome-agent-mcp 的 MIT 版权声明。所链接软件各自适用其许可证和服务条款。
