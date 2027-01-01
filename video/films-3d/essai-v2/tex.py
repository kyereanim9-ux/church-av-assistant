import numpy as np
from PIL import Image,ImageFilter
D='/root/.config/blender/5.1/extensions/.user/user_default/mpfb/data/'
N=1024; im=np.asarray(Image.open(D+'eyes/materials/brown_eye.png').convert('RGBA').resize((N,N))).astype(float)/255; out=im.copy(); yy,xx=np.mgrid[0:N,0:N]/N; rng=np.random.default_rng(1)
for cx,cy in((.705,1-.703),(.291,1-.290)):
    r=np.hypot(xx-cx,yy-cy); a=np.arctan2(yy-cy,xx-cx); m=r<.292; w=np.stack([np.full_like(r,.74),np.full_like(r,.70),np.full_like(r,.68)],-1)*(1-.25*np.clip((r-.17)/.12,0,1)**2)[...,None]
    ri=.158; rp=.066; k=np.clip((r-rp)/(ri-rp),0,1); st=np.interp(a,np.linspace(-np.pi,np.pi,400),np.convolve(rng.random(420),np.ones(3)/3,'same')[:400]); lum=.55+.55*np.clip((yy-cy)/ri,-1,1)*.8+.35*(st-.5); iris=np.stack([.30+.16*k,.135+.085*k,.045+.03*k],-1)*np.clip(lum,.25,1.6)[...,None]; iris*=(1-.85*np.clip((r-ri*.84)/(ri*.16),0,1))[...,None]
    sm=lambda e,w_:np.clip((e-r)/w_+.5,0,1)[...,None]; c=w*(1-sm(ri,.006))+iris*sm(ri,.006); c=c*(1-sm(rp,.008))+.004*sm(rp,.008); out[m,:3]=c[m]
Image.fromarray((np.clip(out,0,1)*255).astype('uint8')).save('oeil_film.png')
for n in('eyebrow001','eyebrow010'):
    e=Image.open(D+f'eyebrows/{n}/{n}.png').convert('RGBA').resize((1024,1024)); a=e.split()[3]; b=a.filter(ImageFilter.GaussianBlur(9)); q=np.asarray(b).astype(float)/255; q=np.clip((q-.06)/.16,0,1); s=np.asarray(a.filter(ImageFilter.MaxFilter(5))).astype(float)/255; al=np.clip(q*.72+s*.45,0,1); o=np.zeros((1024,1024,4)); o[...,0]=.075; o[...,1]=.045; o[...,2]=.035; o[...,3]=al; Image.fromarray((o*255).astype('uint8')).save(f'{n}_film.png')
# sourcils doux (femmes et enfant) : coin intérieur relevé, trait plus fin et plus clair
a=np.asarray(Image.open(D+'eyebrows/eyebrow010/eyebrow010.png').convert('RGBA').resize((1024,1024)).split()[3]).astype(float)/255
o=np.zeros_like(a)
for x in range(1024):
    u=x/1023
    for lo,hi,inn in((1-.518,1-.26,1-u),(1-.26,1.0,u)):   # lignes image ; inn=1 côté nez
        y0,y1=int(lo*1024),int(hi*1024); d=int(round(1024*.095*(inn-.45))); col=a[y0:y1,x]; c=np.zeros_like(col)
        if d>0: c[:len(col)-d]=col[d:]
        elif d<0: c[-d:]=col[:d]
        else: c=col
        o[y0:y1,x]=c
im=Image.fromarray((o*255).astype('uint8')); b=np.asarray(im.filter(ImageFilter.GaussianBlur(7))).astype(float)/255; q=np.clip((b-.10)/.22,0,1); s=np.asarray(im.filter(ImageFilter.MaxFilter(3))).astype(float)/255
al=np.clip(q*.55+s*.4,0,.92); r=np.zeros((1024,1024,4)); r[...,0]=.11; r[...,1]=.065; r[...,2]=.045; r[...,3]=al; Image.fromarray((r*255).astype('uint8')).save('eyebrow010_film.png')
