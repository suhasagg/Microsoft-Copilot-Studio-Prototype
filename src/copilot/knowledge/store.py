from copilot.core.models import Evidence
class KnowledgeStore:
 def __init__(self):self.docs=[]
 def ingest(self,tenant,source,title,text,acl=None):
  self.docs.append({"tenant":tenant,"source":source,"title":title,"text":text,"acl":acl or []})
 async def search(self,tenant,user,query,k=8):
  terms=set(query.lower().split());rows=[]
  for d in self.docs:
   if d["tenant"]!=tenant or d["acl"] and user not in d["acl"]:continue
   score=len(terms & set(d["text"].lower().split()))
   if score:rows.append((score,d))
  rows.sort(key=lambda x:x[0],reverse=True)
  return [Evidence(source=d["source"],title=d["title"],text=d["text"][:12000],metadata={"score":s}).model_dump() for s,d in rows[:k]]
