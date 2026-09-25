from copilot.agents.base import Agent
class FlowAgent(Agent):
 async def run(self,s):
  x=s["active_step"];r=await self.flows.run(x["target"],s,{"query":x["objective"],"subject":x["objective"],"idempotency_key":x["id"]})
  return {**s,"last_result":{"ok":bool((r.get("result") or {}).get("ok",True)),"output":r}}
