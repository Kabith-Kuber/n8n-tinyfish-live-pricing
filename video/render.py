"""Render a caption-first partner concept from the committed verified run."""
import json, math, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT=Path(__file__).resolve().parents[1]
RUN=json.loads((ROOT/'examples'/'live-run.json').read_text())
OUT=ROOT/'video'/'tinyfish-n8n-partner-demo.mp4'
W,H,FPS,DURATION=1280,720,20,75
INK='#19322c'; DEEP='#10251f'; CREAM='#f7f8f4'; WHITE='#ffffff'; ORANGE='#eb5b35'; MUTED='#73817a'; LINE='#dce5dc'; GREEN='#6bd299'
FONT='C:/Windows/Fonts/NHaasGroteskTXPro-Rg.ttf'; BOLD='C:/Windows/Fonts/arialbd.ttf'
def f(size,bold=False): return ImageFont.truetype(BOLD if bold else FONT,size)
def ease(x):
    x=max(0,min(1,x)); return x*x*(3-2*x)
def alpha(t,a,b): return ease((t-a)/(b-a)) if b>a else 1
def rr(d,xy,r,fill,outline=None,width=1): d.rounded_rectangle(xy,radius=r,fill=fill,outline=outline,width=width)
def txt(d,xy,s,size=32,color=INK,bold=False): d.text(xy,s,font=f(size,bold),fill=color)
def tag(d,s,x=70,y=58,color=ORANGE): txt(d,(x,y),s,16,color,True)
def grid(d,dark=False):
    c='#244138' if dark else '#e7ece4'
    for x in range(0,W,80): d.line((x,0,x,H),fill=c,width=1)
    for y in range(0,H,80): d.line((0,y,W,y),fill=c,width=1)
def footer(d,t,dark=False):
    c='#8fa99a' if dark else '#8b988e'
    d.line((70,670,1210,670),fill=c,width=1)
    txt(d,(70,681),'TINYFISH × N8N   /   VERIFIED RUN REPLAY',13,c,True)
    txt(d,(1145,681),f'{int(t):02d} / 75',13,c,True)
def header(d,dark=False):
    rr(d,(70,56,106,92),8,ORANGE);txt(d,(79,57),'tf',24,WHITE,True)
    txt(d,(120,60),'TinyFish',24,WHITE if dark else INK,True)
    txt(d,(230,60),'×',24,ORANGE,True)
    txt(d,(257,60),'n8n',24,WHITE if dark else INK,True)
def scene(t):
    if t<9: return 0,t
    if t<20: return 1,t-9
    if t<33: return 2,t-20
    if t<47: return 3,t-33
    if t<62: return 4,t-47
    if t<70: return 5,t-62
    return 6,t-70
def draw_frame(t):
    sid,local=scene(t)
    dark=sid in (0,2,3,6)
    im=Image.new('RGB',(W,H),DEEP if dark else CREAM);d=ImageDraw.Draw(im)
    grid(d,dark);header(d,dark)
    if sid==0:
        p=alpha(local,.3,1.1)
        x=round(70+(1-p)*-100)
        tag(d,'THE WEB IS THE MISSING STEP',70,153,GREEN)
        txt(d,(x,218),'Give your workflow',75,WHITE,True)
        orange_x=70+int(900*alpha(local,1.0,2.3))
        rr(d,(70,322,orange_x,333),5,ORANGE)
        txt(d,(70,352),'a browser.',103,ORANGE,True)
        txt(d,(74,540),'n8n directs the flow. TinyFish works on the live web.',26,'#c5dbcb')
    elif sid==1:
        tag(d,'01 / THE PROBLEM',70,150)
        txt(d,(70,211),'The data lives on a website.',58,INK,True)
        txt(d,(70,280),'Your automation still needs an answer.',30,MUTED)
        x=int(675+220*(1-alpha(local,.5,1.8)))
        rr(d,(x,373,x+535,615),14,WHITE,LINE,2)
        rr(d,(x+18,392,x+517,430),8,'#edf2ec')
        txt(d,(x+35,400),'notion.com/pricing',19,INK)
        for i,name in enumerate(['Free','Plus','Business']):
            yy=456+i*44;d.line((x+30,yy+34,x+505,yy+34),fill=LINE,width=1)
            txt(d,(x+35,yy),name,19,INK,True)
            txt(d,(x+372,yy),['$0','$12','$24'][i],19,ORANGE,True)
        txt(d,(70,414),'A page changes.',34,INK,True)
        txt(d,(70,462),'A static scrape breaks.',34,INK,True)
        txt(d,(70,530),'A live web agent can check it.',27,ORANGE,True)
    elif sid==2:
        tag(d,'02 / THE INTEGRATION',70,140,GREEN)
        txt(d,(70,195),'Four nodes. One live answer.',58,WHITE,True)
        names=['Trigger','Define task','TinyFish','Validate']
        subs=['n8n','n8n','live web','n8n']
        progress=alpha(local,1,9)
        d.line((158,420,1118,420),fill='#456256',width=5)
        d.line((158,420,158+int(960*progress),420),fill=ORANGE,width=6)
        for i,(name,sub) in enumerate(zip(names,subs)):
            x=158+i*320;active=progress>=i/3-.06
            rr(d,(x-47,373,x+47,467),19,ORANGE if i==2 and active else '#2a4a3e',WHITE if active else '#5a7768',2)
            txt(d,(x-18,389),f'0{i+1}',29,WHITE,True)
            txt(d,(x-55,500),name,25,WHITE,True);txt(d,(x-50,537),sub,19,'#a8c2ae')
        txt(d,(70,608),'The browser step slots into a workflow n8n users already know.',22,'#c5dbcb')
    elif sid==3:
        tag(d,'03 / TINYFISH DOES THE WEB WORK',70,145,GREEN)
        txt(d,(70,207),'One precise instruction.',60,WHITE,True)
        rr(d,(70,315,1210,564),15,'#244137','#4e7560',2)
        txt(d,(105,345),'GOAL',17,GREEN,True)
        lines=['Visit the live Notion pricing page.',
               'Return every plan, both billing options,',
               'and a source URL. Do not invent a price.']
        for i,line in enumerate(lines):
            if local>1.5+i*.7:txt(d,(105,392+i*44),line,30,WHITE)
        txt(d,(70,594),'TinyFish browser run  →  structured response  →  n8n validation',21,'#bdd4c3')
    elif sid==4:
        tag(d,'04 / ACTUAL OUTPUT',70,143)
        txt(d,(70,199),'The web run, as data.',61,INK,True)
        txt(d,(70,278),'Checked 11 Dec 2026, 06:57 UTC  ·  Source: notion.com/pricing',21,MUTED)
        rr(d,(70,335,1210,607),13,WHITE,LINE,2)
        txt(d,(100,352),'PLAN',16,MUTED,True);txt(d,(510,352),'MONTHLY',16,MUTED,True);txt(d,(795,352),'ANNUAL',16,MUTED,True)
        d.line((100,386,1180,386),fill=LINE,width=2)
        for i,p in enumerate(RUN['plans']):
            if local<1+i*.8:continue
            y=400+i*49
            txt(d,(100,y),p['name'],25,INK,True)
            txt(d,(510,y),p['monthly'],25,INK)
            txt(d,(795,y),p['annual'],25,INK)
            txt(d,(1040,y),'source >',18,ORANGE,True)
            if i<3:d.line((100,y+42,1180,y+42),fill=LINE,width=1)
        txt(d,(70,624),'Four plans. Two billing views. Every row source linked.',21,ORANGE,True)
    elif sid==5:
        tag(d,'05 / READY FOR THE NEXT NODE',70,150)
        txt(d,(70,210),'From live page to useful input.',54,INK,True)
        for i,(a,b) in enumerate([('01','Browse'),('02','Validate'),('03','Route')]):
            x=70+i*380;rr(d,(x,348,x+345,542),12,WHITE,LINE,2)
            txt(d,(x+26,374),a,20,ORANGE,True)
            txt(d,(x+26,430),b,37,INK,True)
        txt(d,(70,581),'Send the result to a sheet, alert, database, or review queue.',24,MUTED)
    else:
        tag(d,'A PARTNER WORKFLOW THAT WORKS',70,175,GREEN)
        txt(d,(70,250),'Give your workflow',75,WHITE,True)
        txt(d,(70,346),'a browser.',103,ORANGE,True)
        txt(d,(70,522),'tinyfish-demo-gilt.vercel.app',29,'#d2e4d5',True)
        txt(d,(70,571),'Workflow and verified output on GitHub / Kabith-Kuber',20,'#9db9a6')
    footer(d,t,dark)
    return im

def main():
    OUT.parent.mkdir(exist_ok=True)
    cmd=['ffmpeg','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','22','-pix_fmt','yuv420p','-movflags','+faststart',str(OUT)]
    proc=subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    try:
        boundaries=[0,9,20,33,47,62,70]
        for frame in range(FPS*DURATION):
            t=frame/FPS
            sid,local=scene(t)
            current=draw_frame(t)
            if sid>0 and local<.65:
                previous=draw_frame(boundaries[sid]-.05)
                offset=int(W*ease(local/.65))
                pushed=Image.new('RGB',(W,H))
                pushed.paste(previous,(-offset,0))
                pushed.paste(current,(W-offset,0))
                current=pushed
            proc.stdin.write(current.tobytes())
    finally:
        proc.stdin.close()
    if proc.wait()!=0:raise RuntimeError('ffmpeg failed')
    print(OUT)
if __name__=='__main__':main()
