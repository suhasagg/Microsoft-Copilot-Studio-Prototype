from __future__ import annotations
from enum import Enum
from typing import Any,Literal,TypedDict
from pydantic import BaseModel,Field
from uuid import uuid4
class Risk(str,Enum): READ="read";WRITE="write";COMMUNICATE="communicate";PRIVILEGED="privileged";FINANCIAL="financial"
class ToolSpec(BaseModel):
 name:str;description:str;risk:Risk=Risk.READ;input_schema:dict[str,Any]=Field(default_factory=dict);provider:str="internal"
class Step(BaseModel):
 id:str=Field(default_factory=lambda:str(uuid4()));objective:str
 kind:Literal["knowledge","tool","agent","flow"];target:str;depends_on:list[str]=Field(default_factory=list)
 status:Literal["pending","running","done","failed","blocked"]="pending";attempts:int=0;result:Any=None;evidence:list[str]=Field(default_factory=list)
class Plan(BaseModel):goal:str;steps:list[Step];revision:int=0
class Action(BaseModel):
 id:str=Field(default_factory=lambda:str(uuid4()));tool:str;args:dict[str,Any]=Field(default_factory=dict);risk:Risk=Risk.READ
 reason:str="";idempotency_key:str|None=None
class Evidence(BaseModel):id:str=Field(default_factory=lambda:str(uuid4()));source:str;title:str|None=None;text:str;metadata:dict=Field(default_factory=dict)
class State(TypedDict,total=False):
 request_id:str;thread_id:str;tenant_id:str;user_id:str;roles:list[str];goal:str;plan:dict;active_step:dict
 evidence:list[dict];outputs:list[dict];pending_action:dict;iteration:int;max_iterations:int;stall:int;final_answer:str;error:str
