import asyncio
class Idempotency:
 def __init__(self):self.rows={};self.lock=asyncio.Lock()
 async def run(self,key,fn):
  async with self.lock:
   if key in self.rows:return self.rows[key]
   self.rows[key]={"status":"running"}
  try:r=await fn()
  except Exception:
   async with self.lock:self.rows.pop(key,None)
   raise
  async with self.lock:self.rows[key]={"status":"done","result":r}
  return self.rows[key]
