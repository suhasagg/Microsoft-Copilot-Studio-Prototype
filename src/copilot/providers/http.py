import httpx,asyncio,random
class HTTP:
 def __init__(self,timeout=20,retries=3):self.c=httpx.AsyncClient(timeout=timeout);self.retries=retries
 async def request(self,m,u,**kw):
  last=None
  for n in range(self.retries):
   try:
    r=await self.c.request(m,u,**kw)
    if r.status_code in (429,500,502,503,504):
     last=RuntimeError(f"upstream {r.status_code}");await asyncio.sleep(min(2**n+random.random(),8));continue
    r.raise_for_status();return r
   except (httpx.TimeoutException,httpx.NetworkError) as e:last=e;await asyncio.sleep(min(2**n+random.random(),8))
  raise last or RuntimeError("provider unavailable")
