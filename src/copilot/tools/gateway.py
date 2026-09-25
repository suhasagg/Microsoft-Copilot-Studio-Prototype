from langgraph.types import interrupt
from copilot.security.policy import Policy
from copilot.security.audit import Audit
from copilot.core.idempotency import Idempotency
class Gateway:
 def __init__(self):self.handlers={};self.policy=Policy();self.audit=Audit();self.idem=Idempotency()
 def register(self,name,handler):self.handlers[name]=handler
 async def call(self,action,roles):
  d=self.policy.decide(action,roles);self.audit.append({"action":action.model_dump(mode="json"),"decision":d.__dict__})
  if not d.allow:return {"ok":False,"error":d.reason}
  if d.approval:
   x=interrupt({"type":"approval","action":action.model_dump(mode="json"),"reason":d.reason})
   if not (x is True or isinstance(x,dict) and x.get("approve")):return {"ok":False,"error":"approval denied"}
  if action.tool not in self.handlers:return {"ok":False,"error":"tool unavailable"}
  async def go():return await self.handlers[action.tool](action.args)
  try:
   if action.idempotency_key:
    r=await self.idem.run(action.idempotency_key,go);return {"ok":True,"output":r.get("result")}
   return {"ok":True,"output":await go()}
  except Exception as e:return {"ok":False,"error":type(e).__name__+":"+str(e)[:300]}
