import requests,re,html,json,urllib.parse
targets=['BIASOLI BACHA INOX 304 GRAZIA 810782GBSA004','H-1420 RADMED mirror','Suerda SD90925 tap','BIASOLI BAÑERA NIRVANA 385 LTS']
out=[]
for q in targets:
 for engine in ['bing','google','duckduckgo']:
  try:
   u={'bing':'https://www.bing.com/images/search?q=','google':'https://www.google.com/search?tbm=isch&q=','duckduckgo':'https://www.google.com/search?tbm=isch&q='}[engine]+urllib.parse.quote_plus(q)
   r=requests.get(u,headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/121 Safari/537.36'},timeout=15)
   s=r.text
   urls=re.findall(r'murl&quot;:&quot;(.*?)&quot;',s) or re.findall(r'"murl":"(.*?)"',s)
   out.append({'query':q,'engine':engine,'status':r.status_code,'size':len(r.content),'urls':urls[:3],'start':s[:90]})
  except Exception as e:out.append({'query':q,'engine':engine,'error':str(e)})
u='https://pandolfo.com.py/img/x-0/y-0/w-256/h-144/ww-255/wh-144/q-100/f-webp/fitp-centre/u/69802/64422/38329_v1_a516c.png'
for q in [u,'https://wsrv.nl/?url='+urllib.parse.quote(u,safe=''),u.replace('f-webp','f-png'),u.replace('w-256/h-144/ww-255/wh-144','w-1000/h-1000/ww-1000/wh-1000'),u.replace('https://pandolfo.com.py','https://www.pandolfo.com.py')]:
 try:
  r=requests.get(q,headers={'User-Agent':'Mozilla/5.0','Accept':'*/*'},timeout=15)
  out.append({'url':q,'status':r.status_code,'len':len(r.content),'mime':r.headers.get('Content-Type'),'start':r.content[:40].decode('utf-8','ignore')})
 except Exception as e:out.append({'url':q,'error':str(e)})
import os
os.makedirs('imagenes/tupi',exist_ok=True)
with open('imagenes/tupi/diagnostico.json','w') as f:json.dump(out,f,indent=2)
print(json.dumps(out,indent=2)[:15000])
