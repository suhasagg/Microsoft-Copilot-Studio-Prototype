class FlowEngine:
 """Deterministic agent-flow engine: named workflows are code, not LLM-generated execution."""
 def __init__(self,gateway):self.g=gateway;self.flows={}
 def register(self,name,fn):self.flows[name]=fn
 async def run(self,name,state,args):
  if name not in self.flows:return {"ok":False,"error":"flow not registered"}
  return await self.flows[name](state,args,self.g)
