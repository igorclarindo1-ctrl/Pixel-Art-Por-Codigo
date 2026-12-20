#!/usr/bin/env python3
"""Apply guarded, zero-based single-pixel edits to a matrix. Never overwrite the source."""
import argparse,json
from pathlib import Path

def apply(source,manifest,edits,out):
    rows=[list(row) for row in source.read_text().splitlines()]
    if not rows or not rows[0] or any(len(r)!=len(rows[0]) for r in rows):raise ValueError("Ragged or empty input matrix.")
    glyphs=set(json.loads(manifest.read_text())["palette"])|{"."}
    if any(c not in glyphs for r in rows for c in r):raise ValueError("Unknown input glyph.")
    changes=json.loads(edits.read_text())
    if not isinstance(changes,list) or not changes:raise ValueError("Edits must be a nonempty JSON list.")
    seen=set()
    for edit in changes:
        x,y,old,new=(edit[k] for k in ["x","y","from","to"])
        if type(x) is not int or type(y) is not int or not(0<=y<len(rows) and 0<=x<len(rows[0])):raise ValueError(f"Invalid coordinate: {x},{y}")
        if (x,y) in seen:raise ValueError(f"Duplicate edit: {x},{y}")
        seen.add((x,y))
        if rows[y][x]!=old:raise ValueError(f"Mismatch at {x},{y}: expected {old!r}, found {rows[y][x]!r}")
        if new not in glyphs:raise ValueError(f"Unknown glyph: {new!r}")
        rows[y][x]=new
    if out.exists():raise ValueError("Output already exists: use a fresh version.")
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text("\n".join("".join(r) for r in rows)+"\n")
    print(f"Applied {len(changes)} guarded edits to {out}")
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("matrix",type=Path);p.add_argument("--manifest",type=Path,required=True)
    p.add_argument("--edits",type=Path,required=True);p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    try:apply(a.matrix,a.manifest,a.edits,a.out)
    except (ValueError,KeyError,TypeError,OSError) as e:p.exit(2,f"Patch error: {e}\n")
if __name__=="__main__":main()
