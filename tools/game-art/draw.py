#!/usr/bin/env python3
"""게임 표지 그림. SVG를 만들어 이 폴더의 out/에 둔다. 그다음 render.js가 assets/img/games/*.jpg 로 굽는다.
   python3 tools/game-art/draw.py && node tools/game-art/render.js"""
import math, os, random
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
W, H = 1200, 630

def lin(i, *st, x2=0, y2=1):
    return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + ''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in [(*s, 1)[:3] for s in st]) + '</linearGradient>'
def rad(i, *st, cx='50%', cy='50%', r='50%'):
    return f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}">' + ''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in [(*s, 1)[:3] for s in st]) + '</radialGradient>'
def el(t, **k): return f'<{t} ' + ' '.join(f'{a.replace("_", "-")}="{v}"' for a, v in k.items()) + '/>'
def rect(x, y, w, h, f, **k): return el('rect', x=x, y=y, width=w, height=h, fill=f, **k)
def circ(x, y, r, f, **k): return el('circle', cx=x, cy=y, r=r, fill=f, **k)
def ell(x, y, a, b, f, **k): return el('ellipse', cx=x, cy=y, rx=a, ry=b, fill=f, **k)
def path(d, f='none', **k): return el('path', d=d, fill=f, **k)
def g(body, **k): return '<g ' + ' '.join(f'{a.replace("_", "-")}="{v}"' for a, v in k.items()) + f'>{body}</g>'
def line(d, c, w, **k): return path(d, stroke=c, stroke_width=w, stroke_linecap='round', stroke_linejoin='round', **k)

BASE = ('<filter id="b4"><feGaussianBlur stdDeviation="4"/></filter><filter id="b12" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="12"/></filter>'
        '<filter id="b30" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="30"/></filter>'
        '<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 .55 0"/></filter>')
def save(n, defs, body, grain=.16, H=H):
    v = rad('vig', ('55%', '#000', 0), ('100%', '#000', .45), r='72%')
    os.makedirs(OUT, exist_ok=True)
    open(f'{OUT}/{n}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>{BASE}{v}{defs}</defs>{body}'
        f'{rect(0,0,W,H,"url(#vig)")}<rect width="{W}" height="{H}" filter="url(#grain)" opacity="{grain}" style="mix-blend-mode:overlay"/></svg>')

# ── 팥의 인술: 경단 꼬치를 칼처럼 멘 꼬마 닌자
def ninja():
    R = random.Random(4)
    d = lin('sky', (0, '#5a1420'), (1, '#c8434a')) + rad('moon', (0, '#fff6df'), (.8, '#ffe3b4'), (1, '#ffd59a')) + lin('hood', (0, '#4a1a26'), (1, '#260c14')) \
      + rad('pk', (0, '#ffd3dc'), (1, '#f08fa6'), cx='35%', cy='30%', r='75%') + rad('wh', (0, '#ffffff'), (1, '#e9dcc6'), cx='35%', cy='30%', r='75%') + rad('gr', (0, '#cfe7a4'), (1, '#7fae4e'), cx='35%', cy='30%', r='75%')
    b = rect(0, 0, W, H, 'url(#sky)') + circ(600, 315, 330, '#ffcf8f', opacity=.35, filter='url(#b30)') + circ(600, 300, 268, 'url(#moon)')
    b += path('M0 630V520Q160 440 330 540T640 560T930 520T1200 500V630Z', '#7a1f2b') + path('M0 630V580Q220 520 420 590T820 590T1200 560V630Z', '#4d111b')
    # 지붕
    for x, s in ((130, 1), (1070, -1)):
        b += g(path('M-190 0Q-110 -20 -70 -78H70Q110 -20 190 0Z', '#2b0a12') + rect(-110, 0, 220, 140, '#3a0e18') + rect(-22, 22, 44, 58, '#ffc46b') + line('M0 22V80M-22 50H22', '#3a0e18', 5), transform=f'translate({x} 520) scale({s} 1)')
    def dango(rot):
        return g(rect(-8, -462, 16, 800, '#d9a45b', rx=8) + ''.join(circ(0, y, 62, f'url(#{c})') + ell(-20, y - 26, 16, 10, '#fff', opacity=.55) for y, c in ((-372, 'pk'), (-262, 'wh'), (-152, 'gr'))), transform=f'translate(600 330) rotate({rot})')
    b += dango(48) + dango(-48)
    # 몸, 목도리
    b += path('M395 640Q400 500 510 470H690Q800 500 805 640Z', '#341019') + path('M520 474L600 590L680 474Z', '#f3e4cf') + path('M520 474L608 600L575 640H470Z', '#4a1a26')
    b += path('M700 470Q850 450 960 520Q1010 550 1080 520Q1020 610 930 580Q820 540 700 540Z', '#ffb43c') + path('M470 452Q600 520 730 452L736 505Q600 575 464 505Z', '#ffcb5c')
    # 머리
    b += ell(600, 320, 192, 172, 'url(#hood)') + path('M420 300Q600 250 780 300Q788 380 700 408Q600 428 500 408Q412 380 420 300Z', '#ffe0c2')
    b += path('M409 292Q600 212 791 292L784 246Q600 160 416 246Z', '#e8dcc8') + g(ell(0, 0, 44, 32, '#8c2233') + ell(-10, -9, 14, 7, '#c9566a') + path('M-12 4Q0 12 14 2', stroke='#fff', stroke_width=5, stroke_linecap='round'), transform='translate(600 224) rotate(-8)')
    b += path('M420 262Q340 230 300 270Q350 262 392 300Z', '#e8dcc8') + path('M420 270Q350 290 336 340Q370 300 412 296Z', '#cdbfa8')
    for x in (528, 672):
        b += ell(x, 345, 32, 41, '#2a0c12') + ell(x, 356, 25, 27, '#a8344a') + ell(x, 350, 15, 19, '#2a0c12') + circ(x - 11, 330, 12, '#fff') + circ(x + 11, 364, 6, '#fff')
    b += line('M492 296Q522 282 552 298M648 298Q678 282 708 296', '#5a2430', 9) + ell(480, 385, 25, 12, '#ff9c94', opacity=.8) + ell(720, 385, 25, 12, '#ff9c94', opacity=.8)
    b += path('M420 372Q600 428 780 372Q760 490 600 494Q440 490 420 372Z', 'url(#hood)') 
    for _ in range(34):
        x, y, s, r = R.randint(0, W), R.randint(0, H), R.uniform(.5, 1.5), R.randint(0, 360)
        b += path('M0 0C8 -14 26 -14 30 0C26 14 8 14 0 0Z', R.choice(['#ffd7de', '#ffb7c5', '#fff0ee']), transform=f'translate({x} {y}) rotate({r}) scale({s:.2f})', opacity=.92)
    save('red-bean-ninja', d, b)

# ── 판테온의 도도: 둥근 천장의 빛 아래 도도새와 황금 도토리
def dodo():
    d = rad('bg', (0, '#51678f'), (.35, '#24314f'), (1, '#090d18'), cx='50%', cy='12%', r='90%') + lin('beam', (0, '#fff3c9', .85), (1, '#ffe9a8', .04)) + lin('body', (0, '#8fa3bf'), (1, '#3e4d6b')) \
      + lin('beak', (0, '#f6d38a'), (1, '#b9782f'), x2=1, y2=1) + rad('gold', (0, '#fff0a8'), (.5, '#f0b63a'), (1, '#a86c12'), cx='35%', cy='30%', r='80%')
    b = rect(0, 0, W, H, 'url(#bg)')
    # 격자 천장
    for i, (rx, ry) in enumerate(((190, 62), (330, 122), (480, 195), (640, 280), (810, 380))):
        b += path(f'M{600-rx} 60A{rx} {ry} 0 0 0 {600+rx} 60', stroke='#93a8d0', stroke_width=3, opacity=.5 - i * .06)
    for k in range(-9, 10):
        a = math.radians(90 + k * 10.2)
        b += path(f'M{600+110*math.cos(a):.0f} {60+34*math.sin(a):.0f}L{600+820*math.cos(a):.0f} {60+384*math.sin(a):.0f}', stroke='#93a8d0', stroke_width=3, opacity=.32)
    b += path('M505 50L230 630H970L695 50Z', 'url(#beam)', filter='url(#b12)') + ell(600, 48, 112, 36, '#fffbe6') + ell(600, 48, 150, 56, '#fff3c9', opacity=.5, filter='url(#b12)')
    # 좀비 관객
    R = random.Random(8)
    for x in list(range(20, 400, 74)) + list(range(830, 1210, 74)):
        h = R.randint(150, 215); t = R.randint(-10, 10)
        b += g(path(f'M-52 0V{-h+70}Q-48 {-h+30} -14 {-h+24}H14Q48 {-h+30} 52 {-h+70}V0Z', '#070a13') + ell(0, -h, 27, 33, '#070a13') + circ(-10, -h - 2, 5, '#b8ff6a') + circ(10, -h - 2, 5, '#b8ff6a') + circ(0, -h, 26, '#b8ff6a', opacity=.18, filter='url(#b12)'), transform=f'translate({x} 640) rotate({t})')
    # 도도
    b += ell(600, 606, 230, 22, '#000', opacity=.45)
    b += line('M540 540V604M540 604L500 612M540 604L560 614M660 540V604M660 604L622 612M660 604L684 614', '#d99a3d', 15)
    b += path('M760 380Q860 330 850 260Q880 330 860 370Q910 330 915 285Q930 370 860 430Q820 470 770 460Z', '#dfe8f5')
    b += path('M430 200Q500 150 560 215Q600 290 640 300Q800 300 810 430Q810 560 620 565Q440 565 432 420Q432 360 470 310Z', 'url(#body)')
    b += path('M600 380Q720 340 775 420Q760 500 650 500Q590 470 600 380Z', '#2f3c58') + line('M640 420Q700 400 750 430M645 455Q700 440 742 462', '#8fa3bf', 6)
    b += path('M470 330Q450 440 510 540Q440 500 434 420Q434 365 470 330Z', '#c6d3e6', opacity=.5)
    b += circ(480, 210, 88, 'url(#body)') + path('M440 158Q352 150 296 214Q258 262 282 330Q300 306 318 292Q390 300 440 262Q470 210 440 158Z', 'url(#beak)') + path('M318 292Q360 272 428 246', stroke='#7a4a16', stroke_width=5) + path('M282 330Q258 262 296 214Q306 206 316 200Q296 260 318 292Q300 306 282 330Z', '#7a4a16', opacity=.55) + ell(372, 196, 11, 5, '#7a4a16')
    b += circ(480, 196, 31, '#fdf6e0') + circ(474, 198, 17, '#131a2c') + circ(467, 190, 7, '#fff') + circ(480, 196, 42, 'none', stroke='#f0b63a', stroke_width=8) + line('M516 218Q560 300 540 380', '#f0b63a', 4)
    b += path('M500 126Q490 70 520 60Q515 95 530 118ZM520 128Q530 78 562 78Q545 105 548 132Z', '#dfe8f5')
    # 도토리
    b += circ(296, 420, 78, '#ffd460', opacity=.55, filter='url(#b30)') + g(path('M-38 -8Q-40 48 0 70Q40 48 38 -8Z', 'url(#gold)') + path('M-46 -6Q-44 -44 0 -46Q44 -44 46 -6Q0 10 -46 -6Z', '#8a5418') + line('M0 -46Q2 -62 14 -68', '#8a5418', 9) + ell(-15, 16, 7, 17, '#fff', opacity=.6), transform='translate(296 410) rotate(14)')
    save('pantheon-dodo', d, b)

# ── 검은 호가창: 캔들이 빌딩인 비 오는 밤, 붉은 우산
def orderbook():
    R = random.Random(12)
    d = lin('n', (0, '#050608'), (.7, '#16181d'), (1, '#0a0b0e')) + lin('red', (0, '#ff4a38'), (1, '#8d0f0c')) + lin('dk', (0, '#3a3f49'), (1, '#15171c')) + lin('fade', (0, '#0a0b0e', .15), (1, '#0a0b0e', .95))
    b = rect(0, 0, W, H, 'url(#n)') + circ(930, 170, 220, '#d9281e', opacity=.38, filter='url(#b30)')
    hs = [(190, 90), (240, 60), (170, 120), (280, 80), (220, 40), (300, 100), (250, 70), (340, 60), (290, 110), (390, 50), (440, 40)]
    c = ''
    for i, (h, w) in enumerate(hs):
        x = 20 + i * 108; up = i in (3, 5, 7, 9, 10); f = 'url(#red)' if up else 'url(#dk)'
        c += rect(x + 33, 470 - h - w, 8, w + 4, '#e23a2c' if up else '#4a505c') + rect(x, 470 - h, 74, h, f)
        for yy in range(int(482 - h), 455, 26):
            for xx in (12, 32, 52):
                if R.random() < .5: c += rect(x + xx, yy, 11, 13, '#ffd9a0' if up else '#c9cfda', opacity=round(R.uniform(.35, .95), 2))
    b += c + rect(0, 470, W, 160, '#0b0c10') + g(c, transform='translate(0 940) scale(1 -1)', opacity=.35, filter='url(#b4)') + rect(0, 470, W, 160, 'url(#fade)')
    b += line('M40 330L150 350L260 270L370 300L480 200L590 235L700 150L810 190L920 90L1030 120L1190 30', '#ff5a45', 6, opacity=.95) + line('M40 330L150 350L260 270L370 300L480 200L590 235L700 150L810 190L920 90L1030 120L1190 30', '#ff5a45', 18, opacity=.3, filter='url(#b12)')
    # 우산 쓴 사람
    b += ell(500, 604, 200, 16, '#ff3a2a', opacity=.35, filter='url(#b12)') + rect(200, 0, 600, 0, '#000')
    m = path('M444 600L456 430Q450 340 500 328Q550 340 544 430L556 600H512L502 470L488 600Z', '#020203') + ell(500, 300, 25, 30, '#020203') + path('M462 288H538L528 280Q526 250 500 250Q474 250 472 280Z', '#020203') + path('M452 350Q420 420 440 500H470Z', '#020203') + rect(424, 492, 56, 42, '#020203', rx=4) + path('M548 350Q576 350 562 300L552 262L564 258L580 320Q584 390 540 392Z', '#020203')
    b += g(m, stroke='#ff5a45', stroke_width=2.5, stroke_opacity=.7)
    b += line('M560 330V130', '#0a0a0c', 9) + path('M330 212Q350 78 560 66Q770 78 790 212Q752 184 714 212Q676 184 637 212Q598 184 560 212Q522 184 483 212Q444 184 406 212Q368 184 330 212Z', 'url(#red)') + line('M560 66Q480 110 483 212M560 66Q640 110 637 212M560 66Q410 100 406 212M560 66Q710 100 714 212', '#6e0a08', 4)
    for _ in range(150):
        x, y, l = R.randint(-20, W), R.randint(-40, H), R.randint(24, 70)
        b += line(f'M{x} {y}l{-l*.22:.0f} {l}', '#cfd8e6', R.choice([1, 1.5, 2.2]), opacity=round(R.uniform(.12, .5), 2))
    save('black-orderbook', d, b)

# ── 온실의 회전목마: 밤 온실 속에서 빛나는 회전목마
def horse(x, y, s, body, mane, sad, gh=False):
    p = rect(-5, -330, 10, 560, '#f3cf7a' if not gh else '#e8fff4')
    p += path('M-86 -8Q-60 -46 -6 -38Q36 -34 56 -62L70 -122Q78 -150 106 -152L112 -172L122 -150Q150 -132 164 -100Q168 -84 152 -82Q134 -84 122 -96Q116 -60 104 -20Q98 14 78 26L104 62L88 104L74 98L82 68L46 34Q0 44 -44 32L-60 66L-34 104L-50 112L-80 70L-78 26Q-100 14 -86 -8Z', body)
    p += path('M-50 26L-96 62L-122 100L-134 90L-112 50L-84 12ZM60 24L122 44L140 86L126 92L110 60L58 40Z', body)
    p += path('M106 -152Q74 -156 60 -118Q40 -80 30 -44Q56 -50 66 -74Q60 -92 78 -98Q74 -118 92 -124Q92 -142 106 -152Z', mane) + path('M-86 -10Q-132 -20 -140 40Q-128 26 -116 36Q-112 10 -84 10Z', mane)
    p += path('M-34 -44Q0 -62 36 -48L30 -6Q0 8 -30 -6Z', sad) + line('M-30 -6Q0 8 30 -6', '#f3cf7a', 5) + line('M112 -96L104 -44M128 -140L118 -98L152 -86', '#f3cf7a', 5) + circ(132, -122, 5, '#1d2b26')
    return g(p, transform=f'translate({x} {y}) scale({s})')
def carousel():
    R = random.Random(5)
    d = lin('bg', (0, '#0d2a2a'), (1, '#1d4a3c')) + rad('glow', (0, '#ffe7a0', .95), (.5, '#ffc25c', .45), (1, '#ffb040', 0)) + lin('floor', (0, '#f0c470'), (1, '#8a5a24')) + lin('cream', (0, '#fffaf0'), (1, '#e6cfa8')) + lin('gh', (0, '#d9fff0', .75), (1, '#a6efd6', .25))
    b = rect(0, 0, W, H, 'url(#bg)') + ell(600, 350, 620, 400, 'url(#glow)')
    gl = ''
    for x in range(60, 1200, 90): gl += f'M{x} 630V{int(60+((x-600)/560)**2*250)}'
    gl += 'M20 630V310Q180 40 600 20Q1020 40 1180 310V630M20 330H1180M20 480H1180M90 200H1110'
    b += line(gl, '#bfe8d6', 5, opacity=.42)
    # 지붕
    b += rect(560, 160, 80, 380, '#e2b45c') + rect(574, 160, 14, 380, '#fff1c4')
    b += horse(300, 400, .8, '#c9a2a0', '#7d3f46', '#2f6e5d') + horse(918, 392, .8, '#8fb0c4', '#33566d', '#a8433f')
    n = 10; pts = [250 + i * 70 for i in range(n + 1)]
    for i in range(n): b += path(f'M600 34L{pts[i]-0} 172H{pts[i+1]}Z', '#c23b3f' if i % 2 else '#fff3dc')
    for i in range(n): b += path(f'M{pts[i]} 172H{pts[i+1]}V200A35 30 0 0 1 {pts[i]} 200Z', '#fff3dc' if i % 2 else '#c23b3f')
    b += rect(240, 164, 720, 14, '#f3cf7a', rx=7) + circ(600, 30, 15, '#f3cf7a')
    for x in range(262, 960, 45): b += circ(x, 171, 16, '#fff2b0', opacity=.7, filter='url(#b4)') + circ(x, 171, 7, '#fffbe2')
    b += horse(600, 400, 1.22, 'url(#cream)', '#d8963c', '#b8323a')
    b += ell(600, 560, 430, 46, 'url(#floor)') + path('M170 560A430 46 0 0 0 1030 560V590A430 46 0 0 1 170 590Z', '#a8433f') + ''.join(circ(200 + i * 100, 588 + 26 * (1 - ((i - 4) / 4) ** 2), 6, '#fff2b0') for i in range(9))
    # 얼굴 없는 아이
    b += g(ell(0, -118, 27, 31, 'url(#gh)') + path('M-26 -84H26L44 0H-44Z', 'url(#gh)') + line('M-14 0V34M14 0V34M-28 -70L-46 -20M28 -70L62 -104', '#c9f7e6', 11, opacity=.6), transform='translate(1048 566) scale(1.15)') + ell(1048, 480, 70, 110, '#bfffe6', opacity=.22, filter='url(#b12)')
    for x0, sg in ((0, 1), (1200, -1)):
        for i in range(26):
            x, y, r = x0 + sg * R.randint(-10, 210 if sg > 0 else 90), R.randint(400, 640), R.randint(-80, 80)
            b += path('M0 0C20 -26 62 -22 84 0C62 22 20 26 0 0Z', R.choice(['#0f3a30', '#17513f', '#1f6a4c', '#0b2c27']), transform=f'translate({x} {y}) rotate({r}) scale({sg} 1)')
        for i in range(6):
            x, y = x0 + sg * R.randint(20, 170 if sg > 0 else 80), R.randint(440, 610)
            b += circ(x, y, 21, '#f4a6a8') + circ(x, y, 14, '#e4777f') + circ(x - 2, y - 2, 6, '#b8444f')
    save('greenhouse-carousel', d, b)

# ── 명주 반 필: 두 사람이 나눠 쥔 비단
def silk():
    R = random.Random(2)
    d = lin('bg', (0, '#141a3a'), (.62, '#3c3f72'), (1, '#c98a7a')) + lin('s1', (0, '#fff3d2'), (.5, '#e9cf98'), (1, '#c9a566'), x2=1, y2=.4) + rad('mo', (0, '#fff7e2'), (1, '#ffe7b8')) + lin('hill', (0, '#1b1f42'), (1, '#0d1027'))
    b = rect(0, 0, W, H, 'url(#bg)') + circ(600, 205, 210, '#ffe2ae', opacity=.35, filter='url(#b30)') + circ(600, 205, 128, 'url(#mo)')
    for _ in range(60): b += circ(R.randint(0, W), R.randint(0, 300), R.choice([1, 1.6, 2.2]), '#fff', opacity=round(R.uniform(.3, .9), 2))
    b += path('M0 470Q200 360 420 450T820 430T1200 440V630H0Z', '#2a2e5a') + path('M0 540Q300 470 600 545T1200 520V630H0Z', 'url(#hill)')
    # 비단 두 자락
    L = 'M262 402C330 330 392 470 456 380C500 318 530 330 552 344L560 372L546 392L562 416L548 440L556 462C520 446 486 470 452 506C390 566 330 450 262 486Z'
    b += path(L, '#000', opacity=.3, transform='translate(8 22)', filter='url(#b12)') + path(L, 'url(#s1)') + line('M270 430C332 362 394 500 458 410C500 350 530 360 548 370M270 462C332 400 392 534 454 446C496 392 526 398 546 408', '#a9813f', 3.5, opacity=.6)
    b += line('M272 410C336 340 396 480 460 390C504 328 532 340 552 352', '#c22f3d', 8)
    b += g(path(L, 'url(#s1)') + line('M270 430C332 362 394 500 458 410C500 350 530 360 548 370M270 462C332 400 392 534 454 446C496 392 526 398 546 408', '#a9813f', 3.5, opacity=.6) + line('M272 410C336 340 396 480 460 390C504 328 532 340 552 352', '#c22f3d', 8), transform='translate(1200 0) scale(-1 1)')
    b += line('M556 392C580 360 596 440 612 404S636 372 646 404', '#ff4b57', 5) + line('M556 392C580 360 596 440 612 404S636 372 646 404', '#ff4b57', 14, opacity=.4, filter='url(#b4)')
    for x, y, r in ((556, 356, 20), (640, 446, -30), (600, 330, 60), (584, 470, 10)): b += line(f'M{x} {y}q10 -10 22 2', '#fff3d2', 2.5, transform=f'rotate({r} {x} {y})')
    # 순이(한복)
    b += g(path('M-20 -150Q-96 -20 -104 128H104Q96 -20 34 -150Z', '#d8495a') + path('M-20 -150Q-50 -40 -48 128H-10Q-10 -40 6 -150Z', '#b5313f') + path('M-42 -214Q0 -236 44 -214L54 -138Q0 -118 -48 -138Z', '#fff4e0') + path('M30 -206Q84 -178 120 -136L104 -102Q56 -130 24 -152Z', '#fff4e0') + line('M2 -200L-6 -146M2 -200L26 -128', '#d8495a', 9) + circ(116, -116, 15, '#ffd9bd')
        + circ(2, -262, 40, '#ffd9bd') + path('M-40 -256Q-46 -314 4 -312Q48 -310 42 -262Q30 -292 0 -290Q-26 -286 -34 -240Z', '#17131f') + line('M-34 -262Q-60 -220 -52 -160', '#17131f', 17) + circ(-52, -156, 9, '#ff4b57') + line('M20 -262q8 5 15 0', '#17131f', 4) + circ(26, -246, 6, '#ff9c94', opacity=.7), transform='translate(158 512)')
    # 태형(군복, 배낭)
    b += g(path('M-46 -40L-40 128H-6L0 0L10 128H44L48 -40Z', '#39452f') + path('M-52 -214Q0 -238 48 -214L54 -26H-54Z', '#5a6b43') + rect(26, -208, 62, 118, '#7d6a42', rx=14) + rect(26, -208, 62, 28, '#97815a', rx=12) + path('M-34 -206Q-86 -178 -120 -136L-104 -102Q-56 -130 -26 -152Z', '#66784c') + rect(-54, -64, 108, 15, '#2c3322') + circ(-116, -116, 15, '#f2c6a4')
        + circ(-2, -262, 38, '#f2c6a4') + path('M-52 -266Q-50 -322 0 -322Q48 -322 50 -266Q0 -282 -52 -266Z', '#49573a') + line('M-20 -258q-8 5 -15 0', '#17131f', 4) + line('M-32 -258Q-30 -226 -6 -222', '#2c3322', 4), transform='translate(1042 512)')
    save('half-bolt-silk', d, b)

# ── 동의 스택: 끝없이 쌓인 동의서 꼭대기의 사람과 지켜보는 대리인
def consent():
    R = random.Random(9)
    d = lin('bg', (0, '#0e3b3c'), (.55, '#2e8073'), (1, '#bfe3cc')) + rad('eye', (0, '#fff'), (.18, '#ff5148'), (.5, '#b3161d'), (1, '#3a060b')) + lin('pp', (0, '#ffffff'), (1, '#dfeee2'), x2=1, y2=0) + lin('ray', (0, '#ff5a50', .6), (1, '#ff5a50', .02)) + lin('ring', (0, '#f4fff8'), (1, '#7fb5a5'))
    b = rect(0, 0, W, H, 'url(#bg)')
    for i in range(26): b += path('M' + ' '.join(f'{x} {40+i*24+16*math.sin(x/70+i*.55):.0f}' for x in range(0, 1201, 24)), stroke='#d8f5e6', stroke_width=1.4, opacity=.22)
    for i in range(17):
        x = i * 74 - 20; h = R.randint(70, 230)
        b += rect(x, 630 - h, 66, h, '#1b5a55', opacity=.75) + ''.join(rect(x + a, yy, 9, 12, '#d9ffe9', opacity=.65) for yy in range(644 - h, 620, 28) for a in (12, 30, 47) if R.random() < .4)
    # 대리인의 눈
    b += path('M905 150L470 290L690 300Z', 'url(#ray)') + circ(930, 150, 150, '#ff4a42', opacity=.35, filter='url(#b30)') + circ(930, 150, 104, 'url(#ring)') + circ(930, 150, 84, '#0a2326') + circ(916, 156, 60, 'url(#eye)') + ell(890, 116, 22, 12, '#fff', opacity=.7, transform='rotate(-35 890 116)')
    for a in range(0, 360, 30): b += circ(930 + 94 * math.cos(math.radians(a)), 150 + 94 * math.sin(math.radians(a)), 4, '#1b5a55')
    # 서류 탑
    y = 640; off = 0; k = 0
    while y > 292:
        w = 400 - k * 4 + R.randint(-14, 14); off = 30 * math.sin(k * .42) + R.randint(-10, 10); x = 580 - w / 2 + off; t = R.uniform(-2.2, 2.2)
        p = path(f'M{x:.0f} {y}l48 -30h{w-96:.0f}l48 30Z', '#fff' if k % 2 else '#eef8f0') + rect(round(x), y, round(w), 15, 'url(#pp)') + rect(round(x), y + 11, round(w), 5, '#8dbcab')
        if k % 3 == 1: p += rect(round(x + w * .62), y + 1, 44, 11, '#e2453f', rx=3)
        b += g(p, transform=f'rotate({t:.1f} 580 {y})'); y -= 19; k += 1
    top = y + 19
    b += g(path('M-150 0L-104 -34H104L150 0Z', '#fff') + g(circ(0, 0, 40, 'none', stroke='#e2332f', stroke_width=8) + line('M-17 0L-4 14L20 -13', '#e2332f', 10), transform='translate(66 -16) scale(1 .42)') + line('M-96 -10H-10M-86 -20H-20', '#9cc4b4', 4), transform=f'translate(580 {top})')
    # 사람
    b += g(path('M-26 -20Q-34 -84 0 -92Q34 -84 26 -20Z', '#16323a') + circ(4, -112, 23, '#ffd9bd') + path('M-19 -108Q-24 -142 6 -140Q34 -136 26 -112Q14 -126 0 -122Q-8 -112 -10 -98Z', '#161a22') + path('M-24 -26H30Q62 -26 64 0V34H46V2L-20 0Z', '#25505a') + line('M20 -72L50 -58L66 -84', '#16323a', 13) + circ(67, -88, 8, '#ffd9bd'), transform=f'translate(520 {top-14}) scale(1.12)')
    for x, y, r in ((250, 210, -20), (330, 420, 25), (170, 380, 12), (860, 420, -18), (1040, 360, 22), (400, 110, 14)):
        b += g(rect(-34, -44, 68, 88, '#fbfffc', rx=3) + line('M-20 -26H20M-20 -10H20M-20 6H8', '#a3cbbb', 5) + circ(15, 25, 11, 'none', stroke='#e2332f', stroke_width=5), transform=f'translate({x} {y}) rotate({r}) skewX(-8)')
    save('consent-stack', d, b)

# ── 머피의 법칙: 버터 바른 쪽으로 GPU에 떨어지는 토스트
def murphy():
    R = random.Random(6)
    d = lin('bg', (0, '#0a1038'), (1, '#2438a0')) + lin('gpu', (0, '#33447f'), (1, '#131c47')) + rad('fire', (0, '#fff6b0'), (.35, '#ffc83a'), (.7, '#f0532d'), (1, '#e8452c', 0)) + lin('crust', (0, '#e0913f'), (1, '#8f4a18')) + lin('but', (0, '#fff29a'), (1, '#ffcf33')) + rad('fan', (0, '#4fc1c6'), (.3, '#1c2a63'), (1, '#0b1236'))
    b = rect(0, 0, W, H, 'url(#bg)')
    for i in range(13): b += line(f'M{i*100} 0V{630}', '#5a70ea', 1.5, opacity=.25)
    for i in range(7): b += line(f'M0 {i*100}H1200', '#5a70ea', 1.5, opacity=.25)
    b += ell(600, 430, 380, 190, '#ff5a2c', opacity=.5, filter='url(#b30)')
    # 불꽃
    for x, s, c in ((430, 1.0, '#f0532d'), (770, 1.05, '#f0532d'), (520, 1.25, '#ff8a2c'), (690, 1.2, '#ff8a2c'), (600, 1.35, '#ffc83a')):
        b += path('M0 0C-70 -20 -76 -90 -36 -136C-34 -106 -14 -100 -10 -120C-6 -160 6 -180 26 -204C22 -160 72 -120 66 -56C62 -14 34 2 0 0Z', c, transform=f'translate({x} 462) scale({s})')
    b += path('M600 462C552 446 552 398 590 356C592 386 616 380 622 350C658 396 656 450 600 462Z', '#fff6b0')
    # 그래픽카드
    b += path('M170 440H1030L1090 600H110Z', '#060a22', opacity=.6, filter='url(#b12)')
    b += rect(150, 440, 900, 156, 'url(#gpu)', rx=22) + rect(150, 440, 900, 156, 'none', rx=22, stroke='#6f86ff', stroke_width=4) + rect(150, 578, 900, 7, '#4fc1c6') + rect(118, 424, 26, 190, '#a9b6e6', rx=5) + rect(330, 596, 420, 20, '#f2c14a')
    for x in range(338, 745, 18): b += rect(x, 596, 5, 20, '#131c47')
    for x in (300, 600, 900):
        b += circ(x, 517, 66, '#080d2a') + circ(x, 517, 60, 'url(#fan)')
        for a in range(0, 360, 45): b += path('M0 -12Q26 -34 20 -56Q-6 -56 -12 -14Z', '#8fa2f5' if x != 600 else '#ff9a6a', transform=f'translate({x} 517) rotate({a})', opacity=.85)
        b += circ(x, 517, 15, '#dfe6ff' if x != 600 else '#ffe08a')
    # 토스트
    for x, y, l in ((420, 40, 90), (470, 10, 60), (770, 20, 100), (730, 90, 50), (390, 160, 60), (820, 170, 60)): b += line(f'M{x} {y}v{l}', '#dfe6ff', 6, opacity=.5)
    t = path('M-150 34Q-176 -4 -146 -36Q-120 -60 0 -60Q120 -60 146 -36Q176 -4 150 34Q0 62 -150 34Z', 'url(#crust)') + path('M-138 38Q0 66 138 38Q150 58 126 66Q0 88 -126 66Q-150 58 -138 38Z', '#ffe2a8')
    t += path('M-116 66Q0 88 116 64Q124 80 108 88Q98 92 96 116Q92 138 80 116Q76 96 50 98Q34 100 32 142Q26 172 14 142Q12 102 -14 100Q-42 98 -44 120Q-52 140 -60 116Q-64 94 -92 92Q-124 86 -116 66Z', 'url(#but)')
    t += g(ell(-46, -10, 12, 16, '#3a1a08') + ell(46, -10, 12, 16, '#3a1a08') + circ(-42, -16, 5, '#fff') + circ(50, -16, 5, '#fff') + ell(0, 18, 14, 18, '#3a1a08') + line('M-66 -38L-34 -46M66 -38L34 -46', '#3a1a08', 7))
    b += g(t, transform='translate(600 176) rotate(-9) scale(1.18)')
    for _ in range(46):
        a = R.uniform(-math.pi, 0); r = R.uniform(150, 420); x, y = 600 + r * 1.1 * math.cos(a), 450 + r * .8 * math.sin(a)
        b += circ(round(x), round(y), round(R.uniform(2, 6), 1), R.choice(['#ffe08a', '#ff8a4a', '#f7e463']), opacity=round(R.uniform(.5, 1), 2))
    save('murphy', d, b)

# ── 새벽 당직: 붉은 경보가 뜬 모니터 앞의 부엉이
def owl():
    R = random.Random(3)
    d = lin('bg', (0, '#1a0f2b'), (1, '#43264f')) + lin('ow', (0, '#a994c6'), (1, '#6d5a87')) + lin('scr', (0, '#2a0f22'), (1, '#160a18')) + lin('ar', (0, '#ff6f8f', .7), (1, '#ff6f8f', 0)) + lin('desk', (0, '#7a4a5a'), (1, '#3a1f33')) + rad('iris', (0, '#ffd35e'), (1, '#f08a2c'))
    b = rect(0, 0, W, H, 'url(#bg)') + rect(70, 50, 330, 330, '#0d0a22', rx=14)
    for _ in range(26): b += circ(R.randint(84, 386), R.randint(64, 366), R.choice([1.5, 2.2, 3]), '#fff', opacity=.8)
    b += circ(300, 140, 48, '#fff1c9') + circ(320, 126, 44, '#0d0a22') + line('M235 50V380M70 215H400', '#5c3a68', 12) + rect(70, 50, 330, 330, 'none', rx=14, stroke='#5c3a68', stroke_width=14)
    b += circ(850, 300, 330, '#ff5f86', opacity=.32, filter='url(#b30)')
    # 모니터
    b += rect(800, 470, 60, 70, '#241428') + rect(730, 530, 200, 18, '#241428', rx=8) + rect(570, 110, 530, 372, '#0d0713', rx=24) + rect(590, 130, 490, 332, 'url(#scr)', rx=12)
    for y in (200, 270, 340, 410): b += line(f'M606 {y}H1064', '#ff9ab0', 1.5, opacity=.25)
    c = 'M604 400L660 392L700 404L742 386L780 396L812 372L842 390L872 220L892 320L916 170L944 290L968 190L1000 240L1030 176L1066 200'
    b += path(c + 'V450H604Z', 'url(#ar)') + line(c, '#ff5f86', 18, opacity=.5, filter='url(#b12)') + line(c, '#ff8fa8', 8) + g(path('M0 -44L48 38H-48Z', '#ffd35e', stroke='#ffd35e', stroke_width=14, stroke_linejoin='round') + line('M0 -14V10', '#3a1522', 12) + circ(0, 28, 7, '#3a1522'), transform='translate(692 226)')
    b += rect(0, 540, W, 90, 'url(#desk)') + rect(0, 540, W, 6, '#b07a88')
    # 부엉이
    b += ell(400, 560, 230, 22, '#000', opacity=.4)
    b += path('M230 556C186 400 200 250 222 158Q290 176 318 214H482Q510 176 578 158C600 250 614 400 570 556Z', 'url(#ow)') + path('M470 214H482Q510 176 578 158C600 250 614 400 570 556H500C560 430 540 300 470 214Z', '#ff7f9c', opacity=.35)
    b += path('M292 556C272 420 312 356 400 356S528 420 508 556Z', '#e6d6ec') + line('M330 432q24 28 48 0M422 432q24 28 48 0M376 490q24 28 48 0M306 500q18 22 38 2M458 502q20 20 38 -2', '#8f7aa8', 11)
    for x in (322, 478):
        b += circ(x, 294, 82, '#f8f0f4') + circ(x + 10, 298, 52, 'url(#iris)') + circ(x + 14, 300, 34, '#1b1022') + circ(x + 28, 284, 13, '#fff') + circ(x + 2, 316, 6, '#fff')
        b += path(f'M{x+22} 316l7 -14l7 -12l6 18l8 -10', stroke='#ff8fa8', stroke_width=3)
    b += path(f'M240 262Q322 180 404 262Q322 226 240 262ZM396 262Q478 180 560 262Q478 226 396 262Z', '#6d5a87') + path('M372 322H428L400 376Z', '#ffb35c') + path('M372 322H428L414 348H386Z', '#ffd08a')
    b += path('M224 158L204 104L262 166ZM576 158L596 104L538 166Z', '#a994c6')
    # 컵, 김
    b += rect(96, 452, 100, 100, '#ffc7a0', rx=14) + path('M100 476H70Q44 476 46 504T84 530H100', stroke='#ffc7a0', stroke_width=15) + rect(96, 452, 100, 18, '#5a2f22', rx=9) + line('M126 430q-14 -22 0 -42t0 -42M164 430q-14 -22 0 -42t0 -42', '#fff', 7, opacity=.4)
    b += path('M560 552L596 520H900L936 552Z', '#1c1022') + ''.join(rect(612 + i * 28 - (j * 5), 525 + j * 9, 21, 6, '#ff9ab0' if (i + j) % 7 == 0 else '#6d5a87', rx=2) for i in range(10) for j in range(3))
    b += path('M520 470Q600 470 640 520Q600 552 540 548Q500 520 520 470Z', '#8571a2')
    save('night-duty', d, b)

if __name__ == '__main__':
    for f in (ninja, dodo, orderbook, carousel, silk, consent, murphy, owl): f()
    import scenes  # 게임 속 장면 그림
