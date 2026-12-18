"""Generate the profile artwork and local preview. Standard library only."""
from pathlib import Path
from html import escape
import math
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
BG, PANEL, LINE, WHITE, MUTED, CYAN, BLUE = '#080d17', '#0e1726', '#213349', '#eef5ff', '#91a4bc', '#63ead7', '#5c9eff'
SANS = 'Arial,Helvetica,sans-serif'
MONO = 'Menlo,Consolas,monospace'

def text(x,y,s,size=16,fill=WHITE,weight=400,font=SANS,extra=''):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" {extra}>{escape(s)}</text>'

def rect(x,y,w,h,fill=PANEL,r=12,stroke=None,extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"'+(f' stroke="{stroke}"' if stroke else '')+f' {extra}/>'

def svg(w,h,title,body,defs=''):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title"><title id="title">{escape(title)}</title><defs>{defs}</defs>{body}</svg>'''

def write(name,w,h,title,body,defs=''):
    (ASSETS/name).write_text(svg(w,h,title,body,defs))

# Hero: editorial wordmark + original projected torus, all rendered inside the SVG.
def torus():
    out=[]
    def point(u,v):
        r=112+43*math.cos(v)
        x,y,z=r*math.cos(u),r*math.sin(u),43*math.sin(v)
        a,b=.92,.43
        y,z=y*math.cos(a)-z*math.sin(a),y*math.sin(a)+z*math.cos(a)
        x,z=x*math.cos(b)+z*math.sin(b),-x*math.sin(b)+z*math.cos(b)
        return (x+963,y+214,z)
    for kind,count in [('u',31),('v',15)]:
        for i in range(count):
            fixed=2*math.pi*i/count
            pts=[point(fixed,2*math.pi*j/100) if kind=='u' else point(2*math.pi*j/100,fixed) for j in range(101)]
            depth=sum(p[2] for p in pts)/len(pts)
            opacity=.20+.50*(depth+155)/310
            d='M'+'L'.join(f'{x:.1f},{y:.1f}' for x,y,z in pts)
            out.append((depth,f'<path d="{d}" fill="none" stroke="{CYAN if i%3 else BLUE}" stroke-width=".8" opacity="{opacity:.2f}"/>'))
    return ''.join(s for _,s in sorted(out))

defs='''<radialGradient id="halo"><stop stop-color="#155c88" stop-opacity=".5"/><stop offset="1" stop-color="#080d17" stop-opacity="0"/></radialGradient><linearGradient id="ink" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#eef5ff"/><stop offset=".6" stop-color="#eef5ff"/><stop offset="1" stop-color="#82d8ff"/></linearGradient><linearGradient id="edge"><stop stop-color="#5c9eff"/><stop offset=".6" stop-color="#63ead7"/><stop offset="1" stop-color="#63ead7" stop-opacity="0"/></linearGradient>'''
body=rect(0,0,1200,466,BG,18)+rect(1,1,1198,464,'none',18,LINE)
body+='<ellipse cx="960" cy="210" rx="270" ry="230" fill="url(#halo)"/>'
for y in [75,391]:body+=f'<path d="M36 {y}H1164" stroke="{LINE}" stroke-width="1"/>'
body+=text(38,47,'JM /',17,CYAN,700,MONO)+text(109,46,'DEVELOPER PROFILE',11,MUTED,400,MONO,extra='letter-spacing="2"')
body+='<circle cx="944" cy="42" r="3" fill="#63ead7"><animate attributeName="opacity" values="1;.25;1" dur="3s" repeatCount="indefinite"/></circle>'
body+=text(958,46,'OPEN TO OPPORTUNITIES',10,CYAN,400,MONO,extra='letter-spacing="1"')
body+=text(46,181,'João Melo',103,'url(#ink)',700,extra='letter-spacing="-6"')
body+=text(50,236,'FULL STACK DEVELOPER',24,WHITE,400,MONO,extra='letter-spacing="1"')
body+=text(50,283,'Artificial intelligence. Human curiosity.',19,MUTED)
body+=rect(50,319,244,35,'#112239',6,'#294e73')+text(66,342,'AGENTS + AUTOMATION',12,'#99caff',400,MONO,extra='letter-spacing="1"')
body+=text(312,342,'ALWAYS EXPLORING ↗',11,MUTED,400,MONO)
body+='<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -7;0 0" dur="7s" repeatCount="indefinite"/>'+torus()+'</g>'
body+='<g transform="translate(963 214)"><ellipse rx="199" ry="89" transform="rotate(-31)" fill="none" stroke="#396b8c" stroke-width=".7" stroke-dasharray="3 8"/><g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="28s" repeatCount="indefinite"/><circle cx="182" cy="0" r="4" fill="#63ead7"/><circle cx="-182" cy="0" r="2" fill="#5c9eff"/></g></g>'
body+=text(960,382,'CONTINUOUS GROWTH',9,MUTED,400,MONO,extra='text-anchor="middle" letter-spacing="3"')
body+=text(38,432,'01 / BUILD',11,MUTED,400,MONO)+text(310,432,'02 / LEARN',11,MUTED,400,MONO)+text(582,432,'03 / REPEAT',11,MUTED,400,MONO)
body+=text(1163,432,'J R M E L O 3 1 7',11,CYAN,400,MONO,extra='text-anchor="end"')
body+='<path d="M38 465H1162" stroke="url(#edge)" stroke-width="2"/>'
write('banner.svg',1200,466,'João Melo — Full Stack Developer. AI, agents and automation.',body,defs)

mobile=rect(0,0,600,580,BG,16)+rect(1,1,598,578,'none',16,LINE)
mobile+=text(28,39,'JM / DEVELOPER PROFILE',12,CYAN,400,MONO)
mobile+=text(28,125,'João Melo',73,WHITE,700,extra='letter-spacing="-4"')
mobile+=text(30,166,'FULL STACK DEVELOPER',20,WHITE,400,MONO)
mobile+=text(30,205,'Artificial intelligence. Human curiosity.',18,MUTED)
mobile+=rect(30,230,250,35,'#112239',6,'#294e73')+text(46,253,'AGENTS + AUTOMATION',13,'#99caff',400,MONO)
mobile+='<g transform="translate(-480 175) scale(.82)">'+torus()+'</g>'
mobile+=text(30,545,'BUILD / LEARN / REPEAT',12,CYAN,400,MONO)
mobile+=text(567,545,'@Jrmelo317',12,MUTED,400,MONO,extra='text-anchor="end"')
write('banner-mobile.svg',600,580,'João Melo — Full Stack Developer. AI, agents and automation.',mobile)

# Numbered section marks retain identical rhythm throughout the README.
for num,name,label in [('01','about','About'),('02','stack','Tech stack'),('03','projects','Selected projects'),('04','connect','Let’s connect')]:
    body=text(0,31,num,12,CYAN,400,MONO)+text(47,33,label,25,WHITE,700)
    start={'about':140,'stack':205,'projects':285,'connect':230}[name]
    body+=f'<path d="M{start} 25H1200" stroke="{LINE}"/>'
    write(f'section-{name}.svg',1200,54,label,body)

# Local Devicon originals, embedded as vector paths, with consistent tile frames.
def icon(name,x,y,size=36):
    root=ET.parse(ASSETS/'icons'/f'{name}.svg').getroot()
    vb=root.attrib.get('viewBox','0 0 128 128')
    children=''.join(ET.tostring(c,encoding='unicode') for c in root)
    if name in ['nextjs','express']:
        children=children.replace('#000000','#eef5ff').replace('fill="black"','fill="#eef5ff"').replace('fill="#000"','fill="#eef5ff"')
        if name=='express': children='<g fill="#eef5ff">'+children+'</g>'
    return f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="{vb}">{children}</svg>'

body=rect(0,0,1200,318,BG,14)+rect(1,1,1198,316,'none',14,LINE)
body+=text(26,34,'FRONTEND',10,MUTED,400,MONO,extra='letter-spacing="2"')
front=[('typescript','TypeScript'),('javascript','JavaScript'),('react','React'),('nextjs','Next.js'),('tailwindcss','Tailwind CSS'),('html5','HTML'),('css3','CSS')]
other=[('nodejs','Node.js'),('express','Express'),('java','Java'),('python','Python'),('gleam','Gleam')]
for i,(slug,label) in enumerate(front):
    x=26+i*166
    body+=rect(x,52,151,95,'#101c2d',9,'#213349')+icon(slug,x+57,65,36)+text(x+75.5,128,label,13,WHITE,extra='text-anchor="middle"')
body+=text(26,184,'BACKEND',10,MUTED,400,MONO,extra='letter-spacing="2"')+text(442,184,'OTHER LANGUAGES',10,MUTED,400,MONO,extra='letter-spacing="2"')
for i,(slug,label) in enumerate(other):
    x=26+i*166+(84 if i>=2 else 0)
    body+=rect(x,202,151,95,'#101c2d',9,'#213349')+icon(slug,x+57,215,36)+text(x+75.5,278,label,13,WHITE,extra='text-anchor="middle"')
body+=text(1038,240,'{ }',30,'#38536f',400,MONO,extra='text-anchor="middle"')+text(1038,270,'KEEP EXPLORING',9,MUTED,400,MONO,extra='text-anchor="middle" letter-spacing="1"')
write('stack.svg',1200,318,'Frontend: TypeScript, JavaScript, React, Next.js, Tailwind CSS, HTML, CSS. Backend: Node.js, Express. Other languages: Java, Python, Gleam.',body)

mobile=rect(0,0,600,760,BG,14)+rect(1,1,598,758,'none',14,LINE)
for label,items,top in [('FRONTEND',front,30),('BACKEND',other[:2],356),('OTHER LANGUAGES',other[2:],556)]:
    mobile+=text(24,top,label,14,MUTED,400,MONO,extra='letter-spacing="2"')
    for i,(slug,label) in enumerate(items):
        x=24+(i%4)*140; y=top+20+(i//4)*136
        mobile+=rect(x,y,130,118,'#101c2d',9,LINE)+icon(slug,x+44,y+15,42)+text(x+65,y+92,label,16,WHITE,extra='text-anchor="middle"')
write('stack-mobile.svg',600,760,'TypeScript, JavaScript, React, Next.js, Tailwind CSS, HTML, CSS, Node.js, Express, Java, Python, Gleam.',mobile)

# Project illustrations: original stylized interface artwork, not product screenshots.
def project(kind):
    movie=kind=='cinetrack'
    accent=BLUE if movie else CYAN
    title='CineTrack' if movie else 'Site DEA'
    body=rect(0,0,590,480,BG,16)+rect(1,1,588,478,'none',16,LINE)
    body+=rect(18,18,554,246,'#0f1e35' if movie else '#0d272d',10)
    body+='<path d="M18 226L572 52M18 260L572 86" stroke="'+accent+'" opacity=".07" stroke-width="50"/>'
    body+=rect(55,45,480,218,'#0c1320',9,'#34506b')
    body+='<g fill="#51667c"><circle cx="70" cy="58" r="2"/><circle cx="79" cy="58" r="2"/><circle cx="88" cy="58" r="2"/></g>'
    body+=text(296,61,'cinetrack / collection' if movie else 'dea / community store',7,MUTED,400,MONO,extra='text-anchor="middle"')
    body+='<path d="M55 69H535" stroke="#23354c"/>'
    if movie:
        body+=text(73,96,'CineTrack',17,WHITE,700)+rect(421,83,95,17,'#17335b',4)+text(468,95,'+ Add movie',7,'#96c5ff',extra='text-anchor="middle"')
        body+=rect(73,110,443,17,'#172235',4)+text(81,121,'Search your collection…',7,MUTED)
        for i in range(4):
            x=73+i*113
            body+=rect(x,139,104,106,'#172438',5)
            body+=rect(x+5,144,94,69,['#183551','#352441','#153d40','#3d2d28'][i],3)
            # Cinematic abstract poster artwork.
            body+=f'<circle cx="{x+52}" cy="171" r="20" fill="{accent}" opacity=".18"/><path d="M{x+15} 208L{x+50} 153L{x+88} 208Z" fill="#7aa9cb" opacity=".4"/>'
            body+=rect(x+8,221,54,3,'#748ba5',1)+rect(x+8,230,34,2,'#3d536c',1)
    else:
        body+=rect(55,70,480,41,'#142a3b',0)+text(74,95,'DEA',21,WHITE,700)+text(127,94,'Store / Community / Purpose',8,MUTED)+text(486,94,'Bag (2)',8,CYAN)
        body+=text(73,136,'Made to bring us together.',17,WHITE,700)
        for i in range(3):
            x=73+i*151
            body+=rect(x,149,141,95,'#152c35',5)
            # T-shirt silhouette.
            body+=f'<path d="M{x+49} 163L{x+31} 176L{x+40} 190L{x+49} 185V218H{x+92}V185L{x+101} 190L{x+110} 176L{x+92} 163L{x+81} 170H{x+60}Z" fill="{["#b8d5ca","#55869b","#d6d4bc"][i]}"/><path d="M{x+64} 185h13m-6-6v17" stroke="#254951" stroke-width="2"/>'
            body+=rect(x+8,231,58,3,'#748ba5',1)
    body+=text(26,299,'01 / FULL STACK APPLICATION' if movie else '02 / COMMUNITY STOREFRONT · FORK',10,accent,400,MONO)
    body+=text(26,342,title,33,WHITE,700,extra='letter-spacing="-1"')
    body+=f'<path d="M536 318h17v17m-17 0l17-17" fill="none" stroke="{accent}" stroke-width="2"/>'
    lines=['A personal movie collection with search, filters,','and a React interface backed by an Express API.'] if movie else ['A product catalog with a persistent cart','and an order handoff through WhatsApp.']
    for i,s in enumerate(lines):body+=text(26,376+i*23,s,15,MUTED)
    body+=f'<path d="M26 423H564" stroke="{LINE}"/>'
    tech=[('react','React'),('nodejs','Node.js'),('express','Express')] if movie else [('typescript','TypeScript'),('nextjs','Next.js'),('tailwindcss','Tailwind')]
    for i,(slug,label) in enumerate(tech):
        x=26+i*175
        body+=icon(slug,x,440,18)+text(x+26,454,label,12,WHITE)
    write(f'{kind}.svg',590,480,title+' — '+ ' '.join(lines),body)
project('cinetrack');project('site-dea')

# Full-width project rows switch to portrait cards on narrow screens.
for kind,title,subtitle,lines,tags in [
    ('cinetrack','CineTrack','01 / FULL STACK APPLICATION',['A personal movie collection with search, filters,','and a React interface backed by an Express API.'],'React / Node.js / Express'),
    ('site-dea','Site DEA','02 / COMMUNITY STOREFRONT · FORK',['A product catalog with a persistent cart','and an order handoff through WhatsApp.'],'TypeScript / Next.js / Tailwind CSS')]:
    root=ET.parse(ASSETS/f'{kind}.svg').getroot()
    illustration=''.join(ET.tostring(c,encoding='unicode') for c in root if not c.tag.endswith('title'))
    accent=BLUE if kind=='cinetrack' else CYAN
    row=rect(0,0,1200,300,BG,14)+rect(1,1,1198,298,'none',14,LINE)
    row+=f'<svg x="12" y="12" width="565" height="276" viewBox="10 10 570 270">{illustration}</svg>'
    row+=text(616,51,subtitle,11,accent,400,MONO)+text(616,105,title,39,WHITE,700)
    for i,s in enumerate(lines): row+=text(616,149+i*27,s,17,MUTED)
    row+=f'<path d="M616 220H1170" stroke="{LINE}"/>'+text(616,260,tags,14,WHITE,400,MONO)
    row+=f'<path d="M1146 78h22v22m-22 0l22-22" fill="none" stroke="{accent}" stroke-width="2"/>'
    write(f'{kind}-wide.svg',1200,300,title+' — '+' '.join(lines),row)

# Training motif: an animated lift and an upward path, deliberately quiet.
body=rect(0,0,1200,171,BG,14)+rect(1,1,1198,169,'none',14,LINE)
body+=text(31,36,'BEYOND THE KEYBOARD',10,CYAN,400,MONO,extra='letter-spacing="2"')
body+=text(31,79,'Progressive overload in the gym.',23,WHITE,700)+text(31,112,'Continuous improvement in code.',23,MUTED)
body+=text(31,146,'CONSISTENCY  /  INTENTIONAL PRACTICE  /  STEADY PROGRESS',9,MUTED,400,MONO)
body+='<path d="M680 139H1150M680 44V139" fill="none" stroke="#213349"/><path d="M697 125L752 114L801 119L854 96L905 100L956 76L1006 79L1055 48L1136 29" fill="none" stroke="#63ead7" stroke-width="1.5" opacity=".5"/>'
body+='<circle r="3" fill="#63ead7"><animateMotion dur="8s" repeatCount="indefinite" path="M697 125L752 114L801 119L854 96L905 100L956 76L1006 79L1055 48L1136 29"/></circle>'
write('beyond-code.svg',1200,171,'Progressive overload in the gym. Continuous improvement in code.',body)
body=rect(0,0,267,48,'#10243a',7,'#345875')+text(22,30,'↗',21,CYAN)+text(54,30,'FIND ME ON GITHUB',12,WHITE,400,MONO)
write('github.svg',267,48,'Find me on GitHub',body)

readme='''<p align="center">
  <picture><source media="(max-width: 600px)" srcset="./assets/banner-mobile.svg" /><img src="./assets/banner.svg" width="100%" alt="João Melo — Full Stack Developer. Artificial intelligence, agents and automation. Open to opportunities." /></picture>
</p>

<p align="center"><strong>Full stack developer focused on artificial intelligence, curious about technology, and driven by continuous growth.</strong></p>

<br />

<a id="about"></a>
<img src="./assets/section-about.svg" width="100%" alt="About" />

<p>I build across the stack, from interfaces to APIs. My current focus is artificial intelligence, especially agents and automation, while staying curious about other areas of software development.</p>

<p>I enjoy turning ideas into useful applications and exploring different languages and approaches along the way. Outside of code, I'm into weight training and bodybuilding. In both, I value consistency, intentional practice, and steady progress.</p>

<p><strong>Open to developer opportunities and conversations about full stack development and AI.</strong></p>

<br />

<a id="tech-stack"></a>
<img src="./assets/section-stack.svg" width="100%" alt="Tech stack" />

<p>Technologies used across my public projects:</p>

<p><picture><source media="(max-width: 600px)" srcset="./assets/stack-mobile.svg" /><img src="./assets/stack.svg" width="100%" alt="Frontend: TypeScript, JavaScript, React, Next.js, Tailwind CSS, HTML and CSS. Backend: Node.js and Express. Other languages: Java, Python and Gleam." /></picture></p>

<br />

<a id="selected-projects"></a>
<img src="./assets/section-projects.svg" width="100%" alt="Selected projects" />

<p align="center">
  <a href="https://github.com/Jrmelo317/WebProgrammingClass"><picture><source media="(max-width: 600px)" srcset="./assets/cinetrack.svg" /><img src="./assets/cinetrack-wide.svg" width="100%" alt="CineTrack — React, Node.js and Express. Personal movie collection with search and filters. View repository." /></picture></a>
</p>
<p align="center">
  <a href="https://github.com/Jrmelo317/site-dea"><picture><source media="(max-width: 600px)" srcset="./assets/site-dea.svg" /><img src="./assets/site-dea-wide.svg" width="100%" alt="Site DEA — Next.js, TypeScript and Tailwind CSS. Community storefront. This repository is a fork. View repository." /></picture></a>
</p>

<p><strong>CineTrack</strong> brings together a React frontend and a Node.js/Express API to manage a personal movie collection.</p>

<p><strong>Site DEA</strong> is a community storefront with a product catalog, shopping cart, and WhatsApp ordering flow. The linked repository is a fork.</p>

<p><a href="https://github.com/Jrmelo317?tab=repositories">Explore all repositories →</a></p>

<br />

<img src="./assets/beyond-code.svg" width="100%" alt="Progressive overload in the gym. Continuous improvement in code. Consistency, intentional practice, and steady progress." />

<br />
<br />

<img src="./assets/section-connect.svg" width="100%" alt="Let's connect" />

<p>Interested in building something useful or discussing an opportunity? <a href="https://github.com/Jrmelo317">Find me on GitHub</a>.</p>

<p><a href="https://github.com/Jrmelo317"><img src="./assets/github.svg" width="210" alt="Find me on GitHub" /></a></p>
'''
(ROOT/'README.md').write_text(readme)
css='''*{box-sizing:border-box}body{margin:0;background:#0d1117;color:#dce5ef;font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Arial,sans-serif}.preview-bar{display:flex;align-items:center;justify-content:space-between;gap:16px;max-width:1028px;margin:24px auto 0;padding:0 24px;color:#7e91a8;font:11px/1.5 ui-monospace,Menlo,monospace;letter-spacing:1px}.preview-bar b{color:#63ead7;font-weight:500}main{max-width:1028px;margin:20px auto 48px;padding:32px;border:1px solid #253345;border-radius:10px;background:#0d1117}a{color:#78b6ff;text-decoration:none}a:hover{text-decoration:underline}img{max-width:100%;vertical-align:middle}p{margin:14px 0 20px}p[align="center"]{text-align:center}strong{font-weight:600;color:#eef5ff}br{line-height:1.6}@media(max-width:650px){main{margin:16px 10px;padding:16px}.preview-bar{padding:0 18px;font-size:9px}body{font-size:14px}}'''
(ROOT/'preview.html').write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>João Melo / GitHub profile</title><style>'+css+'</style></head><body><div class="preview-bar"><b>JM / PROFILE PREVIEW</b><span>README CONTENT + LOCAL SVG ASSETS</span></div><main>'+readme+'</main></body></html>')
print('Generated profile SVGs, README.md and preview.html')
