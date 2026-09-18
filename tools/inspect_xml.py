import docx
from docx.oxml.ns import qn

path = r"C:\Users\Admin\Documents\Template PSM Report 2025 v2 - Product-based.docx"
d = docx.Document(path)
body = d.element.body

# Walk all body children in document order, show type, style, sectPr presence, text snippet
print("=== BODY CHILDREN (document order) ===")
for idx, child in enumerate(body):
    tag = child.tag.split('}')[-1]
    if tag == 'p':
        # style
        pPr = child.find(qn('w:pPr'))
        style = ""
        has_sect = False
        if pPr is not None:
            ps = pPr.find(qn('w:pStyle'))
            if ps is not None:
                style = ps.get(qn('w:val'))
            if pPr.find(qn('w:sectPr')) is not None:
                has_sect = True
        # text
        text = "".join(t.text or "" for t in child.iter(qn('w:t')))
        # detect images
        has_img = child.find('.//' + qn('w:drawing')) is not None or child.find('.//' + qn('w:pict')) is not None
        flag = ""
        if has_sect: flag += " [SECTPR]"
        if has_img: flag += " [IMG]"
        snippet = text.strip()[:70]
        if snippet or has_sect or has_img:
            print(f"#{idx} <p:{style}>{flag} {snippet}")
    elif tag == 'tbl':
        # first cell text
        first = "".join(t.text or "" for t in child.iter(qn('w:t')))[:40]
        print(f"#{idx} <TABLE> {first}")
    elif tag == 'sectPr':
        print(f"#{idx} <BODY-SECTPR>")
    else:
        print(f"#{idx} <{tag}>")
