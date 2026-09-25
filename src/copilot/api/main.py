from uuid import uuid4
from fastapi import FastAPI
from pydantic import BaseModel
from langgraph.types import Command
from copilot.core.graph import build
app=FastAPI(title="Copilot-Studio-Inspired Enterprise Agent");graph=build()
class Req(BaseModel):goal:str;tenant_id:str="demo";user_id:str="user";roles:list[str]=[];thread_id:str|None=None
@app.get("/health")
async def health():return {"ok":True}
@app.post("/v1/agents/run")
async def run(r:Req):
 tid=r.thread_id or str(uuid4());s={"request_id":str(uuid4()),"thread_id":tid,"tenant_id":r.tenant_id,"user_id":r.user_id,
 "roles":r.roles,"goal":r.goal,"evidence":[],"outputs":[],"max_iterations":30}
 return {"thread_id":tid,"state":await graph.ainvoke(s,config={"configurable":{"thread_id":tid}})}
@app.post("/v1/agents/{thread_id}/resume")
async def resume(thread_id:str,approve:bool):
 return await graph.ainvoke(Command(resume={"approve":approve}),config={"configurable":{"thread_id":thread_id}})
