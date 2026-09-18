import docx
path = r"C:\Users\Admin\Documents\Template PSM Report 2025 v2 - Product-based.docx"
d = docx.Document(path)

# Dump full text of specific paragraph ranges
def dump(lo, hi, label):
    print(f"\n========== {label} (paras {lo}-{hi}) ==========")
    for i in range(lo, hi+1):
        if i < len(d.paragraphs):
            p = d.paragraphs[i]
            print(f"[{i}] <{p.style.name}>")
            print(f"    {p.text}")

dump(253, 317, "ABSTRACT + ABSTRAK")
dump(464, 478, "CH1 OBJECTIVES/SCOPE/SIGNIFICANCE")
dump(428, 450, "ABBREVIATIONS + ATTACHMENTS")

# Dump tables
print("\n\n========== TABLES ==========")
for ti, t in enumerate(d.tables):
    print(f"\n--- TABLE {ti}: {len(t.rows)} rows x {len(t.columns)} cols ---")
    for r in t.rows:
        cells = [c.text.strip().replace("\n", " / ")[:40] for c in r.cells]
        print("   | ".join(cells))
