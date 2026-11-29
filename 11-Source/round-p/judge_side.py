# round K: per section, round J | round K | the judge's top-scored reference (desktop row, phone row)
from PIL import Image, ImageDraw
J='/home/claude/north-star/judge-j/capture/'; K='/home/claude/north-star/work-full-l/judge/'; O='/home/claude/north-star/work-full-l/side/'
L='/home/claude/vault-new/05-References/landing/'; X='/home/claude/vault-new/05-References/external/'
# top-scored reference per section and device in judge-j/scores.tsv
REF={'hero':(L+'ref-hero-airtasker-1440.webp',L+'ref-hero-airtasker-500.webp'),
 'services':(X+'flowform-studio-bento.png',L+'ref-services-uber-500.webp'),
 'howitworks':(L+'ref-howitworks-stripe-1440-3.webp',L+'ref-howitworks-linear-500.webp'),
 'media':(L+'ref-media-apple-1440.webp',L+'ref-media-square-500.webp'),
 'trust':(L+'ref-trust-mercury-1440.webp',L+'ref-trust-wise-500.webp'),
 'reviews':(L+'ref-truststrip-opendoor-1440.webp',L+'ref-truststrip-wise-500.webp'),
 'business':(X+'airtasker-become-tasker.png',L+'ref-business-square-500.webp'),
 'faq':(L+'ref-faq-wise-1440-2.webp',L+'ref-faq-stripe-500.webp'),
 'footer':(L+'ref-footer-linear-1440.webp',L+'ref-footer-linear-500.webp')}
def fit(im,w): return im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
for s,(rd,rp) in REF.items():
    rows=[]
    for dev,ref,w in [('1440',rd,640),('390',rp,300)]:
        ims=[fit(Image.open(J+f'hx-{s}-{dev}.png').convert('RGB'),w),fit(Image.open(K+f'hx-{s}-{dev}.png').convert('RGB'),w),fit(Image.open(ref).convert('RGB'),w)]
        H=max(i.height for i in ims); row=Image.new('RGB',(3*w+40,H+24),(48,48,52)); d=ImageDraw.Draw(row)
        for k,(im,t) in enumerate(zip(ims,['round J','round K','ref: '+ref.split('/')[-1]])): row.paste(im,(k*(w+20),24)); d.text((k*(w+20)+4,6),t,fill=(230,230,230))
        rows.append(row)
    W=max(r.width for r in rows); out=Image.new('RGB',(W,sum(r.height for r in rows)+10),(30,30,30)); y=0
    for r in rows: out.paste(r,(0,y)); y+=r.height+10
    out.save(O+f'side-{s}.webp',quality=82)
print('ok')
