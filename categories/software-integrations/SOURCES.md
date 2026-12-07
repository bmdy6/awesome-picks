# 来源、范围与许可

本专题按使用场景整理软件的 MCP、CLI 和 Skill 入口。整理日期为 2026-12-07，记录的是公开文档和仓库线索，不是这些软件的运行验收报告。

## 覆盖范围

- 国内厂商：展开 awesome-agent-mcp 的完整公开数据，不仅收首页显示的条目。其 21 条 `rejected` 记录因为维护者收紧“上市集团／头部厂商”收录范围而不展示，不代表 MCP 失效；本专题不采用该厂商规模限制。
- 国内社区：补充大众点评、小红书、微信、B站、微博、豆瓣、闲鱼、拼多多、12306、金融数据、论文与智能家居等实现。
- 国际常用软件：补充办公协作、设计、开发、数据库、搜索、云服务和支付入口。
- 聚合目录单独列类。只有 CLI 或 Skill 的记录明确标注，不冒充 MCP。一个软件的不同实现可能占多条记录，不把记录数称为软件数。

未逐项展开全球目录中的所有长尾服务，不把只提供普通 HTTP API 的产品标成 MCP，也不把未找到实现写成“不存在”。若要继续扩充，可从下面的目录补充具体使用场景。

## 主要目录

| 来源 | 本次用途 | 版本／日期 |
| --- | --- | --- |
| [guanmo-ai/awesome-agent-mcp](https://github.com/guanmo-ai/awesome-agent-mcp) | 国内服务名称、功能摘要、接入形态、授权条件和公开文档链接；数据按本专题分类转换 | [数据快照](https://github.com/guanmo-ai/awesome-agent-mcp/blob/95702f3b1cf610336ccd885090fcac251ece912a/data/services.json)，上游标注 2026-11-05 |
| [zackchewa/awesome-china-mcp](https://github.com/zackchewa/awesome-china-mcp) | 发现国内社区实现与厂商接入线索，随后读取具体仓库；仅有 API 的历史空缺表不作为 MCP 导入 | [README 快照](https://github.com/zackchewa/awesome-china-mcp/blob/2fc9cb5efe2b6a2079dda25f7b20984e963eab07/README.md) |
| [VoltAgent/official-mcp-servers](https://github.com/VoltAgent/official-mcp-servers) | 发现常见国际软件，另行撰写中文用途与接入边界，并核对原始入口 | [README 快照](https://github.com/VoltAgent/official-mcp-servers/blob/1feb8c9a123dae045feb1f5ceacc0b1a4bcd226b/README.md) |
| 各条目的供应商文档和 GitHub README | 记录能否取得公开正文；发现迁移或弃用提示时改指当前文档 | 每条的 `source`、`documentation`、`source_date` 与 `checked_at` 见 JSON |

## 核对方式

发现使用 research MCP 的 GitHub 和 Exa 渠道。完整目录超过工具正文返回上限时，通过 GitHub API 读取原始文件。批量检查公开页面和仓库 README，不登录产品、不运行安装脚本、不调用交易或写入工具。

“仓库文档已读取”表示成功取得仓库说明；“页面可读取”表示取得带实际文本的公开页面。动态页面、拦截、超时、无法确认正文的入口标记为“目录收录；页面待复核”。HTTP 200、README 声称支持或目录的官方标签，都不是运行成功、安全保证或免费使用的证据。表格能力说明沿用公开资料，未逐项源码审计。

`source_date` 是来源自身的核对日期或本次独立读取日期，`checked_at` 是本专题检查日期。不要把前者统一改为今天。未来维护时应逐项复核，不能只更新总日期。

## 许可与致谢

本专题复用了 **guanmo-ai/awesome-agent-mcp** 的公开结构化数据及部分简短描述，并重新分类、增补、注明读取状态。该部分沿用 MIT License，完整版权与许可声明见 [LICENSE-awesome-agent-mcp.txt](LICENSE-awesome-agent-mcp.txt)。本仓库根目录 CC0 声明不替代这部分上游许可。

**zackchewa/awesome-china-mcp** 的目录采用 [CC0-1.0](https://github.com/zackchewa/awesome-china-mcp/blob/2fc9cb5efe2b6a2079dda25f7b20984e963eab07/LICENSE)。其他目录只用于发现公开入口；本专题没有复制其整份列表、截图、配置包或长篇说明。各软件、文档与 API 的许可证及服务条款分别适用。
