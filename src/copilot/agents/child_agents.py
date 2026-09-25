from copilot.agents.base import Agent
from copilot.core.models import Action,Risk
class ResearchAgent(Agent):
 async def run(self,s):
  ev=await self.k.search(s["tenant_id"],s["user_id"],s["active_step"]["objective"],12)
  return {**s,"evidence":[*s.get("evidence",[]),*ev],"last_result":{"ok":True,"output":{"sources":len(ev)}}}
class CRMAgent(Agent):
 async def run(self,s):
  r=await self.g.call(Action(tool="dynamics.accounts",args={"name":s["active_step"]["objective"],"limit":20},risk=Risk.READ),s.get("roles",[]))
  return {**s,"last_result":r}
class ITServiceAgent(Agent):
 async def run(self,s):
  r=await self.g.call(Action(tool="servicenow.incidents",args={"query":"active=true","limit":20},risk=Risk.READ),s.get("roles",[]))
  return {**s,"last_result":r}
class ProductivityAgent(Agent):
 async def run(self,s):
  r=await self.g.call(Action(tool="graph.search_drive",args={"query":s["active_step"]["objective"]},risk=Risk.READ),s.get("roles",[]))
  return {**s,"last_result":r}
class AnalystAgent(Agent):
 async def run(self,s):
  nums=[len(s.get("evidence",[])),len(s.get("outputs",[])),s.get("iteration",0)]
  return {**s,"last_result":{"ok":True,"output":{"evidence_count":nums[0],"output_count":nums[1],"iterations":nums[2]}}}
class ComplianceAgent(Agent):
 async def run(self,s):
  prohibited=[x for x in s.get("plan",{}).get("steps",[]) if x.get("target") in {"payment.execute","wire.execute","credential.read"}]
  return {**s,"last_result":{"ok":not prohibited,"output":{"prohibited_steps":len(prohibited)}}}
