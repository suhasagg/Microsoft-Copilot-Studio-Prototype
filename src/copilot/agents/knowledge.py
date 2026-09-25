from copilot.agents.base import Agent
class KnowledgeAgent(Agent):
 async def run(self,s):
  rows=await self.k.search(s["tenant_id"],s["user_id"],s["active_step"]["objective"])
  return {**s,"evidence":[*s.get("evidence",[]),*rows],"last_result":{"ok":True,"output":{"evidence":len(rows)}}}
