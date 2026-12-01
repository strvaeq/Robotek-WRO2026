#!/usr/bin/env python3
"""Builds other/Renkay-engineering-journal.pdf from the main README and the software guides.

It needs the GitHub CLI (signed in), the Edge or Chrome browser and ffmpeg, and an internet connection.

    python3 tools/build_journal.py [path-to-browser]
"""
import html
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUTPUT = ROOT / 'other/Renkay-engineering-journal.pdf'
PAGES = ['README.md', 'other/docs/power-and-calibration.md', 'other/docs/testing-and-journal.md', 'other/evidence/README.md', 'src/README.md',
         'src/OBSTACLE_CHALLENGE/README.md', 'src/OPEN_CHALLENGE/README.md']
BROWSERS = ['msedge', 'google-chrome', 'chromium', 'chromium-browser',
            r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe']
STYLE = '''
body{font-family:Segoe UI,Helvetica,Arial,sans-serif;font-size:11.5px;line-height:1.45;color:#1f2328;margin:0}
h1{font-size:22px;border-bottom:3px solid #6f42c1;padding-bottom:4px}h2{font-size:17px}h3{font-size:14px}
img{max-width:100%;max-height:230mm}table{border-collapse:collapse;margin:8px 0;width:100%}
td,th{border:1px solid #d0d7de;padding:3px 6px;vertical-align:top}td img{max-width:100%;height:auto}
pre{background:#f6f8fa;padding:8px;white-space:pre-wrap;font-size:10px}code{font-size:10.5px}
.chapter{page-break-before:always}.mermaid{background:#fff;text-align:center}a{color:#0969da;text-decoration:none}
blockquote,.markdown-alert{border-left:4px solid #6f42c1;background:#f6f4fb;margin:8px 0;padding:2px 10px}
.markdown-alert svg{display:none}
@page{size:A4;margin:14mm 12mm}
'''


def to_html(markdown):
    result = subprocess.run(['gh', 'api', 'markdown', '-f', 'mode=markdown', '-F', 'text=@-'],
                            input=markdown.encode('utf-8'), capture_output=True, check=True)
    return result.stdout.decode('utf-8')


def download(request, target, tries=4):
    """Save one remote photo. The connection fails now and then, so try a few times."""
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(request, timeout=45) as reply:
                target.write_bytes(reply.read())
            return True
        except OSError:
            time.sleep(3 * (attempt + 1))
    return False


def shrink(page, folder):
    """Replace every photo with a copy at most 800 pixels wide; vector drawings stay as they are."""
    for number, source in enumerate(sorted(set(re.findall(r'<img[^>]*?\ssrc="([^"]+)"', page)))):
        if source.split('?')[0].endswith('.svg') or 'img.shields.io' in source:
            continue
        original = pathlib.Path(folder) / f'original-{number}'
        small = pathlib.Path(folder) / f'photo-{number}.jpg'
        address = html.unescape(source)
        if address.startswith('file:'):
            original = pathlib.Path(urllib.request.url2pathname(address.split('file://', 1)[1]))
        else:
            request = urllib.request.Request(address, headers={'User-Agent': 'journal-builder'})
            if not download(request, original):
                print('warning: could not download, left as a link:', address)
                continue
        if original.read_bytes()[:64].lstrip().startswith(b'<'):      # a vector drawing without the .svg name
            continue
        flatten = (r'[0:v]scale=w=min(800\,iw):h=-2,split[a][b];[a]drawbox=c=white:t=fill:replace=1[w];'
                   '[w][b]overlay=format=auto,format=yuvj420p')
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', str(original), '-filter_complex', flatten,
                        '-frames:v', '1', '-q:v', '7', str(small)], check=True)
        page = page.replace(f'src="{source}"', f'src="{small.as_uri()}"')
    return page


def slug(path):
    """The name of a chapter inside the PDF."""
    return 'page-' + re.sub(r'\W+', '-', path.relative_to(ROOT).as_posix())


def repository():
    """Address of the repository on GitHub, for links to files that are not part of the PDF."""
    found = subprocess.run(['git', 'remote', 'get-url', 'origin'], cwd=ROOT, capture_output=True, text=True, check=True)
    return found.stdout.strip().removesuffix('.git') + '/blob/main/'


def link_inside(page, path, base):
    """Make the links work in the PDF.

    GitHub's converter calls every anchor "user-content-name" but leaves the links as "#name", so none of them lands.
    Here each anchor gets the chapter's name in front (two chapters can have the same heading), a link to a page that is
    in the PDF jumps to it, and a link to any other file opens it on GitHub.
    """
    here = slug(path)
    page = re.sub(r'\bid="(?:user-content-)?([^"]*)"', lambda m: f'id="{here}--{m.group(1)}"', page)

    def target(match):
        address = html.unescape(match.group(1))
        if re.match(r'[a-z]+:', address):
            return match.group(0)
        name, _, part = address.partition('#')
        file = (path.parent / urllib.request.url2pathname(name)).resolve() if name else path
        if file.is_dir() and (file / 'README.md').is_file():
            file = file / 'README.md'
        if file in [ROOT / page_name for page_name in PAGES]:
            new = '#' + slug(file) + (f'--{part}' if part else '')
        else:
            new = base + urllib.parse.quote(file.relative_to(ROOT).as_posix()) + (f'#{part}' if part else '')
        return f'href="{html.escape(new)}"'

    return re.sub(r'href="([^"]*)"', target, page)


def chapter(path):
    """Return the HTML of one chapter, without its navigation lines and with every section open."""
    text = path.read_text(encoding='utf-8')
    text = '\n'.join(line for line in text.splitlines() if not line.startswith('[🏠'))
    text = text.replace('<details>', '<details open>')
    formulas = []

    def keep(match):
        formulas.append(match.group(1))
        return f'\n\nFORMULA{len(formulas) - 1}END\n\n'

    page = to_html(re.sub(r'```math\n(.*?)```', keep, text, flags=re.S))
    for number, formula in enumerate(formulas):
        page = page.replace(f'FORMULA{number}END', r'\[' + html.escape(formula) + r'\]')
    # GitHub returns mermaid blocks as highlighted code; give mermaid.js the plain source instead
    sources = re.findall(r'```mermaid\n(.*?)```', text, flags=re.S)
    blocks = re.findall(r'<(?:div class="highlight[^"]*mermaid[^"]*"><pre[^>]*>.*?</pre></div|pre lang="mermaid"[^>]*>.*?</pre)>',
                        page, flags=re.S)
    for block, source in zip(blocks, sources):
        page = page.replace(block, f'<pre class="mermaid">{html.escape(source)}</pre>', 1)
    page = re.sub(r'(<img[^>]*?\ssrc=")(?!https?:|file:|data:)([^"]+)',
                  lambda m: m.group(1) + (path.parent / m.group(2)).resolve().as_uri(), page)
    page = re.sub(r'\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\](?:<br\s*/?>)?',
                  lambda m: f'<b>{m.group(1).title()}</b><br>', page)
    return link_inside(page, path, repository()), len(sources), len(blocks)


def main():
    browser = sys.argv[1] if len(sys.argv) > 1 else next(
        (found for found in (shutil.which(b) or (b if pathlib.Path(b).is_file() else None) for b in BROWSERS) if found), None)
    if not browser:
        sys.exit('no Chromium browser found: pass its path as the argument')
    cover = (f'<div style="text-align:center;padding-top:30mm"><h1 style="border:0;font-size:30px">Renkay · Engineering journal</h1>'
             f'<p style="font-size:15px">WRO 2026 Future Engineers · Robotek Perú</p>'
             f'<img src="{ROOT.as_uri()}/v-photos/version-12/sami-version-12.jpg" style="width:80%">'
             f'<p>Sami, version 12 of our car.</p></div>')
    body = [cover]
    for path in [ROOT / name for name in PAGES]:
        page, sources, blocks = chapter(path)
        if sources != blocks:
            print(f'warning: {path.name}: {sources} diagrams, {blocks} replaced')
        body.append(f'<div class="chapter" id="{slug(path)}">{page}</div>')
    document = (f'<!doctype html><meta charset="utf-8"><style>{STYLE}</style>' + ''.join(body) +
                '<script>window.MathJax={tex:{inlineMath:[["$","$"]]}};</script>'
                '<script src="https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-svg.js"></script>'
                '<script src="https://cdn.jsdelivr.net/npm/mermaid@11.4.0/dist/mermaid.min.js"></script>'
                '<script>mermaid.initialize({startOnLoad:true,theme:"neutral"});</script>')
    whole = ''.join(body)
    missing = sorted(set(re.findall(r'href="#([^"]*)"', whole)) - set(re.findall(r'\bid="([^"]*)"', whole)))
    if missing:
        print('warning: links without a target in the PDF:', ', '.join(missing))
    with tempfile.TemporaryDirectory() as folder:
        document = shrink(document, folder)
        source = pathlib.Path(folder) / 'journal.html'
        source.write_text(document, encoding='utf-8')
        OUTPUT.parent.mkdir(exist_ok=True)
        subprocess.run([browser, '--headless=new', '--disable-gpu', '--allow-file-access-from-files', '--no-pdf-header-footer',
                        '--virtual-time-budget=40000', f'--print-to-pdf={OUTPUT}', source.as_uri()],
                       check=True, capture_output=True, timeout=240)
    print('wrote', OUTPUT.relative_to(ROOT), f'{OUTPUT.stat().st_size / 1e6:.1f} MB')


if __name__ == '__main__':
    main()
