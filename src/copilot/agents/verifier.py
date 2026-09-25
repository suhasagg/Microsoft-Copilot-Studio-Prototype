class Verifier:
 async def run(self,s):
  steps=s.get("plan",{}).get("steps",[]);bad=[x for x in steps if x["status"]!="done"]
  ans=f"Completed {len(steps)-len(bad)}/{len(steps)} planned steps for: {s['goal']}. Evidence: {len(s.get('evidence',[]))}."
  if bad:ans+=" Unresolved: "+"; ".join(x["objective"] for x in bad)
  return {**s,"final_answer":ans,"verification":{"complete":not bad,"unresolved":len(bad)}}
