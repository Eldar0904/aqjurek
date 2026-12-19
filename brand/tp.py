import sys, json
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
cache={}
def font(w):
    if w not in cache:
        cache[w]=instantiateVariableFont(TTFont('mont.ttf'),{'wght':w})
    return cache[w]
def text_path(text,size,w=800,track=0):
    f=font(w); gs=f.getGlyphSet(); cmap=f.getBestCmap(); upm=f['head'].unitsPerEm; s=size/upm
    pen=SVGPathPen(gs); x=0
    for ch in text:
        g=cmap[ord(ch)]
        tp=TransformPen(pen,(s,0,0,-s,x,0)); gs[g].draw(tp)
        x+=gs[g].width*s+track
    return pen.getCommands(), x-track
if __name__=='__main__':
    out={}
    for key,(t,size,w,tr) in json.loads(sys.argv[1]).items():
        d,width=text_path(t,size,w,tr); out[key]={'d':d,'w':width}
    json.dump(out,open('text.json','w'))
    print({k:round(v['w'],1) for k,v in out.items()})
