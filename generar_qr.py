import qrcode
from PIL import Image, ImageDraw, ImageFont
G=(1,139,116); W=(255,255,255); K=(26,26,26)
F="C:/Windows/Fonts/ARLRDBD.TTF"
URL="https://evillarrumaos.github.io/redmas-app/"

def logo_h(h):  # horizontal: "Red" + [MAS]
    f=ImageFont.truetype(F,int(h*0.78))
    d=ImageDraw.Draw(Image.new("RGBA",(1,1)))
    wr=d.textbbox((0,0),"Red",font=f); wm=d.textbbox((0,0),"MAS",font=f)
    pad=int(h*0.16); bw=wm[2]-wm[0]+2*pad; gap=int(h*0.08)
    W_=wr[2]-wr[0]+gap+bw; im=Image.new("RGBA",(W_,h),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((-wr[0],(h-(wr[3]-wr[1]))//2-wr[1]),"Red",font=f,fill=G)
    x=wr[2]-wr[0]+gap
    d.rounded_rectangle((x,0,x+bw,h-1),radius=int(h*0.2),fill=G)
    d.text((x+pad-wm[0],(h-(wm[3]-wm[1]))//2-wm[1]),"MAS",font=f,fill=W)
    return im

def logo_v(s):  # cuadro verde, letras blancas
    im=Image.new("RGBA",(s,s),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,s-1,s-1),radius=int(s*0.16),fill=G)
    f=ImageFont.truetype(F,int(s*0.36))
    r=d.textbbox((0,0),"Red",font=f); m=d.textbbox((0,0),"MAS",font=f)
    hr=r[3]-r[1]; hm=m[3]-m[1]; gap=int(s*0.10); y0=(s-(hr+gap+hm))//2
    d.text(((s-(r[2]-r[0]))//2-r[0],y0-r[1]),"Red",font=f,fill=W)
    d.text(((s-(m[2]-m[0]))//2-m[0],y0+hr+gap-m[1]),"MAS",font=f,fill=W)
    return im

logo_h(240).save("logo.png")
im=logo_h(240); bg=Image.new("RGBA",im.size,(255,255,255,255)); bg.alpha_composite(im)

q=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H,box_size=30,border=4)
q.add_data(URL); q.make(fit=True)
qr=q.make_image(fill_color=K,back_color=W).convert("RGBA")
n=qr.size[0]; mods=n//30; k=round(mods*0.26); k+= (mods-k)%2; s=k*30
box=Image.new("RGBA",(s,s),(0,0,0,0)); ImageDraw.Draw(box).rectangle((0,0,s-1,s-1),fill=W)
box.alpha_composite(logo_v(int(s*0.90)),(int(s*0.05),int(s*0.05)))
qr.alpha_composite(box,((n-s)//2,(n-s)//2))
# tarjeta blanca con bordes redondeados, como la foto
m=60; card=Image.new("RGBA",(n+2*m,n+2*m),(0,0,0,0))
ImageDraw.Draw(card).rounded_rectangle((0,0,n+2*m-1,n+2*m-1),radius=90,fill=W)
card.alpha_composite(qr,(m,m)); card.save("QR descarga app.png")
print(card.size)
