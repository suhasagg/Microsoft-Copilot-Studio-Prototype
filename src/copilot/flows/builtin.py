from copilot.core.models import Action,Risk
async def incident_triage(state,args,g):
 r=await g.call(Action(tool="servicenow.incidents",args={"query":args.get("query","active=true"),"limit":10},risk=Risk.READ),state.get("roles",[]))
 return {"flow":"incident_triage","result":r}
async def followup_task(state,args,g):
 a=Action(tool="dynamics.create_task",args={"task":{"subject":args["subject"],"description":args.get("description","")}},
          risk=Risk.WRITE,reason="create CRM follow-up",idempotency_key=args.get("idempotency_key"))
 return {"flow":"followup_task","result":await g.call(a,state.get("roles",[]))}
