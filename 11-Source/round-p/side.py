from PIL import Image, ImageDraw, ImageFont
import os
S='/home/claude/north-star/work-full-l/shots/'; C='/home/claude/north-star/critique-i/shots/'; N='/home/claude/north-star/work-full-l/nextdoor/'; L='/home/claude/vault-new/05-References/landing/'; X='/home/claude/vault-new/05-References/external/'
OUT='/home/claude/north-star/work-full-l/side/'
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',28)
def load(p, w, maxh=None):
    im=Image.open(p).convert('RGB'); r=w/im.width; im=im.resize((w,round(im.height*r)),Image.LANCZOS)
    if maxh and im.height>maxh: im=im.crop((0,0,w,maxh))
    return im
def lab(im,t):
    c=Image.new('RGB',(im.width,im.height+44),(235,235,235)); d=ImageDraw.Draw(c); d.text((10,8),t,fill=(20,20,20),font=F); c.paste(im,(0,44)); return c
def stack(ims,gap=24):
    W=max(i.width for i in ims); H=sum(i.height for i in ims)+gap*(len(ims)-1)
    c=Image.new('RGB',(W,H),(120,120,120)); y=0
    for i in ims: c.paste(i,(0,y)); y+=i.height+gap
    return c
def build(name, wide, narrow, maxh=1400, nmaxh=1700):
    left=stack([lab(load(p,1440,maxh),t) for p,t in wide])
    right=stack([lab(load(p,420,nmaxh),t) for p,t in narrow]) if narrow else None
    W=left.width+(right.width+24 if right else 0); H=max(left.height, right.height if right else 0)
    c=Image.new('RGB',(W,H),(120,120,120)); c.paste(left,(0,0))
    if right: c.paste(right,(left.width+24,0))
    if c.width>2400: c=c.resize((2400,round(c.height*2400/c.width)),Image.LANCZOS)
    c.save(OUT+f'side-{name}.webp',quality=80); print(name,c.size)
build('nav',[(S+'first-1440.png','OURS 1440: nav'),(S+'menu-1440.png','OURS 1440: Services menu open'),(X+'moov-mega-menu.png','REF moov-mega-menu'),(C+'linear-nav-frame.png','REF motion-linear-nav-menu @4s')],
      [(S+'menu-390.png','OURS 390: menu open'),(L+'ref-hero-uber-500.webp','REF uber 500')],maxh=900)
build('hero',[(S+'first-1440.png','OURS 1440 hero'),(S+'focuslist-1440.png','OURS 1440 hero: input focused'),(L+'ref-hero-uber-1440.webp','REF ref-hero-uber-1440'),(L+'ref-hero-thumbtack-1440.webp','REF ref-hero-thumbtack-1440')],
      [(S+'hero-390.png','OURS 390 hero'),(L+'ref-hero-uber-500.webp','REF uber 500'),(L+'ref-hero-thumbtack-500.webp','REF thumbtack 500')],maxh=900)
build('trust',[(S+'trust-1440.png','OURS 1440 trust'),(X+'airtasker-trust-safety.png','REF airtasker-trust-safety'),(L+'ref-trust-thumbtack-1440.webp','REF ref-trust-thumbtack-1440')],
      [(S+'trust-390.png','OURS 390'),(L+'ref-trust-thumbtack-500.webp','REF thumbtack 500')])
build('nextdoor',[(S+'nd-1440.png','OURS 1440 Nextdoor section')],
      [(S+'nd-390.png','OURS 390'),(N+'julie-yard.png','SOURCE julie'),(N+'dennis-gutters.png','SOURCE dennis 19 Jun'),(N+'dennis-monthly.png','SOURCE dennis 2 Jul')],nmaxh=2200)
build('services',[(S+'svc-1440.png','OURS 1440 services'),(X+'uber-explore-service-cards.png','REF uber-explore-service-cards'),(L+'ref-services-thumbtack-1440.webp','REF ref-services-thumbtack-1440')],
      [(S+'svc-390.png','OURS 390'),(L+'ref-services-uber-500.webp','REF uber 500'),(L+'ref-services-thumbtack-500.webp','REF thumbtack 500')])
build('howitworks',[(S+'how-1440.png','OURS 1440 how it works'),(L+'ref-howitworks-mercury-1440-1.webp','REF ref-howitworks-mercury-1440-1'),(L+'ref-howitworks-airtasker-1440-1.webp','REF ref-howitworks-airtasker-1440-1')],
      [(S+'how-390.png','OURS 390'),(L+'ref-howitworks-airtasker-500-1.webp','REF airtasker 500-1')])
build('people',[(S+'ppl-1440.png','OURS 1440 people band'),(L+'ref-media-square-1440.webp','REF ref-media-square-1440'),(X+'pin7-webflow-agency-dark-bento.jpg','REF pin7 dark bento')],
      [(S+'ppl-390.png','OURS 390'),(L+'ref-media-square-500.webp','REF square 500')],maxh=1200)
build('business',[(S+'biz-1440.png','OURS 1440 for businesses'),(L+'ref-business-uber-1440.webp','REF ref-business-uber-1440'),(L+'ref-business-thumbtack-1440.webp','REF ref-business-thumbtack-1440')],
      [(S+'biz-390.png','OURS 390'),(L+'ref-business-uber-500.webp','REF uber 500')])
build('faq',[(S+'faq-1440.png','OURS 1440 FAQ'),(L+'ref-faq-ramp-1440.webp','REF ref-faq-ramp-1440'),(L+'ref-faq-stripe-1440.webp','REF ref-faq-stripe-1440')],
      [(S+'faq-390.png','OURS 390'),(L+'ref-faq-ramp-500.webp','REF ramp 500')])
build('footer',[(S+'foot-1440.png','OURS 1440 footer'),(X+'pinverst-illustrated-footer-frame.jpg','REF pinverst framed footer'),(L+'ref-footer-linear-1440.webp','REF ref-footer-linear-1440')],
      [(S+'foot-390.png','OURS 390'),(L+'ref-footer-linear-500.webp','REF linear 500')])
