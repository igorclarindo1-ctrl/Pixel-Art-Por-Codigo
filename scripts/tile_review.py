#!/usr/bin/env python3
"""Render native rectangular tile layout tests with independent seam diagnostics."""
import argparse
import json
import math
from pathlib import Path
from PIL import Image,ImageDraw

def load_layout(args):
    if args.tile:
        cols,rows=args.repeat
        if not 1<=rows<=64 or not 1<=cols<=64:
            raise ValueError("repeat must be 1..64 per dimension")
        return {"tile":args.tile},[["tile"]*cols for _ in range(rows)]
    cfg=json.loads(args.layout.read_text(encoding="utf-8"))
    return {k:args.layout.parent/v for k,v in cfg["tiles"].items()},cfg["grid"]

def seam(a,b,axis,bg):
    w,h=a.size
    # compare on specified background; also report alpha mismatch as separate cue
    pa,pb=a.load(),b.load()
    def composite(p):
        return tuple(p[i]*p[3]/255+bg[i]*(1-p[3]/255) for i in range(3))
    pairs=[(pa[w-1,y],pb[0,y]) for y in range(h)] if axis=="x" else [(pa[x,h-1],pb[x,0]) for x in range(w)]
    ds=[math.dist(composite(x),composite(y)) for x,y in pairs]
    return {"mean_rgb_edge_distance":round(sum(ds)/len(ds),4),
            "max_rgb_edge_distance":round(max(ds),4),
            "alpha_mismatches":sum(x[3]!=y[3] for x,y in pairs),"samples":len(ds)}

def review(paths,grid,out,zoom,bg):
    if not isinstance(grid,list) or not grid or len(grid)>64 or not isinstance(grid[0],list) or not 1<=len(grid[0])<=64:
        raise ValueError("Expected nonempty rectangular grid up to 64x64")
    cols,rows=len(grid[0]),len(grid)
    if any(not isinstance(row,list) or len(row)!=cols for row in grid):
        raise ValueError("Grid must be rectangular")
    used={k for row in grid for k in row if k is not None}
    if not used:
        raise ValueError("Grid has no tiles")
    tiles={k:Image.open(paths[k]).convert("RGBA") for k in used}
    w,h=next(iter(tiles.values())).size
    if not 1<=w<=512 or not 1<=h<=512 or any(im.size!=(w,h) for im in tiles.values()):
        raise ValueError("All tiles must have the same native dimensions (1..512)")
    if not 1<=zoom<=12 or w*h*rows*cols*zoom**2>16_000_000:
        raise ValueError("Layout or preview too large")
    canvas=Image.new("RGBA",(cols*w,rows*h))
    adj=[]
    for y,row in enumerate(grid):
        for x,key in enumerate(row):
            if key is None:continue
            a=tiles[key];canvas.paste(a,(x*w,y*h))
            for axis,nx,ny in (("x",x+1,y),("y",x,y+1)):
                if nx<cols and ny<rows and grid[ny][nx] is not None:
                    bkey=grid[ny][nx];adj.append({"from":[x,y,key],"to":[nx,ny,bkey],"axis":axis,
                                                  **seam(a,tiles[bkey],axis,bg)})
    out.mkdir(parents=True,exist_ok=True)
    canvas.save(out/"layout_native.png")
    flat=Image.new("RGBA",canvas.size,(*bg,255));flat.alpha_composite(canvas)
    preview=flat.convert("RGB").resize((canvas.width*zoom,canvas.height*zoom),Image.Resampling.NEAREST)
    preview.save(out/"layout_preview.png")
    marked=preview.copy();d=ImageDraw.Draw(marked)
    for x in range(1,cols):d.line((x*w*zoom,0,x*w*zoom,marked.height-1),fill="#ffb34c")
    for y in range(1,rows):d.line((0,y*h*zoom,marked.width-1,y*h*zoom),fill="#ffb34c")
    marked.save(out/"layout_grid.png")
    report={"tile_size":[w,h],"grid_size":[cols,rows],"background":bg,"edges":adj,
            "note":"Visual review needed; edge discontinuity may be intentional, and equal edges alone do not guarantee seamlessness. Rectangular cells only."}
    (out/"tile_review.json").write_text(json.dumps(report,indent=2)+"\n")
    return report

def main():
    p=argparse.ArgumentParser(description=__doc__);g=p.add_mutually_exclusive_group(required=True)
    g.add_argument("--tile",type=Path);g.add_argument("--layout",type=Path)
    p.add_argument("--repeat",type=int,nargs=2,default=(3,3))
    p.add_argument("--out",type=Path,required=True);p.add_argument("--zoom",type=int,default=4)
    p.add_argument("--background",default="#323b43")
    a=p.parse_args()
    try:
        from PIL import ImageColor
        bg=ImageColor.getcolor(a.background,"RGBA")
        if bg[3]!=255:raise ValueError("Background must be opaque")
        paths,grid=load_layout(a);report=review(paths,grid,a.out,a.zoom,bg[:3])
        print(f"Reviewed {report['grid_size']} cells, {len(report['edges'])} shared edges. Inspect unmarked and gridded previews.")
    except (ValueError,KeyError,TypeError,AttributeError,OSError,OverflowError) as e:p.exit(2,f"Tile review error: {e}\n")

if __name__=="__main__":main()
