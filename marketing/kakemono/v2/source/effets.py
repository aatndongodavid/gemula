# Flous gaussien et directionnel, masques de fusion, assemblage des calques et aperçu.
import sys, json, os
from PIL import Image, ImageFilter, ImageDraw, ImageEnhance, ImageChops
import numpy as np
Image.MAX_IMAGE_PIXELS=None
src=os.path.dirname(os.path.abspath(__file__)); img=os.path.join(src,'../../../../public/images')
work, out = sys.argv[1], sys.argv[2]; W,H=3346,7874; MM=W/850
load=lambda n: Image.open(f'{work}/{n}.png').convert('RGBA')
def full(): return Image.new('RGBA',(W,H),(0,0,0,0))
def gauss(im,mm): return im.convert('RGBa').filter(ImageFilter.GaussianBlur(mm*MM)).convert('RGBA')
def motion(im,mm,angle):
    """Flou directionnel : moyenne le long d'un axe incliné (angle en degrés, sens trigonométrique)."""
    box=im.getbbox(); pad=int(mm*MM)+4
    box=(box[0]-pad,box[1]-pad,box[2]+pad,box[3]+pad)
    r=im.crop(box).convert('RGBa'); size=r.size
    rot=r.rotate(-angle,expand=True,resample=Image.BILINEAR)
    a=np.asarray(rot,np.float32); k=int(mm*MM)|1; h=k//2
    c=np.cumsum(np.pad(a,((0,0),(h+1,h),(0,0))),axis=1)
    a=(c[:,k:]-c[:,:-k])/k
    rot=Image.fromarray(np.clip(a+.5,0,255).astype(np.uint8),'RGBa').rotate(angle,expand=True,resample=Image.BILINEAR)
    x=(rot.width-size[0])//2; y=(rot.height-size[1])//2
    res=full(); res.paste(rot.crop((x,y,x+size[0],y+size[1])).convert('RGBA'),box[:2]); return res
def shadow(im,blur,dy,op,color=(10,8,20)):
    a=ImageChops.offset(im.getchannel('A'),0,int(dy*MM)).point(lambda v:int(v*op))
    s=Image.new('RGBA',(W,H),color+(0,)); s.putalpha(a); return gauss(s,blur)
def photo(path,box,gray=False,crop=None,focus=(.5,.5)):
    im=Image.open(f'{img}/{path}').convert('RGB')
    if crop: im=im.crop(crop)
    x0,y0,x1,y1=[int(v*MM) for v in box]; bw,bh=x1-x0,y1-y0
    s=max(bw/im.width,bh/im.height); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    im=im.filter(ImageFilter.UnsharpMask(3,40,3))
    if gray: im=ImageEnhance.Contrast(im.convert('L')).enhance(1.12).convert('RGB')
    
    res=full(); res.paste(im,(x0-int((im.width-bw)*focus[0]),y0-int((im.height-bh)*focus[1]))); return res
def gradient(y0,y1,color,a0,a1):
    t=np.clip((np.arange(H)/MM-y0)/(y1-y0),0,1); al=(a0+(a1-a0)*t)*255
    al[(np.arange(H)/MM<y0)]=0 if a0==0 else a0*255
    g=Image.new('RGBA',(W,H),color+(0,)); g.putalpha(Image.fromarray(al.astype(np.uint8)[:,None]).resize((W,H))); return g
mask=lambda n: load(n).getchannel('A')

layers=[]  # (groupe, nom, image, masque, mode, opacité, visible)
textes=json.load(open(f'{work}/textes.json'))
def add(g,n,im,m=None,mode='normal',op=1.0,vis=True,texte=None): layers.append((g,n,im,m,mode,op,vis,texte))
def calque(g,n,cle):
    if load(cle).getbbox(): add(g,n,load(cle))
    for t in textes.get(cle,[]): add(g,t['texte'],load(t['id']),texte=t)
add('01 Fond','Fond ivoire',load('fond'))
add('01 Fond','Ombre du bandeau (flou gaussien 14 mm)',shadow(load('haut'),14,10,.35))
add('01 Fond','Bandeau nuit',load('haut'))
glow=full(); d=ImageDraw.Draw(glow)
d.ellipse([int(v*MM) for v in (170,120,680,720)],fill=(255,82,0,190))
add('02 Effets','Halo orange (flou gaussien 90 mm)',gauss(glow,90),mask('haut'),'screen',.75)
add('02 Effets','Coins orange',load('coin_gauche'))
im=load('coin_droit'); add('02 Effets','Coin droit orange',im)
tr=load('trainees')
add('02 Effets','Traînées (flou directionnel 90 mm, 28°)',motion(tr,90,28),mask('haut'),'screen',.95)
add('02 Effets','Traînées nettes (flou directionnel 25 mm, 28°)',motion(tr,25,28),mask('haut'),'screen',.55)
dm=load('damiers')
add('02 Effets','Sillage damiers (flou directionnel 60 mm)',motion(dm,60,28),mask('haut'),'screen',.8)
add('02 Effets','Damiers (flou gaussien 1,2 mm)',gauss(dm,1.2))
db=load('damiers_bas')
add('02 Effets','Sillage damiers bas (flou directionnel 55 mm)',motion(db,55,28),None,'normal',.55)
add('02 Effets','Damiers bas (flou gaussien 3 mm)',gauss(db,3),None,'normal',.8)
cc,cs=load('cadre_centre'),load('cadres_cotes')
add('03 Photos','Ombre cadres côtés (flou gaussien 12 mm)',shadow(cs,12,8,.55))
add('03 Photos','Cadres côtés',cs)
add('03 Photos','Atelier (masque de fusion)',photo('journal/atelier-ek-numerik-2.webp',(-20,795,415,935),True,crop=(0,270,1080,608),focus=(.5,.5)),mask('masque_gauche'))
add('03 Photos','Atelier 2 (masque de fusion)',photo('journal/atelier-ek-numerik-1.webp',(435,795,870,935),True,crop=(0,250,1080,600),focus=(.5,.5)),mask('masque_droit'))
add('03 Photos','Ombre cadre central (flou gaussien 18 mm)',shadow(cc,18,16,.6))
add('03 Photos','Cadre central',cc)
add('03 Photos','Équipe (masque de fusion)',photo('equipe/equipe-gemula.webp',(28,250,822,829),crop=(0,25,1280,960),focus=(.5,.3)),mask('masque_centre'))
# dégradé en bas de la photo : le masque limite l'effet à la forme du cadre
add('03 Photos','Fondu bas de photo (masque dégradé)',gradient(730,830,(21,19,28),0,.6),mask('masque_centre'))
add('04 Logo','Lueur du logo (flou gaussien 14 mm)',shadow(load('logo'),14,0,.8,(255,110,20)),None,'screen',.7)
add('04 Logo','Logo Gemula',load('logo'))
for n,l in [('accroche','Accroche'),('titre1','Titre ligne 1'),('titre2','Titre ligne 2'),('sous_titre','Expertises')]:
    calque('05 Titres',l,n)
cf=load('cartes_fonds')
add('06 Cartes','Ombre des cartes (flou gaussien 14 mm)',shadow(cf,14,12,.2))
add('06 Cartes','Fonds des cartes',cf)
for n in ('apprendre','construire','transmettre'): calque('06 Cartes',n.capitalize(),'carte_'+n)
calque('07 Contact','Appel','appel')
add('07 Contact','Ombre QR (flou gaussien 7 mm)',shadow(load('qr'),7,5,.25))
add('07 Contact','QR code gemula.org',load('qr'))
add('07 Contact','Pied de page',load('pied'))
calque('07 Contact','Coordonnées','contacts')

comp=np.zeros((H,W,3),np.float32); manifest=[]
os.makedirs(f'{work}/psd',exist_ok=True)
for i,(g,n,im,m,mode,op,vis,txt) in enumerate(layers):
    a=np.asarray(im.getchannel('A'),np.float32)/255
    if m is not None: a=a*(np.asarray(m,np.float32)/255)
    box=im.getbbox()
    if vis and box:
        x0,y0,x1,y1=box; s=np.asarray(im.crop(box),np.float32)[...,:3]; al=(a[y0:y1,x0:x1]*op)[...,None]
        b=comp[y0:y1,x0:x1]
        if mode=='screen': s=255-(255-b)*(255-s)/255
        comp[y0:y1,x0:x1]=b*(1-al)+s*al
    e=dict(group=g,name=n,left=box[0],top=box[1],w=box[2]-box[0],h=box[3]-box[1],mode=mode,opacity=op,file=f'{i:02d}.rgba')
    open(f'{work}/psd/{e["file"]}','wb').write(im.crop(box).tobytes())
    if txt: e['text']=txt
    if m is not None:
        mb=m.getbbox(); e['mask']=dict(left=mb[0],top=mb[1],w=mb[2]-mb[0],h=mb[3]-mb[1],file=f'{i:02d}.mask')
        open(f'{work}/psd/{i:02d}.mask','wb').write(m.crop(mb).tobytes())
    manifest.append(e)
final=Image.fromarray(np.clip(comp+.5,0,255).astype(np.uint8))
json.dump(dict(width=W,height=H,layers=manifest),open(f'{work}/psd/manifest.json','w'))
open(f'{work}/psd/composite.rgba','wb').write(final.convert('RGBA').tobytes())
os.makedirs(out,exist_ok=True)
final.save(f'{out}/kakemono-gemula-v2-85x200.pdf',resolution=W/(850/25.4),quality=95)
final.resize((1120,round(1120*H/W)),Image.LANCZOS).save(f'{out}/apercu-v2.jpg',quality=90)
