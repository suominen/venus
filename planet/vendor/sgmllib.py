"""Compatibility shim for the sgmllib module removed in Python 3."""
import re
from html.parser import HTMLParser

# Module-level regex attributes that feedparser monkey-patches.
# Values here match the originals from Python 2's sgmllib module.
tagfind = re.compile(r'[a-zA-Z][-_.:a-zA-Z0-9]*')
special = re.compile(r'<!')
charref = re.compile(r'&#(\d+|x[0-9a-fA-F]+);')
endbracket = re.compile(r'[^<>]*(?=[<>])')


class SGMLParser(HTMLParser):
    def __init__(self):
        HTMLParser.__init__(self, convert_charrefs=False)
        self.rawdata = ''

    def reset(self):
        HTMLParser.reset(self)
        self.rawdata = ''

    def feed(self, data):
        if isinstance(data, bytes):
            data = data.decode('utf-8', 'replace')
        HTMLParser.feed(self, data)

    def handle_starttag(self, tag, attrs):
        method = 'start_' + tag.replace('-', '_')
        if hasattr(self, method):
            getattr(self, method)(dict(attrs))
        else:
            self.unknown_starttag(tag, list(attrs))

    def handle_endtag(self, tag):
        method = 'end_' + tag.replace('-', '_')
        if hasattr(self, method):
            getattr(self, method)()
        else:
            self.unknown_endtag(tag)

    def unknown_starttag(self, tag, attrs): pass
    def unknown_endtag(self, tag): pass
    def handle_charref(self, ref): pass
    def handle_entityref(self, ref): pass
    def handle_data(self, data): pass
