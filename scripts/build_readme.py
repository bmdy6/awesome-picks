#!/usr/bin/env python3
"""Validate repos.yaml and generate README. Requires PyYAML 6.0.3."""
import argparse
from collections import Counter
from datetime import date
from html import escape
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
TIERS = ('精选', '值得看', '看过没选')
STATUSES = ('在用', '试过', '收藏')
SECTIONS = {
    'Agent 与编程工作台': ('agents', ('编程助手与会话工作台', '运行时与多 Agent 编排', '工程技能与上下文管理')),
    '知识检索与学习': ('knowledge', ('文档知识库与 RAG', '搜索与信息采集', '代码检索与理解', '课程教材与学习工具')),
    '工程工具与基础设施': ('engineering', ('评测、可观测与安全', '模型推理、路由与接口', '开发协作与命令行')),
    '自动化与集成': ('automation', ('浏览器与网页操作', '桌面、移动与虚拟机', '平台接口与集成')),
    '设计与前端': ('frontend', ('设计规范与审查', '原型与基础组件', '交互动效与图表', '预览与验收')),
    '内容创作与媒体': ('media', ('图片与视觉素材', '视频制作与音频', '3D、CAD 与引擎集成', '内容研究、排版与发布')),
    '个人应用与生活': ('life', ('写作翻译与日常效率', '求职、任务与家庭管理', '健康、金融与生活参考', '电商运营与交付')),
    '游戏与趣味': ('games', ('游戏开发与 AI 世界', '桌宠与角色互动', '娱乐内容与资源')),
}
# Keep links to the previous twelve top-level sections useful after regrouping.
LEGACY_ANCHORS = {
    'agents': (1, 2), 'knowledge': (3, 9), 'engineering': (4, 5),
    'automation': (6,), 'frontend': (7,), 'media': (8,),
    'life': (10, 12), 'games': (11,),
}


def single_line_text(value):
    return isinstance(value, str) and bool(value.strip()) and value.splitlines() == [value]


def public_https_url(value):
    try:
        parts = urlsplit(value)
        return parts.scheme == 'https' and bool(parts.hostname) and parts.username is None and not any(c.isspace() for c in value)
    except ValueError:
        return False


def validate(data):
    def require(condition, message):
        if not condition:
            raise ValueError(message)
    require(isinstance(data, dict) and set(data) == {'updated_at', 'repos', 'own_projects', 'sites'}, 'invalid top-level fields')
    require(isinstance(data['updated_at'], str), 'updated_at must be a date string')
    date.fromisoformat(data['updated_at'])
    seen = set()
    for group, fields in [('repos', {'repo', 'category', 'subcategory', 'tier', 'what', 'verdict', 'status'}), ('own_projects', {'repo', 'what'})]:
        require(isinstance(data[group], list) and data[group], f'{group} must be a nonempty list')
        for row in data[group]:
            optional = {'preview'} if group == 'repos' else set()
            require(isinstance(row, dict) and fields <= row.keys() <= fields | optional, f'{group}: invalid fields')
            require(all(single_line_text(row[field]) for field in fields), 'all required fields must be nonempty single-line strings')
            repo = row['repo']
            require(re.fullmatch(r'[A-Za-z0-9-]+/[A-Za-z0-9_.-]+', repo) is not None, f'invalid repo: {repo}')
            require(repo.lower() not in seen, f'duplicate repo: {repo}')
            seen.add(repo.lower())
            require(repo.lower() != 'eolix/photosuite', 'restricted repository')
            if group == 'repos':
                require(row['category'] in SECTIONS, f'invalid category: {repo}')
                require(row['subcategory'] in SECTIONS[row['category']][1], f'invalid subcategory: {repo}')
                require(row['tier'] in TIERS and row['status'] in STATUSES, f'invalid tier/status: {repo}')
                require(row['verdict'] != '收藏待试', f'missing reason: {repo}')
                require(row['what'] != row['verdict'], f'duplicate description/reason: {repo}')
                if 'preview' in row:
                    preview = row['preview']
                    require(isinstance(preview, dict) and set(preview) == {'image', 'url', 'alt', 'caption'}, f'invalid preview fields: {repo}')
                    require(all(single_line_text(value) for value in preview.values()), f'invalid preview text: {repo}')
                    require(all(public_https_url(preview[field]) for field in ('image', 'url')), f'invalid preview URL: {repo}')
            else:
                require(repo.startswith('bmdy6/'), 'own projects must belong to bmdy6')
    require(isinstance(data['sites'], list) and data['sites'], 'sites must be a nonempty list')
    seen_urls = set()
    for row in data['sites']:
        fields = {'name', 'url', 'style', 'what', 'x'}
        require(isinstance(row, dict) and fields <= row.keys() <= fields | {'homepage_ref'}, 'sites: invalid fields')
        require(all(single_line_text(row[f]) for f in row), f"sites: invalid text: {row.get('name')}")
        require(public_https_url(row['url']) and public_https_url(row['x']), f"sites: invalid URL: {row['name']}")
        require(row['url'].lower() not in seen_urls, f"duplicate site: {row['url']}")
        seen_urls.add(row['url'].lower())


def cell(text):
    return escape(text, quote=False).replace('|', '&#124;')


def table(rows):
    lines = ['| 项目 | 是什么 | 为什么收藏 | 状态 |', '| --- | --- | --- | --- |']
    for r in sorted(rows, key=lambda x: x['repo'].lower()):
        lines.append(f"| [{r['repo']}](https://github.com/{r['repo']}) | {cell(r['what'])} | {cell(r['verdict'])} | {r['status']} |")
    return lines


def starter_cards(repos):
    picks = ['stablyai/orca', 'NousResearch/hermes-agent', 'obra/superpowers',
             'farion1231/cc-switch', 'exa-labs/exa-mcp-server', 'Panniantong/Agent-Reach']
    selected = [next(r for r in repos if r['repo'] == name and r['tier'] == '精选') for name in picks]
    lines = ['## 从这几个开始', '', '<table>']
    for i in range(0, len(selected), 2):
        lines.append('<tr>')
        for row in selected[i:i + 2]:
            name = row['repo']
            lines.append(f'<td width="50%" valign="top"><a href="https://github.com/{name}"><img src="https://opengraph.githubassets.com/1/{name}" width="400" alt="{name} GitHub 仓库社交图"></a><br><strong><a href="https://github.com/{name}">{name}</a></strong> · {row["status"]}<br>{cell(row["what"])}</td>')
        lines.append('</tr>')
    return lines + ['</table>', '']


def project_previews(rows):
    lines = []
    for row in rows:
        preview = row.get('preview')
        if preview is None:
            continue
        image = escape(preview['image'])
        url = escape(preview['url'])
        alt = escape(preview['alt'])
        caption = cell(preview['caption'])
        name = escape(row['repo'])
        lines += [
            f'<p><a href="{url}"><img src="{image}" width="720" alt="{alt}"></a><br>',
            f'<strong><a href="{url}">{name}</a></strong> · {caption}</p>',
            '',
        ]
    return lines


def sites_section(sites):
    lines = ['<a id="sites"></a>', '', '## 好看的前端页面', '',
             '做页面时找灵感用的网站，按风格分组。效果多来自作者原帖或演示视频，不代表逐站实测。', '',
             '标 ★ 的是我的个人主页正在参考的，括号里是参考到哪一块。', '']
    for style in dict.fromkeys(r['style'] for r in sites):
        lines += [f'### {style}', '', '| 网站 | 亮点 | 来源 |', '| --- | --- | --- |']
        for r in (r for r in sites if r['style'] == style):
            star = f" ★（{cell(r['homepage_ref'])}）" if 'homepage_ref' in r else ''
            lines.append(f"| [{cell(r['name'])}]({r['url']}){star} | {cell(r['what'])} | [X 原帖]({r['x']}) |")
        lines.append('')
    return lines


def render(data):
    validate(data)
    repos = data['repos']
    tiers = Counter(r['tier'] for r in repos)
    lines = ['# Awesome Picks', '', '我的 GitHub 项目收藏，按主要用途分类，保留亮点、取舍和使用状态。', '',
             '- **精选**：有主动收藏、star、正面判断或有效试用记录。',
             '- **值得看**：有阅读、讨论或调研线索，折叠展示，尚未形成采用结论。',
             '- **看过没选**：集中放在文末，保留原场景中暂缓或不用的理由。', '',
             '主类和子类回答“用它做什么”；CLI、MCP、Skill 等形态不单独分主类。',
             '状态只用 **在用 / 试过 / 收藏**；阅读优先级与使用状态分别记录，收藏不代表已试用。',
             '“为什么收藏”优先保留已有判断；缺少判断时概括仓库 README 的客观亮点，不代表效果已经验证。', '',
             '外部项目按用途查找；[我自己的作品统一看 GitHub 主页](https://github.com/bmdy6)。', '',
             '## 目录', '']
    lines += [f'- [{category}](#{slug})' for category, (slug, _) in SECTIONS.items()]
    lines += ['- [软件与生活服务接入专题：MCP、CLI、Skill](categories/software-integrations/README.md)',
              '- [好看的前端页面](#sites)', '- [我自己的项目](#own-projects)',
              '- [看过没选](#not-selected)', '- [维护方式](#maintenance)', '',
              f"外部项目 **{len(repos)}** 个：精选 {tiers['精选']}、值得看 {tiers['值得看']}、看过没选 {tiers['看过没选']}。",
              f"另收好看的前端页面 **{len(data['sites'])}** 个。", f"整理日期：{data['updated_at']}。", '', *starter_cards(repos)]
    for category, (slug, subcategories) in SECTIONS.items():
        for number in LEGACY_ANCHORS[slug]:
            lines += [f'<a id="category-{number}"></a>']
        lines += [f'<a id="{slug}"></a>', '', f'## {category}', '']
        if slug == 'frontend':
            lines += ['从设计规范、原型组件到动效和预览，沿同一条路径查找。真实浏览器流程验收可继续看[自动化与集成中的 Playwright](#automation)。', '']
        if slug == 'automation':
            lines += ['找某个软件的接入方式，可看[软件与生活服务接入专题](categories/software-integrations/README.md)：按餐饮出行、电商、社交、办公、设计、金融、开发等用途分类，区分官方与社区来源、MCP 与 CLI／Skill，并保留接入门槛和文档读取情况。', '']
        active = [r for r in repos if r['category'] == category and r['tier'] != '看过没选']
        lines += project_previews(active)
        for subcategory in subcategories:
            rows = [r for r in active if r['subcategory'] == subcategory]
            if not rows:
                continue
            lines += [f'### {subcategory}', '']
            selected = [r for r in rows if r['tier'] == '精选']
            if selected:
                lines += [f'**精选（{len(selected)}）**', '', *table(selected), '']
            candidates = [r for r in rows if r['tier'] == '值得看']
            if candidates:
                lines += [f'<details><summary>值得看（{len(candidates)}）</summary>', '', *table(candidates), '', '</details>', '']
    lines += sites_section(data['sites'])
    lines += ['<a id="own-projects"></a>', '', '## 我自己的项目', '',
              '完整作品目录、使用入口和代表作统一在 [bmdy6 GitHub 主页](https://github.com/bmdy6)维护。', '']
    rejected = [r for r in repos if r['tier'] == '看过没选']
    lines += ['<a id="not-selected"></a>', '', '## 看过没选', '',
              '这些是原场景中的取舍记录，保留理由以便以后重新判断。', '',
              f'<details><summary>展开暂未采用的项目（{len(rejected)}）</summary>', '']
    for category, (_, subcategories) in SECTIONS.items():
        rows = [r for r in rejected if r['category'] == category]
        if not rows:
            continue
        lines += [f'### {category}', '']
        for subcategory in subcategories:
            subset = [r for r in rows if r['subcategory'] == subcategory]
            if subset:
                lines += [f'#### {subcategory}', '', *table(subset), '']
    lines += ['</details>', '', '<a id="maintenance"></a>', '', '## 维护方式', '',
              '项目收藏与前端页面的数据源是 [data/repos.yaml](data/repos.yaml)，请勿手改生成的 README。', '',
              '软件接入专题的数据源是 [data/software-integrations.json](data/software-integrations.json)，用 `python3 scripts/build_integrations.py` 生成；加 `--check` 检查同步。公开文档来源与许可单独保存在[专题来源说明](categories/software-integrations/SOURCES.md)。', '',
              '新增外部项目时填写 `repo`、`category`、`subcategory`、`tier`、`what`、`verdict`（为什么收藏）、`status`；主类与子类从上方目录选择，没有试用证据时状态填“收藏”。', '',
              '每个项目只放一个主要用途，相关场景可加导航链接，不复制条目。自有项目目录由 [GitHub 主页](https://github.com/bmdy6)统一维护；`own_projects` 历史数据保留兼容，不再生成第二份作品列表。', '',
              '好看的前端页面放在 `sites`，填写 `name`、`url`、`style`（风格分组）、`what`（亮点）、`x`（来源帖）；个人主页在参考的加 `homepage_ref`。', '',
              '能用截图讲清用途的项目可加 `preview`。填写公开截图地址 `image`、官方演示链接 `url`、替代文字 `alt` 和图注 `caption`。', '',
              '```bash', 'python3 -m pip install PyYAML==6.0.3', 'python3 scripts/build_readme.py',
              'python3 scripts/build_readme.py --check', 'python3 -m unittest discover -s tests', '```', '',
              'CI 校验分类字段、条目完整性与生成页是否同步。公开数据不保存私人路径、私人浏览记录或会话原文；软件专题只保留公开来源链接和文档读取状态。', '',
              '本清单原创内容采用 [CC0-1.0](LICENSE)；软件专题引用材料遵循其[上游许可](categories/software-integrations/SOURCES.md)，所链接项目按各自条款使用。']
    return '\n'.join(lines) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='validate without writing and fail if README differs')
    args = parser.parse_args()
    try:
        content = render(yaml.safe_load((ROOT / 'data/repos.yaml').read_text(encoding='utf-8')))
        target = ROOT / 'README.md'
        if args.check:
            if not target.exists() or target.read_text(encoding='utf-8') != content:
                raise ValueError('README differs; run python3 scripts/build_readme.py')
        else:
            target.write_text(content, encoding='utf-8')
    except (ValueError, yaml.YAMLError) as exc:
        print(f'Validation failed: {exc}', file=sys.stderr)
        return 1
    print('YAML and README OK')
    return 0


if __name__ == '__main__':
    sys.exit(main())
