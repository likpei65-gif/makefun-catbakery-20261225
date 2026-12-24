
import os, zlib, struct, math
W=H=1024
px=bytearray(W*H*3)
def rect(x,y,w,h,c):
    x,y=int(x),int(y); w,h=int(w),int(h)
    x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return
    row=bytes(c)*(x1-x0)
    for yy in range(y0,y1):
        i=(yy*W+x0)*3; px[i:i+len(row)]=row
def circ(cx,cy,r,c):
    for yy in range(int(cy-r),int(cy+r)+1):
        if 0<=yy<H:
            dx=int((max(0,r*r-(yy-cy)**2))**.5); rect(cx-dx,yy,2*dx+1,1,c)
def ell(cx,cy,rx,ry,c):
    for yy in range(int(cy-ry),int(cy+ry)+1):
        if 0<=yy<H:
            t=(yy-cy)/ry; dx=int(rx*(max(0,1-t*t))**.5); rect(cx-dx,yy,2*dx+1,1,c)
def tri(x1,y1,x2,y2,x3,y3,c):
    miny,maxy=int(min(y1,y2,y3)),int(max(y1,y2,y3))
    for yy in range(miny,maxy+1):
        xs=[]
        for (ax,ay,bx,by) in [(x1,y1,x2,y2),(x2,y2,x3,y3),(x3,y3,x1,y1)]:
            if ay==by: continue
            if min(ay,by)<=yy<max(ay,by): xs.append(ax+(yy-ay)*(bx-ax)/(by-ay))
        if len(xs)>=2: rect(min(xs),yy,max(xs)-min(xs)+1,1,c)
def save():
    raw=b''.join(b'\x00'+bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
    def chunk(t,d): return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
    png=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',W,H,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(raw,6))+chunk(b'IEND',b'')
    os.makedirs('/output',exist_ok=True)
    open('/output/entry.png','wb').write(png)


# bakery room, night
rect(0,0,W,720,(58,44,66)); rect(0,720,W,304,(96,64,44))
for i in range(8): rect(0,720+i*40,W,4,(76,50,34))
# window with snow + moon
rect(70,70,300,360,(30,42,78)); circ(290,150,38,(240,238,210))
import random; random.seed(7)
for _ in range(90): circ(random.randint(80,360),random.randint(80,420),3,(240,244,255))
rect(70,70,300,14,(120,84,52)); rect(70,416,300,14,(120,84,52)); rect(70,70,14,360,(120,84,52)); rect(356,70,14,360,(120,84,52)); rect(213,70,12,360,(120,84,52))
# garland + lights
for i in range(14):
    x=60+i*68; y=48+int(26*abs((i%4)-1.5)); circ(x,y,16,(46,120,66)); circ(x,y+16,8,[(232,70,70),(250,200,80),(120,200,250)][i%3])
# oven right, glowing
rect(700,330,280,390,(70,70,80)); rect(730,400,220,190,(40,26,22)); rect(745,420,190,150,(250,140,50)); rect(745,520,190,50,(252,190,80))
for i in range(4): circ(750+i*55,365,16,(30,30,36))
rect(700,700,280,20,(50,50,58))
# counter center
rect(300,640,460,34,(150,104,64)); rect(320,674,420,180,(120,82,50))
for i in range(5): rect(340+i*84,700,64,120,(104,70,42))
# flour dust + breads on counter
ell(430,638,120,14,(250,248,240)); ell(650,638,110,14,(250,248,240))
for (x,c) in [(380,(222,164,92)),(470,(236,182,104)),(640,(222,164,92))]:
    ell(x,612,52,30,c); 
    for k in range(3): rect(x-30+k*26,596,16,5,(180,120,60))
# gingerbread house left of counter
rect(120,560,150,120,(150,96,56)); tri(105,560,285,560,195,480,(120,72,40))
rect(175,610,40,70,(90,52,30)); circ(150,590,10,(250,250,250)); circ(240,590,10,(250,250,250)); circ(195,530,10,(232,70,70))
# cat baker center, standing on stool behind counter
rect(500,820,90,16,(90,60,38)); rect(515,836,14,70,(90,60,38)); rect(562,836,14,70,(90,60,38))
ell(545,560,86,110,(240,150,70))          # body
circ(545,420,78,(246,166,84))             # head
tri(482,372,512,372,490,300,(246,166,84)); tri(578,372,608,372,600,300,(246,166,84))  # ears
tri(490,360,506,360,494,318,(250,190,180)); tri(586,360,600,360,598,318,(250,190,180))
for i in range(4): rect(500+i*26,352,10,26,(214,120,52))  # stripes
circ(515,425,10,(40,32,28)); circ(575,425,10,(40,32,28))
circ(518,421,3,(255,255,255)); circ(578,421,3,(255,255,255))
tri(536,448,554,448,545,460,(220,110,120))  # nose
ell(545,478,26,12,(250,220,200))
for s in (-1,1):
    for k in range(3): rect(545+s*44-(70 if s<0 else 0),440+k*12,70,3,(250,240,225))
# chef hat
ell(545,330,86,44,(252,252,250)); circ(495,306,42,(252,252,250)); circ(545,288,48,(252,252,250)); circ(595,306,42,(252,252,250))
rect(475,336,140,26,(238,238,234))
# apron + scarf
tri(492,520,598,520,575,660,(250,248,242)); tri(492,520,515,660,575,660,(250,248,242))
rect(488,492,114,26,(200,52,58)); rect(580,510,26,80,(200,52,58))
# paws: one holding tray with croissants, one raised shushing
ell(400,600,64,20,(200,200,208))
for x in (368,404,440): ell(x,582,26,16,(236,182,104))
ell(452,612,34,26,(246,166,84))
ell(648,470,30,52,(246,166,84)); circ(652,414,26,(250,190,130))
# tail curling with flour pawprints
for i in range(10): circ(640+i*16,640-int(60*__import__('math').sin(i/9*3.14)),20,(240,150,70))
for (x,y) in [(250,900),(340,940),(760,920),(850,960)]: ell(x,y,22,14,(250,248,240))
# hanging sign: closed
rect(820,120,150,90,(120,84,52)); rect(832,132,126,66,(250,244,224))
for i,w in enumerate([90,60]): rect(850,148+i*28,w,10,(90,60,38))
save()
