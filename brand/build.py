import json, os
T=json.load(open('text.json'))
SKY,GOLD,INK,MUTE,WHITE='#00a3c4','#fec50c','#0d2530','#4b6470','#ffffff'
L='M50 86 C31 71 12 57 12 38 C12 24 22 15 32 15 C42 15 48 23 48 32 C48 40 41 45 35 41 C30 38 31 31 36 30'
def heart(c,sw):
    a=f'fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"'
    return f'<path d="{L}" {a}/><path d="{L}" transform="translate(100 0) scale(-1 1)" {a}/>'
def icon(): # 100x100 app icon
    return (f'<rect width="100" height="100" rx="22" fill="{SKY}"/>'
            f'<circle cx="80" cy="20" r="8.5" fill="{GOLD}"/>'
            f'<g transform="translate(14 16) scale(.72)">{heart(WHITE,10)}</g>')
def svg(w,h,body,title):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}" role="img" aria-label="{title}"><title>{title}</title>{body}</svg>\n'
def lockup(word,tag,ink,mute,mark):
    tw=max(T[word]['w'],T[tag]['w'])
    w=152+tw+4; h=150
    body=(f'<g transform="translate(0 15)">{mark}</g>'
          f'<path transform="translate(152 78)" d="{T[word]["d"]}" fill="{ink}"/>'
          f'<path transform="translate(154 140)" d="{T[tag]["d"]}" fill="{mute}"/>')
    return w,h,body
os.makedirs('out',exist_ok=True)
files={}
files['aqjurek-icon.svg']=svg(100,100,icon(),'Ақжүрек')
files['aqjurek-mark.svg']=svg(100,100,heart(SKY,9),'Ақжүрек')
files['aqjurek-mark-white.svg']=svg(100,100,heart(WHITE,9),'Ақжүрек')
ic=f'<g transform="scale(1.2)">{icon()}</g>'
wm=f'<g transform="scale(1.2)">{heart(WHITE,9)}</g>'
for name,word,tag,ink,mute,mark in [
 ('aqjurek-logo-kk.svg','kk','tag',INK,MUTE,ic),
 ('aqjurek-logo-ru.svg','kk','tagru',INK,MUTE,ic),
 ('aqjurek-logo-latin.svg','lat','tag',INK,MUTE,ic),
 ('aqjurek-logo-kk-white.svg','kk','tag',WHITE,'#e6f7fb',wm),
]:
    w,h,b=lockup(word,tag,ink,mute,mark); files[name]=svg(w,h,b,'Ақжүрек — Aqjurek')
# wordmark only
files['aqjurek-wordmark.svg']=svg(T['kk']['w']+4,100,f'<path transform="translate(0 76)" d="{T["kk"]["d"]}" fill="{INK}"/>','Ақжүрек')
for k,v in files.items(): open('out/'+k,'w').write(v)
print(sorted(files))
