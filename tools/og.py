from PIL import Image, ImageDraw, ImageFont, ImageFilter
import pathlib; R=pathlib.Path(__file__).resolve().parent.parent; SRC=str(R/'images/cinema')+'/'; OUT=str(R/'images/og')+'/'
FONT=__import__('os').environ.get('CAIRO_TTF','Cairo.ttf')  # Cairo variable font from Google Fonts (OFL)
import os; os.makedirs(OUT, exist_ok=True)
def f(size, w='Bold'):
    ft=ImageFont.truetype(FONT,size); ft.set_variation_by_name(w); return ft
CARDS={
 'index':('m-pyramids', ('أطلس كوش','حضارات السودان القديم على النيل','كرمة · نبتة · مروي'), ('Kush Atlas','The ancient civilizations of Sudan on the Nile','Kerma · Napata · Meroe')),
 'kerma':('k-deffufa', ('كرمة','أول مملكة على النيل في السودان','نحو 2500 – 1500 ق.م'), ('Kerma','The first kingdom on the Nile in Sudan','c. 2500 – 1500 BCE')),
 'napata':('n-barkal', ('نبتة','ملوك كوش الذين حكموا مصر','نحو 900 – 270 ق.م'), ('Napata','The kings of Kush who ruled Egypt','c. 900 – 270 BCE')),
 'meroe':('m-iron', ('مروي','مملكة الكنداكات والحديد والأهرامات','نحو 270 ق.م – 350 م'), ('Meroe','Kingdom of kandakes, iron and pyramids','c. 270 BCE – 350 CE')),
}
GOLD=(214,178,94); WHITE=(245,238,226); MUTED=(200,190,175)
for page,(img,ar,en) in CARDS.items():
    base=Image.open(SRC+img+'.jpg').convert('RGB')
    w,h=base.size; th=int(w*630/1200); top=(h-th)//2
    base=base.crop((0,top,w,top+th)).resize((1200,630),Image.LANCZOS)
    for lang,(t1,t2,t3) in (('ar',ar),('en',en)):
        im=base.copy()
        # side gradient for text legibility
        g=Image.new('L',(1200,630))
        gd=ImageDraw.Draw(g)
        for x in range(1200):
            d = (1200-x) if lang=='en' else x
            a = max(0, min(255, int(240*(d-330)/700))) if True else 0
            gd.line([(x,0),(x,630)], fill=a)
        dark=Image.new('RGB',(1200,630),(10,8,6))
        im=Image.composite(dark, im, g)
        # bottom fade
        b=Image.new('L',(1200,630),0); bd=ImageDraw.Draw(b)
        for y in range(430,630): bd.line([(0,y),(1200,y)], fill=int(170*(y-430)/200))
        im=Image.composite(dark, im, b)
        d=ImageDraw.Draw(im)
        kw=dict(direction='rtl',language='ar') if lang=='ar' else {}
        anchor_x = 1130 if lang=='ar' else 70
        anc = 'r' if lang=='ar' else 'l'
        d.text((anchor_x,140), 'أطلس كوش' if lang=='ar' else 'KUSH ATLAS', font=f(30,'SemiBold'), fill=GOLD, anchor=anc+'s', **kw) if page!='index' else None
        d.text((anchor_x,300), t1, font=f(118 if page!='index' else 104,'Black'), fill=GOLD, anchor=anc+'s', **kw)
        d.text((anchor_x,375), t2, font=f(40,'Bold'), fill=WHITE, anchor=anc+'s', **kw)
        d.text((anchor_x,440), t3, font=f(32,'Medium'), fill=MUTED, anchor=anc+'s', **kw)
        d.line([(anchor_x-(140 if lang=='ar' else 0),470),(anchor_x+(0 if lang=='ar' else 140),470)], fill=GOLD, width=3)
        lab='إعادة بناء مولّدة بالذكاء الاصطناعي' if lang=='ar' else 'AI-generated reconstruction'
        lx = 70 if lang=='ar' else 1130
        d.text((lx,590), lab, font=f(22,'Regular'), fill=MUTED, anchor=('l' if lang=='ar' else 'r')+'s', **kw)
        im.save(f'{OUT}{page}-{lang}.jpg', quality=86, optimize=True, progressive=True)
print(sorted(os.listdir(OUT)))
