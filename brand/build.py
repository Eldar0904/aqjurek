import json, os, sys
T=json.load(open('text.json'))
C=dict(p='#ff6b4a',a1='#ffc23c',a2='#22b8a7',ink='#2a1e3f',bg='#fff6ee',mute='#6b5d73')
HEART='M44 66 C26 54 16 44 16 32 C16 22 24 16 32 16 C38 16 42 20 44 24 C46 20 50 16 56 16 C64 16 72 22 72 32 C72 44 62 54 44 66Z'
def balloons(heart,small,string,dot,shine='#fff'):
    return f'''<path d="M44 69 C38 76 50 80 46 86 C43 91 51 94 56 95" fill="none" stroke="{string}" stroke-width="2.6" stroke-linecap="round"/><path d="M76 44 C79 56 66 62 68 72 C70 82 60 88 56 95" fill="none" stroke="{string}" stroke-width="2.6" stroke-linecap="round"/><path d="{HEART}" fill="{heart}"/><path d="M41 65 L47 65 L44 70Z" fill="{heart}"/><ellipse cx="27" cy="29" rx="3.5" ry="6.5" transform="rotate(30 27 29)" fill="{shine}" opacity=".75"/><circle cx="76" cy="30" r="12.5" fill="{small}"/><path d="M73.5 42 L78.5 42 L76 46Z" fill="{small}"/><ellipse cx="71.5" cy="25" rx="2.5" ry="4.2" transform="rotate(30 71.5 25)" fill="{shine}" opacity=".75"/><circle cx="56" cy="95" r="3" fill="{dot}"/>'''
MARK=balloons(C['p'],C['a1'],C['ink'],C['a2'])
MARKW=balloons('#ffffff',C['a1'],'#ffffff','#ffffff','#ff6b4a')
def icon():
    return f'<rect width="100" height="100" rx="24" fill="{C["bg"]}"/><g transform="translate(9 2) scale(.94)">{MARK}</g>'
def svg(w,h,body,title):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}" role="img" aria-label="{title}"><title>{title}</title>{body}</svg>\n'
def lockup(word,tag,ink,mute,mark):
    tw=max(T[word]['w'],T[tag]['w']); w=140+tw+4; h=150
    return w,h,(f'<g transform="translate(-6 8) scale(1.3)">{mark}</g>'
          f'<path transform="translate(140 78)" d="{T[word]["d"]}" fill="{ink}"/>'
          f'<path transform="translate(142 140)" d="{T[tag]["d"]}" fill="{mute}"/>')
out=sys.argv[1]; os.makedirs(out,exist_ok=True); F={}
F['aqjurek-icon.svg']=svg(100,100,icon(),'Ақжүрек')
F['aqjurek-mark.svg']=svg(100,100,MARK,'Ақжүрек')
F['aqjurek-mark-white.svg']=svg(100,100,MARKW,'Ақжүрек')
for n,wd,tg,ink,mu,mk in [('aqjurek-logo-kk.svg','kk','tag',C['ink'],C['mute'],MARK),('aqjurek-logo-ru.svg','kk','tagru',C['ink'],C['mute'],MARK),
  ('aqjurek-logo-latin.svg','lat','tag',C['ink'],C['mute'],MARK),('aqjurek-logo-kk-white.svg','kk','tag','#ffffff','#fff1ea',MARKW)]:
    w,h,b=lockup(wd,tg,ink,mu,mk); F[n]=svg(w,h,b,'Ақжүрек — Aqjurek')
F['aqjurek-wordmark.svg']=svg(T['kk']['w']+4,100,f'<path transform="translate(0 76)" d="{T["kk"]["d"]}" fill="{C["ink"]}"/>','Ақжүрек')
for k,v in F.items(): open(os.path.join(out,k),'w').write(v)
print(len(F))
