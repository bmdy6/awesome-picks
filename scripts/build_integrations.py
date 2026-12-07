#!/usr/bin/env python3
"""Validate the software catalog and generate its categorized Markdown page."""
import argparse
from collections import Counter
from datetime import date
from html import escape
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data/software-integrations.json'
TARGET = ROOT / 'categories/software-integrations/README.md'
TYPES = ('MCP', 'CLI', 'Skill', '目录')
PROVIDERS = ('官方', '目录标注官方', '社区')
VERIFICATIONS = ('仓库文档已读取', '页面可读取', '目录收录；页面待复核', '仓库已归档')
FIELDS = {'id', 'name', 'category', 'types', 'provider', 'url', 'summary',
          'requirements', 'limitations', 'source', 'source_date',
          'documentation', 'verification', 'checked_at'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def public_url(value):
    try:
        p = urlsplit(value)
        return (p.scheme == 'https' and bool(p.hostname) and p.username is None
                and p.password is None and not any(c.isspace() or c in '<>"()' for c in value))
    except ValueError:
        return False


def normalized_url(value):
    # GitHub repository names and hosts are case insensitive; other paths are not.
    p = urlsplit(value)
    path = p.path.rstrip('/')
    if p.hostname.lower() == 'github.com':
        path = path.lower()
    return (p.hostname.lower(), path, p.query, p.fragment)


def validate(data):
    require(isinstance(data, dict) and set(data) == {'updated_at', 'categories', 'services'}, 'invalid catalog fields')
    date.fromisoformat(data['updated_at'])
    require(isinstance(data['categories'], dict) and data['categories'], 'missing categories')
    for slug, name in data['categories'].items():
        require(re.fullmatch(r'[a-z][a-z0-9-]*', slug) is not None, 'invalid category slug')
        require(isinstance(name, str) and name.strip(), 'invalid category name')
    require(isinstance(data['services'], list) and data['services'], 'missing services')
    ids, urls = set(), set()
    for s in data['services']:
        require(isinstance(s, dict) and set(s) == FIELDS, 'invalid entry fields')
        for key in FIELDS - {'types'}:
            require(isinstance(s[key], str) and s[key].strip() and len(s[key].splitlines()) == 1,
                    f'invalid text: {key}')
        require(re.fullmatch(r'[a-z][a-z0-9-]*', s['id']) is not None, 'invalid id')
        require(s['id'] not in ids, f'duplicate id: {s["id"]}')
        ids.add(s['id'])
        require(s['category'] in data['categories'], f'invalid category: {s["id"]}')
        require(isinstance(s['types'], list) and s['types'] and all(t in TYPES for t in s['types']), 'invalid types')
        require(len(s['types']) == len(set(s['types'])), 'duplicate type')
        require(('目录' not in s['types'] or s['types'] == ['目录'])
                and (s['category'] == 'directories') == (s['types'] == ['目录']), 'directory type/category mismatch')
        require(s['provider'] in PROVIDERS, 'invalid provider')
        require(s['verification'] in VERIFICATIONS, 'invalid verification')
        for field in ('url', 'source', 'documentation'):
            require(public_url(s[field]), f'invalid URL: {s["id"]} {field}')
        canonical = normalized_url(s['url'])
        require(canonical not in urls, f'duplicate URL: {s["url"]}')
        urls.add(canonical)
        for field in ('source_date', 'checked_at'):
            day = date.fromisoformat(s[field])
            require(day <= date.fromisoformat(data['updated_at']), f'date beyond catalog: {s["id"]}')
    require(set(data['categories']) == {s['category'] for s in data['services']}, 'empty category')


def counts(services):
    result = Counter(t for s in services for t in s['types'])
    return {t: result[t] for t in TYPES}


def cell(value):
    return escape(value, quote=False).replace('|', '&#124;').replace('[', '&#91;').replace(']', '&#93;')


def render(data):
    validate(data)
    services = data['services']
    count = counts(services)
    links = Counter(s['verification'] for s in services)
    lines = ['# 软件与生活服务接入：MCP、CLI 与 Skill', '',
             '[返回 Awesome Picks](../../README.md) · [结构化数据](../../data/software-integrations.json) · [来源与许可](SOURCES.md)', '',
             '按“想用哪个软件、做什么事”查找接入方式。优先覆盖国内日常软件，同时补充常见国际办公、开发与云服务。', '',
             f'整理日期：**{data["updated_at"]}**。共 **{len(services)} 条记录、{len(data["categories"])} 类**，其中服务／工具 {len(services) - count["目录"]} 条、聚合目录 {count["目录"]} 条。', '',
             f'形态覆盖：**MCP {count["MCP"]} · CLI {count["CLI"]} · Skill {count["Skill"]}**。一条记录可有多个形态，不能相加当成服务数量；不同实现可能面向同一个软件。', '',
             '本清单是收藏与接入导航，**未逐项安装、登录或调用实测**。它不是“装一次就能使用所有软件”的平台，也不声称覆盖全球全部 MCP。', '',
             '- **MCP**：有对应服务器或产品接入；**CLI**：命令行程序；**Skill**：Agent 使用步骤或技能包。只有 CLI／Skill 的条目不计入 MCP 数量。',
             '- **官方**：有直接官方来源；**目录标注官方**：供应商身份沿用引用目录，未逐条独立认证；**社区**：第三方实现。目录维护者不等于软件厂商。',
             '- **仓库文档已读取／页面可读取**：此次取得公开内容，页面可读取不等于能力已验证；**页面待复核**：被拦截、动态页面、超时或未取到有效正文，保留目录线索，不宣称服务失效。',
             '- 登录、API Key、会员、商家身份和组织管理员权限因服务而异；“有 MCP”不等于个人免费可用。', '',
             '瑞幸、麦当劳等消费服务与美团、拼多多商家接口分开描述。下单、付款、发消息、发布内容和数据库写入，仍需针对具体操作授权。', '',
             '<a id="目录"></a>', '', '## 目录', '']
    for slug, name in data['categories'].items():
        rows = [s for s in services if s['category'] == slug]
        n = sum('MCP' in s['types'] for s in rows)
        lines.append(f'- [{name}](#{slug})（{len(rows)} 条，MCP {n}）')
    lines += ['', '## 文档读取情况', '',
              '以下只统计公开文档读取，不表示接口连通、账号授权或生产可用性。每条记录的来源日期与本轮整理日期分开保留在 JSON 中。', '',
              '| 情况 | 条数 |', '| --- | --- |']
    lines += [f'| {state} | {links[state]} |' for state in VERIFICATIONS]
    lines += ['']
    for slug, name in data['categories'].items():
        lines += [f'<a id="{slug}"></a>', '', f'## {name}', '',
                  '| 软件／工具 | 形态与提供方 | 用途 | 接入条件与边界 | 来源与读取情况 |',
                  '| --- | --- | --- | --- | --- |']
        for s in (s for s in services if s['category'] == slug):
            lines.append(f'| <a id="service-{s["id"]}"></a>[{cell(s["name"])}]({s["url"]}) '
                         f'| {" · ".join(s["types"])}<br>{s["provider"]} '
                         f'| {cell(s["summary"])} '
                         f'| {cell(s["requirements"])} {cell(s["limitations"])} '
                         f'| [来源]({s["source"]}) · [接入文档]({s["documentation"]})<br>{s["verification"]} |')
        lines += ['', '[返回目录](#目录)', '']
    lines += ['## 维护', '',
              '编辑 `data/software-integrations.json` 后运行 `python3 scripts/build_integrations.py`；用 `--check` 检查生成页是否同步。', '',
              '同一入口去重；同一个软件的官方与社区实现可分别收录。新记录必须注明类型、提供方、用途、接入条件、公开来源、来源日期和读取情况。不要把搜索摘要、目录标注或安装成功改写成实际调用通过。', '',
              '本页及数据中的上游材料遵循 [SOURCES.md](SOURCES.md) 所列许可；尤其保留 awesome-agent-mcp 的 MIT 版权声明。所链接软件各自适用其许可证和服务条款。', '']
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    try:
        content = render(json.loads(DATA.read_text(encoding='utf-8')))
        if args.check:
            require(TARGET.exists() and TARGET.read_text(encoding='utf-8') == content,
                    'catalog page differs; run python3 scripts/build_integrations.py')
        else:
            TARGET.parent.mkdir(parents=True, exist_ok=True)
            TARGET.write_text(content, encoding='utf-8')
    except (ValueError, TypeError, KeyError) as exc:
        print(f'Validation failed: {exc}', file=sys.stderr)
        return 1
    print('Software integrations and generated page OK')
    return 0


if __name__ == '__main__':
    sys.exit(main())
