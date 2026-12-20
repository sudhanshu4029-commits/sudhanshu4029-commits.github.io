import sys, glob, os, re, pdfplumber
from pypdf import PdfReader, PdfWriter
from pypdf.generic import (DictionaryObject, NameObject, ArrayObject, FloatObject,
                           NumberObject, TextStringObject, DecodedStreamObject)
SRC, DST = sys.argv[1], sys.argv[2]
BASE = 'https://sudhanshu4029-commits.github.io/'
URLTXT = 'sudhanshu4029-commits.github.io'
PROJ = [('The 7 AM Desk', '7am-desk/'), ('The Golden Thread', 'golden-thread/'),
        ('Dabur India', 'dabur/'), ('Indian IT Services', 'indian-it/'), ('Formula 1', 'f1/')]
COLW = 530.4756
def link(rect, uri):
    return DictionaryObject({NameObject('/Type'): NameObject('/Annot'), NameObject('/Subtype'): NameObject('/Link'),
        NameObject('/Rect'): ArrayObject([FloatObject(round(v, 4)) for v in rect]),
        NameObject('/Border'): ArrayObject([NumberObject(0)] * 3),
        NameObject('/A'): DictionaryObject({NameObject('/S'): NameObject('/URI'), NameObject('/Type'): NameObject('/Action'),
                                            NameObject('/URI'): TextStringObject(uri)})})
for f in sorted(glob.glob(f'{SRC}/*/Resume_Sudhanshu_Singh.pdf')):
    fam = f.split('/')[-2]
    r = PdfReader(f); w = PdfWriter(clone_from=r); p = w.pages[0]; H = float(p.mediabox.height)
    fo = p['/Resources']['/Font']['/F2+0'].get_object(); wid = fo['/Widths']; fc = fo['/FirstChar']
    tw = lambda s: sum(wid[ord(c) - fc] for c in s) * 9.4 / 1000
    c = p.get_contents().get_data()
    old = re.search(rb'BT 1 0 0 1 0 2 Tm ([\d.]+) 0 Td 11\.4 TL (.*?) T\* -([\d.]+) 0 Td ET', c, re.S)
    off = float(old.group(1))
    hdr = 'New Delhi \x01 +91 82379 36439 \x01 sudhanshu4029@gmail.com \x01 linkedin.com/in/singh-sudhanshu'
    W0 = tw(hdr); assert abs((COLW - W0) / 2 - off) < 0.05, (fam, off, W0)
    add = ' \x01 ' + URLTXT; W1 = W0 + tw(add); noff = (COLW - W1) / 2; d = noff - off
    col = b'.290196 .333333 .407843 rg '
    body = old.group(2) + b' ' + col + b'( \\001 ) Tj ' + col + b'(' + URLTXT.encode() + b') Tj'
    new = b'BT 1 0 0 1 0 2 Tm %.5f 0 Td 11.4 TL %s T* -%.5f 0 Td ET' % (noff, body, noff)
    c = c[:old.start()] + new + c[old.end():]
    s = DecodedStreamObject(); s.set_data(c); p[NameObject('/Contents')] = w._add_object(s)
    annots = p['/Annots']
    for a in annots:
        a = a.get_object(); rc = a['/Rect']
        a[NameObject('/Rect')] = ArrayObject([FloatObject(float(rc[0]) + d), rc[1], FloatObject(float(rc[2]) + d), rc[3]])
    y0, y1 = 780.6098, 791.8898; x0 = 32.4 + noff + W0 + tw(' \x01 ')
    annots.append(w._add_object(link([x0, y0, 32.4 + noff + W1, y1], BASE)))
    found = []
    with pdfplumber.open(f) as pl:
        words = pl.pages[0].extract_words(extra_attrs=['fontname'])
        lines = {}
        for x in words: lines.setdefault(round(x['top']), []).append(x)
        for t, ws in sorted(lines.items()):
            txt = ' '.join(x['text'] for x in ws)
            for name, path in PROJ:
                if txt.startswith(name) and '|' in txt and 'Bold' in ws[0]['fontname']:
                    tws = ws[:[x['text'] for x in ws].index('|')]
                    rect = [tws[0]['x0'] - 1, H - tws[0]['bottom'] - 1.5, tws[-1]['x1'] + 1, H - tws[0]['top'] + 1.5]
                    annots.append(w._add_object(link(rect, BASE + path))); found.append(path)
    p.compress_content_streams(); os.makedirs(f'{DST}/{fam}', exist_ok=True); w.write(f'{DST}/{fam}/Resume_Sudhanshu_Singh.pdf')
    print(fam, 'shift %.1f' % d, 'url x %.1f-%.1f' % (x0, 32.4 + noff + W1), found)
