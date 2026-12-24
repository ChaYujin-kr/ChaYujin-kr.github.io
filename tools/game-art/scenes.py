"""게임 속 장면 그림 (1200x480). draw.py가 끝에서 불러온다."""
import math, random
from draw import *
H = 480
def bg(*st): return lin('bg', *st), rect(0, 0, W, H, 'url(#bg)')
def glow(x, y, r, c, o=.4): return circ(x, y, r, c, opacity=o, filter='url(#b30)')
def put(n, d, b): save('scenes/' + n, d, b, H=480)
os.makedirs(os.path.join(OUT, 'scenes'), exist_ok=True)
def steam(x, y, s=1): return line(f'M{x} {y}q{-16*s} {-26*s} 0 {-50*s}t0 {-50*s}', '#fff', 7 * s, opacity=.4)

# 판테온의 도도 ─ 달빛 아래 콩 아홉 알
d, b = bg((0, '#0b1122'), (1, '#2b3a5e')); d += lin('bm', (0, '#fff6d0', .8), (1, '#fff0b8', .08))
b += path('M520 0H680L900 480H300Z', 'url(#bm)', filter='url(#b12)') + ell(600, 380, 330, 76, '#8fa3cc', opacity=.35) + ell(600, 380, 330, 76, 'none', stroke='#dfe8ff', stroke_width=4, opacity=.5)
for x in (60, 190, 1010, 1140): b += rect(x - 32, 60, 64, 420, '#1a2542') + line(f'M{x-14} 70V480M{x+8} 70V480', '#33446e', 5) + rect(x - 46, 40, 92, 28, '#33446e')
for i in range(9): a = i * 40 * math.pi / 180; x, y = 600 + 220 * math.cos(a), 380 + 48 * math.sin(a); b += ell(x + 6, y + 9, 26, 8, '#000', opacity=.4) + ell(x, y, 25, 17, '#0a0a12') + ell(x - 7, y - 6, 8, 4, '#fff', opacity=.8)
b += g(path('M0 -44L12 -13L44 -12L19 8L28 40L0 21L-28 40L-19 8L-44 -12L-12 -13Z', 'none', stroke='#ffe08a', stroke_width=5, stroke_dasharray='9 8'), transform='translate(600 130)'); put('pantheon-dodo-beans', d, b)
# 별자리 망토가 사라진 행거
d, b = bg((0, '#2a1a3a'), (1, '#5a3557')); b += glow(610, 200, 210, '#ffd98c', .35) + line('M110 90H1090M150 90V450M1050 90V450', '#d9b25f', 13)
for x, c in ((240, '#c9425a'), (380, '#e9dcc0'), (820, '#4a8f8a'), (960, '#c9a0dc')): b += line(f'M{x} 90V118', '#d9b25f', 5) + path(f'M{x-20} 122H{x+20}L{x+58} 160L{x+44} 220L{x+72} 410H{x-72}L{x-44} 220L{x-58} 160Z', c) + path(f'M{x} 122L{x+44} 220L{x+72} 410H{x+8}Z', '#000', opacity=.16)
b += path('M578 122H642L700 180L740 420H480L520 180Z', '#fff', fill_opacity=.05, stroke='#ffe08a', stroke_width=4, stroke_dasharray='12 10')
pts = [(560, 200), (630, 230), (600, 290), (680, 320), (560, 360), (640, 390)]
b += line('M' + 'L'.join(f'{x} {y}' for x, y in pts), '#ffe08a', 2, opacity=.6) + ''.join(circ(x, y, 7, '#fff2b8') for x, y in pts) + line('M610 90V122', '#d9b25f', 5); put('pantheon-dodo-backstage', d, b)
# 와인잔을 든 반지 낀 손과 피자
d, b = bg((0, '#1d0f1c'), (1, '#5c1f38')); b += glow(420, 210, 200, '#ff9a6a', .35) + rect(0, 400, W, 80, '#2a1320')
b += path('M340 90H500Q508 230 420 240Q332 230 340 90Z', '#ffffff', opacity=.25) + path('M343 140H497Q496 232 420 236Q344 232 343 140Z', '#b3203f') + line('M420 240V380M360 392H480', '#f3dfe8', 10) + line('M360 105Q356 170 380 206', '#fff', 7, opacity=.6)
b += path('M0 300Q170 250 300 268L400 262Q452 262 450 288Q448 306 410 306L450 312Q474 326 456 346L420 350Q440 366 420 380L340 392Q200 420 0 410Z', '#f0c6a8') + path('M0 280Q90 262 180 262L200 412Q90 420 0 424Z', '#4a1a55') + line('M196 268L214 408', '#ffd460', 7)
for x, y, c in ((372, 284, '#5ad1ff'), (392, 328, '#7dff9a'), (364, 368, '#ff5a7a')): b += ell(x, y, 13, 21, 'none', stroke='#ffd460', stroke_width=9) + circ(x, y - 18, 11, c)
b += g(path('M0 -150L170 130Q0 190 -170 130Z', '#f5c04a') + path('M-170 130Q0 190 170 130L180 158Q0 224 -180 158Z', '#c97f35') + ''.join(g(path('M-24 -16H24L14 20H-14Z', '#ffe98a', stroke='#d99a1e', stroke_width=5), transform=f'translate({x} {y}) rotate({r})') for x, y, r in ((0, -40, 10), (-50, 60, -20), (56, 74, 30), (4, 110, 0))) + ''.join(circ(x, y, 19, '#e2574a') for x, y in ((-6, 30), (90, 124), (-96, 118))), transform='translate(890 220) rotate(16)'); put('pantheon-dodo-count', d, b)

# 검은 호가창 ─ 바
d, b = bg((0, '#0b0908'), (1, '#2b120d')); b += glow(330, 120, 190, '#ff8a3a', .5) + glow(840, 260, 160, '#ffae4a', .35) + path('M260 60H400L440 150H220Z', '#d9281e') + line('M330 0V60', '#555', 6) + rect(0, 370, W, 110, '#3a1a12') + rect(0, 370, W, 7, '#a8503a')
for i, h in enumerate((130, 170, 150, 190, 140, 165)): x = 500 + i * 44; b += rect(x, 330 - h + 40, 30, h, ['#5a2a16', '#2b3a2a', '#7a3a12'][i % 3], rx=5) + rect(x + 9, 330 - h + 4, 12, 44, '#222') + rect(x + 3, 330 - h + 100, 24, 34, '#d8c8a8')
b += path('M790 230H920L906 390H804Z', '#fff', opacity=.2) + path('M797 310H913L906 388H804Z', '#e0912c') + g(rect(-28, -28, 56, 56, '#fff', opacity=.55, rx=8), transform='translate(850 318) rotate(18)') + line('M806 244L814 376', '#fff', 5, opacity=.5)
b += path('M40 480Q50 290 170 280Q290 290 300 480Z', '#050505') + ell(170, 220, 52, 60, '#050505') + path('M960 480Q970 260 1080 250Q1200 260 1200 480Z', '#050505') + ell(1080, 190, 54, 62, '#050505') + path('M1010 172H1150L1124 160Q1120 112 1080 112Q1040 112 1036 160Z', '#050505'); put('black-orderbook-bar', d, b)
# 비 오는 밤의 트램
R = random.Random(5); d, b = bg((0, '#08090c'), (1, '#1d2129'))
for x in range(0, 1200, 90): b += rect(x, 90 + R.randint(0, 90), 82, 330, '#12151b')
b += glow(1050, 330, 120, '#ffd9a0', .6) + rect(140, 130, 920, 250, '#b3201a', rx=26) + rect(140, 300, 920, 80, '#7a100d') + rect(180, 165, 840, 116, '#ffe1a8', rx=8) + ''.join(rect(x, 165, 12, 116, '#7a100d') for x in (340, 510, 680, 850)) + circ(280, 392, 30, '#050505') + circ(420, 392, 30, '#050505') + circ(790, 392, 30, '#050505') + circ(930, 392, 30, '#050505') + rect(980, 320, 50, 26, '#fff6d8', rx=8) + line('M600 130L560 70H680L640 130M0 68H1200', '#4a505c', 6)
b += path('M560 281Q562 226 600 222Q638 226 640 281Z', '#4a4f59') + circ(600, 204, 21, '#c9b49f') + path('M577 206Q574 176 600 176Q628 176 624 214L616 196H584Z', '#2a2024') + path('M735 281Q737 230 770 226Q805 230 807 281Z', '#0a0a0a') + circ(770, 208, 20, '#0a0a0a') + rect(0, 418, W, 62, '#0b0c10') + line('M0 430H1200', '#ff5a45', 3, opacity=.5)
for _ in range(110): x, y, l = R.randint(0, W), R.randint(-20, H), R.randint(24, 60); b += line(f'M{x} {y}l{-l*.2:.0f} {l}', '#cfd8e6', 1.8, opacity=round(R.uniform(.15, .5), 2))
put('black-orderbook-tram', d, b)
# 산속 벙커
R = random.Random(8); d, b = bg((0, '#1a1f29'), (1, '#4a5361')); d += rad('dr', (0, '#8b95a3'), (1, '#39414c')); b += path('M0 480V210L170 90L300 190L470 20L640 130L800 10L980 150L1200 60V480Z', '#0d1015') + path('M470 20L640 130L610 160L540 120L500 170L430 110ZM800 10L980 150L900 140L850 190L770 90Z', '#dfe7f0')
b += glow(600, 330, 190, '#ff3a2a', .4) + circ(600, 330, 142, '#23282f') + circ(600, 330, 122, 'url(#dr)') + ''.join(circ(600 + 102 * math.cos(a * math.pi / 6), 330 + 102 * math.sin(a * math.pi / 6), 8, '#1c2026') for a in range(12)) + circ(600, 330, 52, 'none', stroke='#1c2026', stroke_width=12) + line('M600 250V410M520 330H680M544 274L656 386M656 274L544 386', '#1c2026', 10) + circ(600, 330, 18, '#d9281e') + rect(782, 300, 62, 88, '#11151a', rx=6) + ''.join(circ(798 + (i % 3) * 15, 322 + (i // 3) * 17, 5, '#ff5a45' if i in (0, 1, 8) else '#6a7482') for i in range(12))
b += path('M330 480L342 330Q345 280 380 276Q415 280 418 330L430 480Z', '#030303') + circ(380, 250, 24, '#030303') + rect(0, 448, W, 32, '#e6edf5')
for _ in range(120): b += circ(R.randint(0, W), R.randint(0, H), R.choice([2, 3, 4]), '#fff', opacity=round(R.uniform(.4, .95), 2))
put('black-orderbook-bunker', d, b)

# 명주 반 필 ─ 감 말리는 처마
d, b = bg((0, '#ffe7bd'), (1, '#f2b37a')); b += circ(930, 130, 80, '#fff6dd') + path('M0 330Q260 210 520 300T1200 250V480H0Z', '#c98a5a') + path('M0 0H1200V66Q600 96 0 66Z', '#4a3a3a') + ''.join(circ(x, 74, 17, '#6a5555') for x in range(16, 1200, 42)) + rect(90, 80, 34, 400, '#7a4a30') + rect(1080, 80, 34, 400, '#7a4a30')
for i in range(12):
    x = 180 + i * 74; b += line(f'M{x} 84V{300 if i%2 else 256}', '#8a6a4a', 4)
    for k in range(4 if i % 2 else 3): y = 128 + k * 54; b += ell(x, y, 25, 23, '#ea6d23') + ell(x - 8, y - 7, 8, 6, '#ffc07a', opacity=.8) + path(f'M{x-13} {y-20}L{x} {y-12}L{x+13} {y-20}L{x} {y-27}Z', '#5a6a34')
b += rect(260, 400, 680, 26, '#9a6238', rx=6) + rect(300, 424, 22, 56, '#7a4a30') + rect(880, 424, 22, 56, '#7a4a30') + g(path('M-54 0Q-60 -80 0 -88Q60 -80 54 0Z', '#e9ddc6') + circ(0, -112, 30, '#ffd9bd') + path('M-31 -110Q-32 -146 0 -146Q32 -146 31 -110Q0 -134 -31 -110Z', '#e6e6ea') + circ(24, -138, 13, '#e6e6ea'), transform='translate(500 402)') + g(path('M-58 0Q-62 -86 0 -94Q62 -86 58 0Z', '#5f7488') + circ(0, -120, 31, '#f2c6a4') + path('M-31 -124Q-26 -154 0 -154Q26 -154 31 -124Q0 -140 -31 -124Z', '#f4f4f6'), transform='translate(690 402)') + line('M540 372Q580 360 600 384T660 372', '#ea6d23', 8); put('half-bolt-silk-yard', d, b)
# 1951년 눈 덮인 다리 밑
R = random.Random(11); d, b = bg((0, '#141b33'), (1, '#4a5a7e')); b += path('M0 480V390Q300 330 620 390T1200 370V480Z', '#dfe8f5') + rect(0, 90, W, 62, '#252c44') + rect(0, 78, W, 16, '#e9f0fa') + ''.join(path(f'M{x} 152H{x+90}L{x+76} 420H{x+14}Z', '#1c2238') for x in (150, 950))
b += glow(600, 330, 170, '#ffc46b', .6)
for i in range(11): x = 60 + i * 108; b += circ(x, 48, 10, '#0c1122') + path(f'M{x-14} 80Q{x-14} 56 {x} 56Q{x+14} 56 {x+14} 80Z', '#0c1122')
b += path('M430 420Q428 290 490 270Q540 262 566 320L590 420Z', '#4c5a3a') + circ(520, 240, 32, '#f2c6a4') + path('M482 236Q482 194 522 192Q562 192 562 238Q522 224 482 236Z', '#38452c') + path('M540 300Q600 320 640 340L628 362Q570 356 530 336Z', '#4c5a3a')
b += path('M700 430Q690 300 760 290Q830 296 836 430Z', '#7a5a68') + circ(752, 258, 30, '#ffd9bd') + path('M722 262Q716 222 754 222Q792 222 786 280Q776 244 750 242Q732 244 722 262Z', '#17131f')
b += path('M590 372Q600 322 660 320Q722 322 728 370Q700 410 650 408Q604 408 590 372Z', '#f3dfae') + line('M600 386Q650 350 722 380', '#c22f3d', 7) + circ(660, 346, 20, '#ffd2b8') + line('M652 346q4 4 8 0M664 346q4 4 8 0', '#6a3a2a', 3)
for _ in range(120): b += circ(R.randint(0, W), R.randint(0, H), R.choice([2, 3, 4.5]), '#fff', opacity=round(R.uniform(.4, .95), 2))
put('half-bolt-silk-bridge', d, b)
# 맞닿은 두 폭
d, b = bg((0, '#6a4430'), (1, '#a8744a')); b += ''.join(line(f'M0 {y}H1200', '#4a2c1e', 5, opacity=.5) for y in range(40, 480, 80)) + glow(600, 230, 280, '#ffe3a8', .45)
def cloth(c1, c2, patch): return path('M0 70Q-140 40 -270 74T-500 60V390Q-380 420 -250 388T0 396Z', c1) + ''.join(line(f'M-490 {y}Q-370 {y+26} -250 {y}T0 {y}', c2, 3, opacity=.45) for y in range(130, 390, 44)) + line('M-500 96Q-380 124 -250 96T0 96', '#c22f3d', 9) + patch
b += g(cloth('#f4e3b6', '#b8955a', ''), transform='translate(594 0)') + g(cloth('#d9bf92', '#94713f', rect(-330, 210, 90, 80, '#c9a27a', transform='rotate(6 -300 250)', stroke='#7a5530', stroke_width=5, stroke_dasharray='10 8') + rect(-150, 290, 70, 56, '#e6cfa8', stroke='#7a5530', stroke_width=5, stroke_dasharray='10 8')), transform='translate(606 0) scale(-1 1)')
b += path('M250 480Q300 380 380 350L440 318Q470 312 466 336L430 366Q440 400 400 430L360 480Z', '#eebf9d') + path('M950 480Q900 380 820 350L760 318Q730 312 734 336L770 366Q760 400 800 430L840 480Z', '#e3ae8a'); put('half-bolt-silk-joined', d, b)

# 동의 스택 ─ 묻는 개찰구
d, b = bg((0, '#d8efe2'), (1, '#8fc2b2')); b += ''.join(path('M' + ' '.join(f'{x} {30+i*30+12*math.sin(x/60+i*.6):.0f}' for x in range(0, 1201, 30)), stroke='#5a9a8a', stroke_width=1.4, opacity=.35) for i in range(16)) + rect(0, 410, W, 70, '#5a9a8a')
for i, x in enumerate((130, 420, 710, 1000)): r = i == 2; b += rect(x, 210, 80, 210, '#fbfffc', rx=14) + rect(x + 14, 228, 52, 40, '#0f3a3a', rx=6) + circ(x + 40, 248, 10, '#e2332f' if r else '#4fd18f') + (rect(x - 190, 282, 190, 22, '#e2332f', rx=8) if r else line(f'M{x} 290L{x-60} 220', '#4fa98a', 16))
b += path('M560 410L568 280Q572 236 604 232Q638 236 640 280L648 410Z', '#3a4a52') + circ(604, 200, 28, '#f2c6a4') + path('M576 198Q574 168 604 168Q634 168 632 198Q604 184 576 198Z', '#f4f4f6') + line('M640 290L700 270', '#3a4a52', 16) + line('M552 300L540 410', '#7a4a30', 8)
b += path('M540 24H850Q872 24 872 46V116Q872 138 850 138H760L735 166L728 138H540Q518 138 518 116V46Q518 24 540 24Z', '#fff', stroke='#e2332f', stroke_width=6) + ''.join('<text x="%d" y="112" font-size="84" font-weight="800" font-family="sans-serif" fill="#e2332f">?</text>' % x for x in (568, 668, 768))
for x in (400, 320, 240): b += path(f'M{x-32} 410L{x-24} 290Q{x-20} 252 {x} 250Q{x+20} 252 {x+24} 290L{x+32} 410Z', '#1b5a55') + circ(x, 222, 25, '#1b5a55')
put('consent-stack-gate', d, b)
# 조율사의 피아노
d, b = bg((0, '#2a1d1a'), (1, '#6a4a34')); b += glow(790, 120, 240, '#ffd08a', .5) + line('M790 0V70', '#1a1210', 6) + path('M740 70H840L870 124H710Z', '#e2a24a') + rect(330, 130, 560, 290, '#20130f', rx=8) + rect(360, 158, 500, 116, '#7a5230') + ''.join(line(f'M{x} 158V274', '#e9d6a6', 2.5, opacity=.8) for x in range(376, 856, 14)) + rect(310, 292, 600, 44, '#3a2219', rx=5) + rect(330, 300, 560, 32, '#fffaf0') + ''.join(rect(x, 300, 2, 32, '#8a7a6a') for x in range(358, 890, 28)) + ''.join(rect(350 + i * 28, 300, 15, 19, '#111') for i in range(19) if i % 7 not in (2, 6)) + rect(0, 420, W, 60, '#1a100c')
b += line('M' + ' '.join(f'{x} {100+34*math.sin((x-20)/300*math.pi)*math.sin(x/7):.0f}' for x in range(20, 320, 3)), '#ffd08a', 4) + path('M900 440Q900 290 985 270Q1070 290 1076 440Z', '#2f7a72') + circ(980, 224, 40, '#ffd9bd') + path('M938 226Q930 172 984 172Q1034 174 1026 262Q1018 288 1000 280Q1014 230 990 204Q960 200 938 226Z', '#17131f') + line('M920 330L840 262', '#2f7a72', 24) + line('M836 262L812 200', '#c9d2d6', 11) + circ(836, 260, 13, '#ffd9bd') + rect(930, 440, 110, 12, '#7a4a30') + g(rect(-26, -26, 52, 52, '#fff', rx=9) + ''.join(circ(x, y, 5.5, '#e2332f') for x, y in ((-12, -12), (12, 12), (0, 0))), transform='translate(200 396) rotate(12)')
put('consent-stack-piano', d, b)
# 저절로 일하는 야간조
d, b = bg((0, '#061f22'), (1, '#10474a'))
for row, (y, s) in enumerate(((60, .72), (215, 1.0))):
    n = 6 if row == 0 else 4
    for i in range(n):
        x = 110 + i * (196 if row == 0 else 290) + (0 if row == 0 else 50); hot = row == 1 and i == 2; c = '#ff5148' if hot else '#7be0b8'
        b += glow(x, y + 60, 90 * s, c, .25) + rect(x - 78 * s, y, 156 * s, 104 * s, '#031012', rx=7) + rect(x - 70 * s, y + 8 * s, 140 * s, 88 * s, '#0d3a3a')
        b += (path(f'M{x-54} {y+52}H{x-20}L{x-8} {y+24}L{x+8} {y+80}L{x+20} {y+52}H{x+54}', stroke=c, stroke_width=0) + line(f'M{x-56} {y+54}H{x+56}', c, 6)) if hot else ''.join(rect(round(x - 58 * s), round(y + (20 + k * 16) * s), round((60 + (k * 37 + i * 23) % 56) * s), round(6 * s), c, opacity=.85) for k in range(4))
        b += ell(x, y + 132 * s, 25 * s, 28 * s, '#020a0b') + path(f'M{x-48*s:.0f} {y+230*s:.0f}Q{x-46*s:.0f} {y+160*s:.0f} {x} {y+156*s:.0f}Q{x+46*s:.0f} {y+160*s:.0f} {x+48*s:.0f} {y+230*s:.0f}Z', '#020a0b')
put('consent-stack-office', d, b)
