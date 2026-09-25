from copilot.agents.base import Agent
from copilot.core.models import Action,Risk
class ToolAgent(Agent):
 riskmap={"graph.send_mail":Risk.COMMUNICATE,"graph.create_event":Risk.WRITE,"dynamics.create_task":Risk.WRITE,
          "servicenow.create_incident":Risk.WRITE}
 async def run(self,s):
  x=s["active_step"];risk=self.riskmap.get(x["target"],Risk.READ)
  args={"query":x["objective"]}
  if x["target"]=="graph.search_drive":args={"query":x["objective"]}
  r=await self.g.call(Action(tool=x["target"],args=args,risk=risk,reason=x["objective"],idempotency_key=x["id"] if risk!=Risk.READ else None),s.get("roles",[]))
  return {**s,"last_result":r}
