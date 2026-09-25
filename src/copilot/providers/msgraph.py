from copilot.providers.http import HTTP
class MicrosoftGraph:
 def __init__(self,token,base="https://graph.microsoft.com/v1.0",http=None):self.t=token;self.base=base.rstrip("/");self.h=http or HTTP()
 def hdr(self):return {"Authorization":"Bearer "+self.t,"Content-Type":"application/json"}
 async def me(self,a):return (await self.h.request("GET",self.base+"/me",headers=self.hdr())).json()
 async def search_drive(self,a):
  q=a["query"].replace("'","''");u=self.base+f"/me/drive/root/search(q='{q}')"
  d=(await self.h.request("GET",u,headers=self.hdr())).json()
  return [{"id":x.get("id"),"name":x.get("name"),"webUrl":x.get("webUrl")} for x in d.get("value",[])]
 async def send_mail(self,a):
  body={"message":{"subject":a["subject"],"body":{"contentType":"Text","content":a["body"]},
   "toRecipients":[{"emailAddress":{"address":x}} for x in a["to"]]}}
  await self.h.request("POST",self.base+"/me/sendMail",headers=self.hdr(),json=body);return {"sent":True}
 async def create_event(self,a):
  return (await self.h.request("POST",self.base+"/me/events",headers=self.hdr(),json=a["event"])).json()
