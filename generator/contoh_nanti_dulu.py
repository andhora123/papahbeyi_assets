import sys
from lib import *
S=[]
# 1
call=('#1d3b2f',circ(0,-62,34,'#dfe9e2')+circ(0,-72,13,'#7d9b8c')+'<path d="M-24 -40 Q0 -66 24 -40Z" fill="#7d9b8c"/>'+circ(-28,62,19,'#e5483d')+circ(28,62,19,'#35c46a'))
room=wall('#f6dcae','#e3b27c')+glow(170,90,150,'#fff3cf',.8)
a=room+f'<g filter="url(#b3)">{rect(120,70,170,130,"#fff8ea",4,"stroke=\"#9a6a3f\" stroke-width=\"12\"")}<path d="M130 190 L190 115 L225 160 L250 135 L282 190Z" fill="#7fae8d"/>{sofa("#c0704a","#d08058")}{plant(985,400,1.2)}</g>'+avatar(540,T,K)+ring(860,300,'#fff')+hand(860,300,phone(call))
w=window(60,60,330,310,sky('#4b3a78','#e8795a','#ffc777')+mosque(200,372,.95,'#33264f'))
b=wall('#d9a678','#a86c4c')+w+''.join(f'<path d="M{312+i*24} {150-i*13} Q{334+i*26} {172} {312+i*24} {194+i*13}" stroke="#ffe9b8" stroke-width="8" fill="none" stroke-linecap="round" opacity="{1-i*.22}"/>' for i in range(3))+f'<g filter="url(#b3)">{sofa("#a85c3c","#b96c48")}</g>'+avatar(620,T,K,'half')+hand(925,330,phone(('#eef2ff',''.join(rect(-48,-126+i*76,96,62,c,8) for i,c in enumerate(('#ff9b7a','#8ab6ff','#ffd36b'))))))
S.append(duo(a,['hp bunyi,','langsung diangkat.'],b,['adzan bunyi,','“bentar, 5 menit lagi.”']))
# 2
def office(h,m,a,b,s1,s2,s3): return wall(a,b)+'<g filter="url(#b3)">'+window(50,50,360,320,sky(s1,s2,s3)+''.join(rect(60+i*62,370-h2,50,h2,'#5d7391' if i%2 else '#748aa8') for i,h2 in enumerate((150,220,110,250,170))),'#e9edf2')+'</g>'+clock(910,150,92,h,m)
desk=rect(0,520,W,160,'url(#wood)')
lap=g(rect(-150,-190,300,196,'#c9ced8',14,'filter="url(#sh)"')+circ(0,-92,16,'#eef1f6')+rect(-180,4,360,18,'#aab0bd',9),190,520)
a=office(12,50,'#dfe8ee','#b9cad6','#7fc4f0','#c9e8fb','#eef8ff')+avatar(560,T,K)+desk+lap+g(rect(-34,-74,68,78,'#e0523e',10)+'<path d="M34 -58 q34 0 34 28 q0 26 -34 26" stroke="#e0523e" stroke-width="11" fill="none"/>',900,522)
b=office(2,40,'#f0d9b8','#d3a877','#f7b267','#ffd79a','#fff0cf')+avatar(560,T,K,'wide','open')+desk+lap+''.join(f'<path d="M{x} {y} q-15 26 0 36 q15 -10 0 -36Z" fill="#7fd0f5"/>' for x,y in((735,95),(765,160)))
S.append(duo(a,['meeting jam 1,','datang 10 menit lebih awal.'],b,['dzuhur jam 12,','ingetnya jam setengah 3.']))
# 3
night=wall('#28315c','#151a38')+'<g filter="url(#b3)">'+window(60,50,280,270,sky('#0d1433','#26336b','#4a5794')+stars(60,300)+circ(140,120,34,'#ffeeb8'),'#56629a')+rect(-20,360,1120,340,'#3c4a86',60)+rect(110,330,860,260,'#dfe3f5',70)+'</g>'
a=night+glow(850,300,150,'#8fc3ff',.75)+avatar(540,T,K,tint='brightness(.86) saturate(.9) hue-rotate(-6deg)')+hand(870,300,phone(('#111',rect(-59,-140,118,242,'#ff6f91',15)+'<path d="M-18 -46 L26 -20 L-18 6Z" fill="#fff"/>'+''.join(circ(42,20+i*26,8,'#fff') for i in range(3)))))+g('<path d="M0 12 C-50 -30 -18 -62 0 -36 C18 -62 50 -30 0 12Z" fill="#ff5d7d"/>',735,120,.8)+g('<path d="M0 12 C-50 -30 -18 -62 0 -36 C18 -62 50 -30 0 12Z" fill="#ff5d7d"/>',985,85,1.05)
b=wall('#6b4b3a','#3b2a26')+glow(150,150,130,'#ffcf7a',.8)+'<path d="M95 190 L125 95 H195 L225 190Z" fill="#ffdf9c"/>'+rect(153,190,14,330,'#8a5a36')+avatar(470,T+18,K,'closed','flat',tint='brightness(.95)')+rect(0,540,W,140,'url(#wood)')+quran_open(840,400,.98)+''.join(f'<text x="{x}" y="{y}" font-family="Montserrat" font-weight="800" font-size="{s}" fill="#fff" opacity="{o}">z</text>' for x,y,s,o in((690,170,46,.7),(735,125,62,.85),(795,78,84,1)))
S.append(duo(a,['scroll hp sejam,','gak berasa.'],b,['ngaji 5 menit,','ngantuk.']))
# 4
low=('#1c1113',rect(-36,-62,66,38,'none',7,'stroke="#fff" stroke-width="5"')+rect(33,-51,7,16,'#fff',2)+rect(-30,-56,11,26,'#ff3b30',2)+'<text x="0" y="32" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="42" fill="#ff5147">3%</text>')
a=wall('#f3c0a6','#d97f66')+f'<g filter="url(#b3)">{sofa("#8d4a4a","#a05757")}{plant(110,400,1.2)}</g>'+avatar(520,T,K,'wide','open')+ring(860,300,'#fff')+hand(860,300,phone(low))+''.join(f'<path d="M{x} {y} q-15 26 0 36 q15 -10 0 -36Z" fill="#7fd0f5"/>' for x,y in((300,110),(275,175)))
web='<path d="M0 0 L150 22 M0 0 L120 100 M0 0 L28 150 M75 11 Q70 45 60 50 Q35 60 14 75 M118 17 Q108 68 92 78 Q60 98 22 118" stroke="#fff" stroke-width="3" fill="none" opacity=".7"/>'
b=wall('#cfd8c2','#9fae93')+rect(655,70,390,360,'#7a4a28',8)+rect(673,88,354,324,'#5d3820')+g(web,673,88)+quran_closed(850,300,1.02,True)+rect(655,408,390,24,'#94603a',4)+avatar(360,T,K)+hand(640,420,g(rect(-52,-70,104,104,'#fff',12,'filter="url(#sh)"')+'<path d="M-20 -88 q-14 -22 0 -42 M16 -88 q-14 -22 0 -42" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".8"/>'))
S.append(duo(a,['baterai hp 3%,','panik nyari charger.'],b,['Qur’an sampai berdebu,','santai aja.']))
# 5
city=''.join(rect(i*98-10,900-h,86,h+400,c) for i,(h,c) in enumerate(zip((210,330,160,390,250,300,180,420,260,340,200),('#1c2550','#232e60')*6)))
import random; r=random.Random(5)
city+=''.join(rect(r.randint(0,1060),r.randint(560,900),12,16,'#ffd67d',2,'opacity=".75"') for _ in range(70))
S.append(sky('#0b1030','#1d2658','#3e4684')+stars(120,560)+circ(945,520,58,'#fff0c0')+glow(945,520,110,'#ffe9a8',.35)+f'<g filter="url(#b3)">{city}{mosque(250,960,1.25,"#10173a")}</g>'+avatar(540,560,.58,'half','flat',tint='brightness(.8) saturate(.85)')+rect(0,1200,W,150,'url(#fade)')+text(['kita bukan gak punya waktu.','','kita cuma sering','ngasih Allah waktu sisa.'],150,62,76))
# 6
shelf=lambda:''.join(rect(40+i*44,120+(i%3)*14,36,190-(i%3)*14,c,4) for i,c in enumerate(('#b65b45','#4a7a8c','#d6a24a','#5e8a62','#8a5a86')))+rect(20,310,260,18,'#8a5630',4)
a=wall('#d8cbb8','#a8977f')+f'<g filter="url(#b3)">{shelf()}</g>'+avatar(470,T,K,'','sad')+rect(0,540,W,140,'url(#wood)')+quran_closed(860,395,1.25)
b=wall('#ffe7b0','#f2b76a')+glow(860,250,190,'#fff6d0',.9)+f'<g filter="url(#b3)">{shelf()}</g>'+avatar(470,T+14,K,peci=True)+rect(0,540,W,140,'url(#wood)')+quran_open(850,395,1.05)
S.append(duo(a,['belum sanggup 1 juz,','gak jadi ngaji.'],b,['belum sanggup 1 juz,','1 ayat dulu, tiap hari.']))
# 7
arch=lambda x,k,f:g(f'<path d="M-150 700 V120 Q-150 -40 0 -130 Q150 -40 150 120 V700Z" fill="{f}"/>',x,0,k)
d,f7=grad('#ffe3a3','#ffc07a','#f59c6b')
S.append(wall('#17624f','#0b3a31')+d+g(arch(0,1,'#e6c25a'),540,250,2.55)+g(arch(0,1,f7),540,266,2.45)+f'<g filter="url(#b3)">{mosque(345,1130,1.0,"#c9745a","#ffe9b0")}</g>'+glow(760,420,120,'#fff4cf',.9)+avatar(540,760,.46,peci=True)+rect(0,1200,W,150,'url(#fade)')
 +text(['“Amalan yang paling','dicintai Allah adalah yang','terus-menerus,','walaupun sedikit.”'],270,56,72)+text(['HR. Bukhari 6464 & Muslim 783'],590,34,40,'#ffe08a'))
# 8
S.append(sky('#2b2a63','#c9607a','#ffbf7d')+stars(50,350)+f'<g filter="url(#b3)">{glow(760,760,200,"#ffe2a0",.8)}{mosque(700,1010,2.0,"#3a2350")}<path d="M-40 960 Q300 900 1120 990 V1400 H-40Z" fill="#2c1c42"/></g>'+avatar(330,790,.345,peci=True,tint='brightness(.93)')+rect(0,1150,W,200,'url(#fade)')
 +text(['adzan masih bisa dijawab','“bentar lagi.”','','kalau Allah yang manggil pulang,','gak ada “bentar lagi.”'],150,54,74)+text(['yuk, shalat dulu.'],1290,50,60,'#ffe08a'))
render(S,sys.argv[1])
