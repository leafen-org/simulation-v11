import sys
def esc(s): return s.replace('\\','\\\\').replace('(','\\(').replace(')','\\)')
def make(lines, path, size=9):
    per = 70 if size <= 8 else 62
    pages = [lines[i:i+per] for i in range(0, len(lines), per)] or [[]]
    objs = []
    def add(o): objs.append(o); return len(objs)
    font = add("<< /Type /Font /Subtype /Type1 /BaseFont /Courier >>")
    pidx = add(None); kids = []
    for pg in pages:
        s = f"BT /F1 {size} Tf 40 800 Td {size+3} TL " + " ".join(f"({esc(l)}) '" for l in pg) + " ET"
        c = add(f"<< /Length {len(s.encode('latin-1'))} >>\nstream\n{s}\nendstream")
        kids.append(add(f"<< /Type /Page /Parent {pidx} 0 R /MediaBox [0 0 595 842] /Resources << /Font << /F1 {font} 0 R >> >> /Contents {c} 0 R >>"))
    objs[pidx-1] = f"<< /Type /Pages /Kids [{' '.join(f'{k} 0 R' for k in kids)}] /Count {len(kids)} >>"
    cat = add(f"<< /Type /Catalog /Pages {pidx} 0 R >>")
    out = b"%PDF-1.4\n"; offs = []
    for i, o in enumerate(objs, 1):
        offs.append(len(out)); out += f"{i} 0 obj\n{o}\nendobj\n".encode('latin-1')
    x = len(out)
    out += f"xref\n0 {len(objs)+1}\n0000000000 65535 f \n".encode() + b"".join(f"{o:010d} 00000 n \n".encode() for o in offs)
    out += f"trailer\n<< /Size {len(objs)+1} /Root {cat} 0 R >>\nstartxref\n{x}\n%%EOF\n".encode()
    open(path,'wb').write(out)
