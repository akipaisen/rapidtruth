import docx
import sys

path = r"C:\Users\Admin\Documents\Template PSM Report 2025 v2 - Product-based.docx"
d = docx.Document(path)

print("=== TOTAL PARAGRAPHS:", len(d.paragraphs), "===")
print("=== TABLES:", len(d.tables), "===")
print("=== SECTIONS:", len(d.sections), "===")
print()

# List all styles available
print("=== STYLES IN DOCUMENT ===")
for s in d.styles:
    print(f"  {s.type} | {s.name}")
print()

print("=== PARAGRAPHS (non-empty) ===")
for i, p in enumerate(d.paragraphs):
    txt = p.text.strip()
    if txt:
        print(f"[{i}] <{p.style.name}> {txt[:150]}")
