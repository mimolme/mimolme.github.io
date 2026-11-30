from pathlib import Path
from urllib.parse import quote
import xml.etree.ElementTree as ET

# 公開サイトのURL・スクリプトが置かれているディレクトリ
BASE_URL = 'https://mimolme.github.io/'
ROOT = Path(__file__).resolve().parent

# index.html 以外で登録する独立したページ
EXTRA_PAGES = ['mimolme_references.html']
# 登録しないページ（必要に応じて追加）
EXCLUDE = set()

urls = set()
for path in list(ROOT.rglob('index.html')) + [ROOT / p for p in EXTRA_PAGES]:
    if not path.is_file():
        continue
    rel = path.relative_to(ROOT)
    # Jekyll の内部ディレクトリや隠しディレクトリを除外
    if any(p.startswith(('_', '.')) for p in rel.parts):
        continue
    if rel.as_posix() in EXCLUDE:
        continue
    # index.html はディレクトリ形式のURLに変換
    if rel.name == 'index.html':
        suffix = '/'.join(rel.parts[:-1])
        suffix = suffix + '/' if suffix else ''
    else:
        suffix = rel.as_posix()
    urls.add(BASE_URL + quote(suffix, safe='/'))

# XML形式で保存（Python 3.9以降）
root = ET.Element('urlset', xmlns='http://www.sitemaps.org/schemas/sitemap/0.9')
for url in sorted(urls):
    ET.SubElement(ET.SubElement(root, 'url'), 'loc').text = url
ET.indent(root, space='  ')
ET.ElementTree(root).write(ROOT / 'sitemap.xml', encoding='UTF-8', xml_declaration=True)
print(f'{len(urls)} URLs written to sitemap.xml')
