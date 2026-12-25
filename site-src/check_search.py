"""Check the generated site and optionally verify the deployed sitemap."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import urlopen
import json
import re
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://entehagroup.github.io'
NS = '{http://www.sitemaps.org/schemas/sitemap/0.9}'
XHTML = '{http://www.w3.org/1999/xhtml}'


class Head(HTMLParser):
    def __init__(self):
        super().__init__()
        self.canonicals = []
        self.alternates = []
        self.headings = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'link' and a.get('rel') == 'canonical':
            self.canonicals.append(a['href'])
        if tag == 'link' and a.get('hreflang'):
            self.alternates.append((a['hreflang'], a['href']))
        if tag == 'h1':
            self.headings += 1
        if tag == 'meta' and a.get('name') == 'robots':
            assert 'noindex' not in a['content']
        if tag == 'a':
            assert not a.get('href','').removeprefix(BASE).startswith('/en/'), a


def check():
    raw = (ROOT / 'sitemap.xml').read_bytes()
    tree = ET.fromstring(raw)
    assert tree.tag == NS+'urlset'
    rows = tree.findall(NS+'url')
    urls = {row.findtext(NS+'loc') for row in rows}
    assert len(rows) == len(urls) > 0
    assert 'Sitemap: '+BASE+'/sitemap.xml' in (ROOT/'robots.txt').read_text()
    for row in rows:
        loc = row.findtext(NS+'loc')
        assert loc.startswith(BASE+'/'), loc
        path = loc[len(BASE):]
        file = ROOT / path.lstrip('/')
        if path.endswith('.pdf'):
            assert file.read_bytes().startswith(b'%PDF')
            continue
        if path.endswith('/'):
            file /= 'index.html'
        html = file.read_text()
        head = Head()
        head.feed(html)
        assert head.canonicals == [loc] and head.headings == 1, loc
        suffix = re.sub('^/(fa|ar)/','/',path)
        expected = sorted((lang, BASE+prefix+suffix) for lang,prefix in
                          [('fa','/fa'),('ar','/ar'),('en',''),('x-default','')])
        assert all(url in urls for _,url in expected), loc
        assert sorted(head.alternates) == expected, loc
        assert sorted((a.get('hreflang'),a.get('href')) for a in row.findall(XHTML+'link')) == expected, loc
        for data in re.findall(r'<script type="application/ld\+json">(.*?)</script>',html,re.S):
            json.loads(data)
            assert BASE+'/en/' not in data, loc
    print(len(urls), 'unique sitemap entries checked')
    if '--live' in sys.argv:
        url = BASE+'/sitemap.xml'
        with urlopen(url, timeout=30) as response:
            assert response.status == 200 and response.url == url
            assert response.headers.get_content_type() in ('application/xml','text/xml')
            assert response.read() == raw, 'published sitemap differs'
        print('Published sitemap matches')


if __name__ == '__main__':
    check()
