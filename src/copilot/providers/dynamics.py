from copilot.providers.http import HTTP
class Dynamics365:
 def __init__(self,base,token,http=None):self.base=base.rstrip("/");self.t=token;self.h=http or HTTP()
 def hdr(self):return {"Authorization":"Bearer "+self.t,"Accept":"application/json","Content-Type":"application/json"}
 async def list_accounts(self,a):
  params={"$select":"accountid,name,revenue","$top":str(min(a.get("limit",20),100))}
  if a.get("name"):params["$filter"]="contains(name,'"+a["name"].replace("'","''")+"')"
  return (await self.h.request("GET",self.base+"/api/data/v9.2/accounts",headers=self.hdr(),params=params)).json()
 async def create_task(self,a):
  return (await self.h.request("POST",self.base+"/api/data/v9.2/tasks",headers=self.hdr(),json=a["task"])).json()
