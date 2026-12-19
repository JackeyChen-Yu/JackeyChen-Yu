"""Render GitHub language byte shares and default-branch commit counts."""
import json
import re
from html import escape
from pathlib import Path
from urllib.request import Request, urlopen

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
REPOS = {
    'ResearchOS': 'ResearchOS',
    'Paper-Search-and-Analysis-System': 'Paper Search',
    'Data-Mining-Record-Linkage': 'Record Linkage',
}
COLORS = {'Python': '#358ace', 'Vue': '#22b09a', 'HTML': '#f09563',
          'Other': '#99a7bd'}


def fetch(repo, path):
    request = Request(f'https://api.github.com/repos/JackeyChen-Yu/{repo}/{path}',
                      headers={'Accept': 'application/vnd.github+json',
                               'User-Agent': 'JackeyChen-Yu-profile'})
    with urlopen(request, timeout=25) as response:
        return json.load(response), response.headers.get('Link', '')


def read_project(repo):
    sizes, _ = fetch(repo, 'languages')
    if not sizes or not sum(sizes.values()):
        raise ValueError(f'No language data for {repo}')
    # With one commit per page, the last page number equals the count.
    first, links = fetch(repo, 'commits?per_page=1')
    last = re.search(r'<[^>]*[?&]page=(\d+)[^>]*>;\s*rel="last"', links)
    if last:
        return sizes, int(last[1])
    if links:
        raise ValueError('Incomplete commit pagination')
    return sizes, len(first)


def render(rows, dark):
    bg, fg, muted = (('#101f2e', '#e7f2ff', '#b4c6d8') if dark else
                     ('#f2f7fb', '#152c41', '#425c72'))
    height = len(rows)*47+90
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 {height}" width="800" height="{height}">',
           '<title>Language shares by bytes and commits per default branch</title>',
           f'<rect width="800" height="{height}" rx="14" fill="{bg}"/>',
           '<g font-family="Arial,Helvetica,sans-serif">']
    def label(x, y, text, size=18, color=fg, anchor='start', weight=400):
        svg.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
                   f'font-weight="{weight}" text-anchor="{anchor}">{escape(str(text))}</text>')

    label(24, 32, 'REPOSITORY', 14, muted, weight=600)
    label(217, 32, 'LANGUAGES BY BYTES', 14, muted, weight=600)
    label(641, 32, 'PYTHON', 14, muted, 'end', 600)
    label(776, 32, 'COMMITS', 14, muted, 'end', 600)
    used = set()
    for i, (name, (sizes, count)) in enumerate(rows.items()):
        y = 68 + i*47
        total = sum(sizes.values())
        label(24, y+1, name, 19, weight=600)
        label(641, y+1, f"{sizes.get('Python', 0)/total:.1%}", 19, fg, 'end')
        label(776, y+1, f'{count:,}', 19, fg, 'end')
        x = 217
        svg.append(f'<clipPath id="bar{i}"><rect x="217" y="{y-13}" width="314" height="16" rx="5"/></clipPath>')
        svg.append(f'<g clip-path="url(#bar{i})">')
        for lang, color in COLORS.items():
            n = (sum(v for k, v in sizes.items() if k not in COLORS or k == 'Other')
                 if lang == 'Other' else sizes.get(lang, 0))
            if n:
                used.add(lang)
                width = 314*n/total
                svg.append(f'<rect x="{x:.3f}" y="{y-13}" width="{width:.3f}" height="16" fill="{color}">'
                           f'<title>{lang} {n/total:.1%}</title></rect>')
                x += width
        svg.append('</g>')
    x = 24
    for lang, color in COLORS.items():
        if lang in used:
            svg.append(f'<circle cx="{x+6}" cy="{height-26}" r="6" fill="{color}"/>')
            label(x+20, height-20, lang, 17, muted)
            x += 105
    label(776, height-20, 'Default branch commits', 16, muted, 'end')
    return '\n'.join(svg+['</g></svg>',''])


def compact(rows, dark):
    bg, fg, muted = (('#101f2e', '#e7f2ff', '#b4c6d8') if dark else
                     ('#f2f7fb', '#152c41', '#425c72'))
    height = len(rows)*76 + 54
    lines = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 {height}" width="420" height="{height}">',
             '<title>Python share by bytes and default branch commits</title>',
             f'<rect width="420" height="{height}" rx="14" fill="{bg}"/>',
             f'<g font-family="Arial,Helvetica,sans-serif" font-size="18" fill="{fg}">']
    for i, (name, (sizes, count)) in enumerate(rows.items()):
        y = 32 + i*76
        share = sizes.get('Python', 0)/sum(sizes.values())
        lines.extend([
            f'<text x="20" y="{y}" font-weight="600">{escape(name)}</text>',
            f'<text x="400" y="{y}" text-anchor="end">{count:,} commits</text>',
            f'<rect x="20" y="{y+15}" width="212" height="11" rx="5" fill="{muted}" opacity=".23"/>',
            f'<rect x="20" y="{y+15}" width="{212*share:.2f}" height="11" rx="5" fill="#358ace"/>',
            f'<text x="400" y="{y+26}" fill="{muted}" text-anchor="end">{share:.1%} Python</text>'])
    lines.append(f'<text x="20" y="{height-18}" font-size="15" fill="{muted}">Language bytes · Default branch commits</text>')
    return '\n'.join(lines+['</g></svg>',''])


def write(rows):
    for theme in ['light', 'dark']:
        (ASSETS / f'projects-small-{theme}.svg').write_text(compact(rows, theme == 'dark'), encoding='utf-8')
        (ASSETS / f'projects-{theme}.svg').write_text(render(rows, theme == 'dark'), encoding='utf-8')


if __name__ == '__main__':
    write({label: read_project(repo) for repo, label in REPOS.items()})
