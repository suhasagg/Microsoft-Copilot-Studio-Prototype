from copilot.providers.http import HTTP
class ServiceNow:
 def __init__(self,base,token,http=None):self.base=base.rstrip("/");self.t=token;self.h=http or HTTP()
 def hdr(self):return {"Authorization":"Bearer "+self.t,"Accept":"application/json","Content-Type":"application/json"}
 async def incidents(self,a):
  p={"sysparm_query":a.get("query","active=true"),"sysparm_limit":str(min(a.get("limit",20),100))}
  return (await self.h.request("GET",self.base+"/api/now/table/incident",headers=self.hdr(),params=p)).json()
 async def create_incident(self,a):
  return (await self.h.request("POST",self.base+"/api/now/table/incident",headers=self.hdr(),json=a["incident"])).json()
