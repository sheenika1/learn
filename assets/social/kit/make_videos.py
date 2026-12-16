import sys,json,cv2,numpy as np,subprocess,base64,os
K=os.path.dirname(os.path.abspath(__file__))
def ff(n,f,w,s):return "@font-face{font-family:'%s';font-weight:%s;font-style:%s;src:url(data:font/woff2;base64,%s)}"%(n,w,s,base64.b64encode(open(K+'/node_modules/@fontsource/'+f,'rb').read()).decode())
from playwright.sync_api import sync_playwright as P
G=os.environ.get('GAW','./godsaccess-world').rstrip('/')+'/';W,H=1080,1920;FPS=30
FONT=ff('PD','playfair-display/files/playfair-display-latin-600-normal.woff2',600,'normal')+ff('PD','playfair-display/files/playfair-display-latin-600-italic.woff2',600,'italic')+ff('GV','great-vibes/files/great-vibes-latin-400-normal.woff2',400,'normal')+ff('PP','poppins/files/poppins-latin-400-normal.woff2',400,'normal')
logo='data:image/png;base64,'+base64.b64encode(open(G+'assets/logo.png','rb').read()).decode()
CSS=FONT+'''*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;background:transparent;color:#fff;text-align:center;font:400 44px/1.35 PP}
.b{position:absolute;left:90px;right:150px;bottom:480px;display:grid;gap:26px;justify-items:center}.h{font:600 106px/1.06 PD;text-wrap:balance;text-shadow:0 4px 26px #1a0713}.m{font:600 78px/1.14 PD;text-wrap:balance;text-shadow:0 4px 22px #1a0713}.s{font:400 112px/1.05 GV;white-space:nowrap;color:#FF7ABB;text-shadow:0 4px 20px #1a0713}.k{color:#F0D48B;font-size:38px}.p{padding:20px 48px;border-radius:99px;font:600 62px/1.2 PD}.r{background:#C4163E}.g{background:#157A4B}.y{background:#F0D48B;color:#321827;font:400 44px/1.2 PP;padding:22px 46px;border-radius:99px}.n{display:flex;gap:26px;align-items:center;font:600 68px/1.12 PD;text-align:left}.n i{font-style:normal;color:#FF7ABB;font-size:76px}.x{font:600 84px/1.1 PD;text-wrap:balance;text-shadow:0 4px 22px #1a0713}.x:before{content:"✕";display:block;color:#FF4F9F;font-size:84px;line-height:1.1}img{width:330px;filter:drop-shadow(0 12px 30px #0009)}.top{position:absolute;bottom:375px;padding-right:60px;left:0;right:0;color:#F0D48B;font:400 58px/1 GV;text-shadow:0 2px 14px #1a0713}'''
END=lambda a,b:f'<div class="b"><img src="{logo}"><div class="m">{a}</div><div class="y">{b}</div></div>'
b=lambda x:f'<div class="b">{x}</div>'
V=json.load(open(sys.argv[1]))  # [[name, photo, crop 0-1, song, [[html, seconds],...]],...]
V=[(a,b_,c,d,[(x if x.startswith('<div class="b">') else (END(*x[4:].split('|')) if x.startswith('END:') else b(x)),t) for x,t in e]) for a,b_,c,d,e in V]
OUT=sys.argv[2] if len(sys.argv)>2 else 'out'
os.makedirs(OUT,exist_ok=True)
def bg(f,cx):
    im=cv2.imread(G+('assets/'+f if os.path.exists(G+'assets/'+f) else f));h,w=im.shape[:2]
    ph=1920 if h/w>1.4 else 1330
    if f=='cover.jpg': im=im[:860];h=860;ph=1250
    s=max(W*1.1/w,ph*1.1/h);im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_LANCZOS4);im=cv2.addWeighted(im,1.25,cv2.GaussianBlur(im,(0,0),2.2),-.25,0)
    return im,ph,cx
yy=np.arange(H,dtype=np.float32)[:,None]
def grad(ph):
    a=np.clip((yy-(ph*.36 if ph<1900 else 620))/((ph*.62) if ph<1900 else 720),0,1);a=a*a*(3-2*a)
    if ph>=1900:a=a*.95
    t=np.clip(1-yy/330,0,1)*.45
    return np.repeat(np.maximum(a,t),W,1)
def run(v,g):
    n,f,cx,song,sc=v;im,ph,cx=bg(f,cx);A=(grad(ph)*255).astype(np.uint8);A3=cv2.merge([A]*3);INV=255-A3;PL=np.full((H,W,3),(27,16,38),np.uint8)
    PLA=cv2.multiply(PL,A3,scale=1/255)
    L=[]
    for h,d in sc:
        g.set_content(f'<style>{CSS}</style><div class="top">God’s Access</div>{h}');g.wait_for_timeout(120)
        p=cv2.imdecode(np.frombuffer(g.screenshot(omit_background=True),np.uint8),-1);al=cv2.merge([p[:,:,3]]*3);L.append((cv2.multiply(p[:,:,:3],al,scale=1/255),255-al,d))
    T=sum(x[2] for x in L);N=int(T*FPS)
    y,_=None,None
    pcm=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',G+song+'.mp3','-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)
    sec=np.array([np.sqrt((pcm[i*8000:(i+1)*8000]**2).mean()) for i in range(len(pcm)//8000)]);k=int(T)+1;off=max(range(0,len(sec)-k),key=lambda i:sec[i:i+k].mean())
    out=f'{OUT}/{n}.mp4'
    ff_=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-ss',str(off),'-t',str(T),'-i',G+song+'.mp3','-af',f'loudnorm=I=-15:TP=-1.5,afade=t=in:d=0.3,afade=t=out:st={T-1.2}:d=1.2','-ar','48000','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',out],stdin=subprocess.PIPE)
    ends=np.cumsum([x[2] for x in L]);ih,iw=im.shape[:2];mid=None
    for i in range(N):
        t=i/FPS;z=1.0+.06*(t/T);vw,vh=W/z*1.04,ph/z*1.04;x0=(iw-vw)*cx;y0=(ih-vh)*(.12 if ph>1900 else .2)
        M=np.float32([[vw/W,0,x0],[0,vh/ph,y0]]);fr=np.zeros((H,W,3),np.uint8);fr[:ph]=cv2.warpAffine(im,M,(W,ph),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
        fr=cv2.add(cv2.multiply(fr,INV,scale=1/255),PLA)
        j=min(int(np.searchsorted(ends,t,side='right')),len(L)-1);c,iv,d=L[j];st=ends[j]-d;a=min(1,(t-st)/.4) if j else min(1,t/.12+.5)
        if a<1 and j:
            q=L[j-1] if a<.5 else L[j];o=1-2*a if a<.5 else 2*a-1;fr=cv2.addWeighted(cv2.add(cv2.multiply(fr,q[1],scale=1/255),q[0]),o,fr,1-o,0)
        elif a<1:fr=cv2.addWeighted(cv2.add(cv2.multiply(fr,iv,scale=1/255),c),a,cv2.add(cv2.multiply(fr,L[j-1][1],scale=1/255),L[j-1][0]) if j else fr,1-a,0)
        else:fr=cv2.add(cv2.multiply(fr,iv,scale=1/255),c)
        ff_.stdin.write(fr.tobytes())
    ff_.stdin.close();ff_.wait();print(n,round(T,1),'s off',off,os.path.getsize(out)//1024,'KB')
with P() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=br.new_page(viewport={'width':W,'height':H})
    for v in V: run(v,g)
