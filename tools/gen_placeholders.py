# 生成占位图（JPG + SVG）。替换真实图片时直接覆盖同名 .jpg 即可，此脚本可删除。
from PIL import Image, ImageDraw, ImageFont
import os
W,H=1600,1000
items=[("01-prop-1","院线长片与商业广告微缩模型及实拍置景"),
("01-prop-2","舞台大型装置与非标定制道具全流程研发"),
("02-space-1","昆山市周庄文化艺术影城前厅空间提升项目"),
("02-space-2","商业品牌快闪与主题展陈空间全案执行"),
("03-film-1","院线电影《春江水暖》（冬季部分）与《何处生长》美术指导"),
("03-film-2","商业 TVC、音乐 MV 及编导一体短片场景美术")]
F="/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
FB="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","assets","images")
for name,title in items:
    im=Image.new("RGB",(W,H),(222,218,210)); d=ImageDraw.Draw(im)
    d.rectangle([40,40,W-40,H-40],outline=(176,170,160),width=3)
    d.line([40,40,W-40,H-40],fill=(206,201,192),width=2); d.line([W-40,40,40,H-40],fill=(206,201,192),width=2)
    size=58
    while True:
        ft=ImageFont.truetype(FB,size,index=2)
        if d.textlength(title,font=ft)<W-240 or size<30: break
        size-=2
    f2=ImageFont.truetype(F,40,index=2); f3=ImageFont.truetype(F,30,index=2)
    box_h=320; d.rectangle([100,(H-box_h)//2,W-100,(H+box_h)//2],fill=(222,218,210))
    for txt,ft,y,c in [(title,ft,H//2-90,(60,58,54)),("图片占位 · 替换此文件",f2,H//2+10,(110,106,100)),(f"assets/images/{name}.jpg",f3,H//2+80,(140,135,128))]:
        w=d.textlength(txt,font=ft); d.text(((W-w)/2,y),txt,font=ft,fill=c)
    im.save(f"{out}/{name}.jpg",quality=85)
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="100%" height="100%" fill="#dedad2"/><rect x="40" y="40" width="{W-80}" height="{H-80}" fill="none" stroke="#b0aaa0" stroke-width="3"/><g font-family="PingFang SC, Microsoft YaHei, Noto Sans CJK SC, sans-serif" text-anchor="middle"><text x="{W//2}" y="{H//2-40}" font-size="54" font-weight="700" fill="#3c3a36">{title}</text><text x="{W//2}" y="{H//2+40}" font-size="40" fill="#6e6a64">图片占位 · 替换此文件</text><text x="{W//2}" y="{H//2+100}" font-size="30" fill="#8c8780">assets/images/{name}.jpg</text></g></svg>'''
    open(f"{out}/{name}.svg","w").write(svg)
print("ok")
