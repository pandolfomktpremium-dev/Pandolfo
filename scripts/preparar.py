import io, os, requests
from PIL import Image
sources={
"38329":"https://pandolfo.com.py/img/x-0/y-0/w-256/h-144/ww-255/wh-144/q-100/f-webp/fitp-centre/u/69802/64422/38329_v1_a516c.png",
"38330":"https://pandolfo.com.py/img/x-0/y-0/w-256/h-144/ww-255/wh-144/q-100/f-webp/fitp-centre/u/69802/64422/38330_v1_e0eab.png",
"38663":"https://uptrend.pl/wp-content/uploads/2022/11/TR414.png",
"38656":"https://uptrend.pl/wp-content/uploads/2022/11/Cleo-1.png",
"38660":"https://uptrend.pl/wp-content/uploads/2022/11/Fiesta-1.png",
"38662":"https://uptrend.pl/wp-content/uploads/2022/11/Umywalki-nablatowe-30.png"
}
os.makedirs("imagenes/tupi",exist_ok=True)
for sku,url in sources.items():
 try:
  r=requests.get(url,headers={"User-Agent":"Mozilla/5.0","Referer":"https://pandolfo.com.py/"},timeout=18)
  r.raise_for_status()
  img=Image.open(io.BytesIO(r.content)).convert("RGB")
  img.thumbnail((940,940),Image.Resampling.LANCZOS)
  bg=Image.new("RGB",(1000,1000),"white")
  bg.paste(img,((1000-img.width)//2,(1000-img.height)//2))
  bg.save(f"imagenes/tupi/{sku}.jpg",format="JPEG",quality=93,dpi=(370,370))
  print(sku,"OK",len(r.content))
 except Exception as e: print(sku,"FAIL",e)
