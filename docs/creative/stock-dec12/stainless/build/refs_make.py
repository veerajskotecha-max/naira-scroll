# Reference crops for the 12 Dec stainless pieces (supplier catalogue cards and photos, owner photos, order-chat photos, video 2 frames).
# Labels, badges and printed marks are painted out so no lettering reaches a generation. Usage: python3 -I refs_make.py UPLOADS FRAMES
import sys, os
from PIL import Image, ImageDraw
U, V = sys.argv[1], sys.argv[2]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'refs')
def up(f): return Image.open(os.path.join(U, f)).convert('RGB')
def fr(n): return Image.open(os.path.join(V, f'f_{n:04d}.jpg')).convert('RGB')
SPEC = {  # key: (loader, crop box, [white-out boxes in source coordinates])
 'MHS_phone': (lambda: up('32251098-image.jpg'), (150, 100, 520, 520), []),
 'MHS_cat':   (lambda: up('70e02338-image.jpg'), (60, 95, 480, 430), [(78, 98, 152, 160)]),   # the front view only: the rating badge sat over the side view's stone
 'FMS_cat':   (lambda: up('b3221a8e-image.jpg'), (120, 100, 600, 580), [(190, 115, 268, 180)]),   # the front view only, as MHS_cat; FMS_vid shows the open side
 'FMS_vid':   (lambda: fr(611), (700, 520, 1260, 1000), []),
 'ECS_cat':   (lambda: up('0f6d5cd2-image.jpg'), (120, 50, 1060, 470), [(170, 60, 236, 114), (795, 40, 995, 132)]),
 'ECS_vid':   (lambda: fr(104), (450, 200, 1350, 1100), []),
 'FLD_cat':   (lambda: up('bbf81d0f-image.jpg'), (300, 90, 775, 580), []),
 'FLD_phone': (lambda: up('212aa19e-image.jpg'), (1095, 1060, 1420, 1215), []),   # the lower earring only: the upper one sits on the card's printed flower
 'WPN_phone': (lambda: up('2fc30a6a-image.jpg'), (640, 700, 2100, 1500), []),
 'WPN_det':   (lambda: up('2fc30a6a-image.jpg'), (1500, 780, 1900, 1180), []),
 'FDB_phone': (lambda: up('960596fe-image.jpg'), (105, 0, 558, 760), []),
 'FDW_phone': (lambda: up('960596fe-image.jpg'), (787, 0, 1179, 760), []),
 'MCP_cat':   (lambda: up('c9d5215f-image.jpg'), (150, 60, 900, 600), [(704, 66, 902, 164)]),
 'MCP_vid':   (lambda: fr(260), (700, 200, 1400, 800), []),
 'CBS_order': (lambda: up('92e27524-image.png'), (230, 900, 700, 1420), []),
 'CBS_vid':   (lambda: fr(320), (350, 0, 1040, 1100), []),
 'RBS_order': (lambda: up('ab63ee8c-image.png'), (200, 1060, 700, 1640), []),
 'RBS_vid':   (lambda: fr(189), (600, 150, 1300, 1200), []),
 'TBS_order': (lambda: up('23ad59bf-image.png'), (150, 980, 700, 1360), []),   # the supplier's own photo of the set, from the order chat
 'TBS_vid':   (lambda: fr(447), (650, 150, 1250, 900), []),
 'TBS_det':   (lambda: fr(447), (780, 380, 1180, 820), []),
}
WHITE = {}
for k, (load, box, wo) in SPEC.items():
    im = load(); d = ImageDraw.Draw(im)
    for b in wo: d.rectangle(b, fill=(255, 255, 255) if k.endswith('_cat') else WHITE.get(k, (238, 238, 238)))
    im.crop(box).save(os.path.join(OUT, k + '.jpg'), quality=95, subsampling=0)
    print(k, im.crop(box).size)
