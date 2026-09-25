from copilot.agents.child_agents import ResearchAgent,CRMAgent,ITServiceAgent,ProductivityAgent,AnalystAgent,ComplianceAgent
class DelegateAgent:
 def __init__(self,llm,g,k,f):
  self.a={"research":ResearchAgent(llm,g,k,f),"crm":CRMAgent(llm,g,k,f),"it_service":ITServiceAgent(llm,g,k,f),
          "productivity":ProductivityAgent(llm,g,k,f),"analyst":AnalystAgent(llm,g,k,f),"compliance":ComplianceAgent(llm,g,k,f)}
 async def run(self,s):
  t=s["active_step"]["target"]
  if t not in self.a:return {**s,"last_result":{"ok":False,"error":"child agent unavailable"}}
  return await self.a[t].run(s)
