"""Recolor GitHub Profile Summary Cards and the generated Platane/snk calendar."""
import re
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree

assets = Path('generated')
base = 'https://github-profile-summary-cards.vercel.app/api/cards/'
palette = {'#0366d6': '#ffffff', '#0d1117': '#101010', '#2e343b': '#353535',
           '#77909c': '#dddddd', '#8b949e': '#cccccc'}


def recolor(svg):
    root = ElementTree.fromstring(svg)
    if not root.tag.endswith('}svg') or 'gpsc-root' not in svg:
        raise ValueError('Unexpected summary card response')
    shades = {}
    def replace(match):
        color = match.group().lower()
        if color in palette:
            return palette[color]
        if color not in shades:
            level = 245 - (len(shades) % 5) * 41
            shades[color] = '#' + f'{level:02x}' * 3
        return shades[color]
    return re.sub(r'#[0-9a-fA-F]{6}\b', replace, svg)


snake = assets / 'snake.svg'
snake.write_text(snake.read_text().replace('#1b1f230a', '#2020200a'))
for card in ('stats', 'repos-per-language'):
    url = f'{base}{card}?username=crab85193&theme=github_dark'
    with urlopen(url, timeout=25) as response:
        result = recolor(response.read().decode())
    (assets / f'{card}.svg').write_text(result)
