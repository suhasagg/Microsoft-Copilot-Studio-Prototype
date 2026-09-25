from pydantic import BaseModel
from copilot.core.models import Step,Plan
class Planned(BaseModel):steps:list[Step]
class Orchestrator:
 def __init__(self,llm):self.llm=llm
 async def plan(self,s):
  if self.llm:
   prompt="""Create a dependency-aware enterprise plan. Kinds: knowledge,tool,agent,flow.
Targets may include knowledge.search, graph.search_drive, graph.send_mail, graph.create_event,
dynamics.accounts, dynamics.create_task, servicenow.incidents, servicenow.create_incident,
research, crm, it_service, productivity, analyst, compliance, incident_triage, followup_task.
Prefer knowledge/read tools before mutations. Never use payment/wire/credentials."""
   p=await self.llm.with_structured_output(Planned).ainvoke(prompt+"\nGoal: "+s["goal"]);steps=p.steps
  else:steps=[Step(objective=s["goal"],kind="knowledge",target="knowledge.search")]
  return {**s,"plan":Plan(goal=s["goal"],steps=steps).model_dump(),"iteration":0,"stall":0}
 async def dispatch(self,s):
  p=Plan.model_validate(s["plan"]);done={x.id for x in p.steps if x.status=="done"}
  ready=[x for x in p.steps if x.status=="pending" and set(x.depends_on)<=done]
  if not ready:return {**s,"route":"verify"}
  x=ready[0];x.status="running";x.attempts+=1
  return {**s,"plan":p.model_dump(),"active_step":x.model_dump(),"route":x.kind}
 async def review(self,s):
  p=Plan.model_validate(s["plan"]);ok=s.get("last_result",{}).get("ok",False);aid=s["active_step"]["id"]
  for x in p.steps:
   if x.id==aid:x.status="done" if ok else "failed";x.result=s.get("last_result")
  return {**s,"plan":p.model_dump(),"iteration":s.get("iteration",0)+1,"stall":0 if ok else s.get("stall",0)+1}
 async def replan(self,s):
  p=Plan.model_validate(s["plan"]);p.revision+=1
  for x in p.steps:
   if x.status=="failed" and x.attempts<2:x.status="pending"
  return {**s,"plan":p.model_dump(),"stall":0}
