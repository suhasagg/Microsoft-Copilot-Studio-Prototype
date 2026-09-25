from dataclasses import dataclass
from copilot.core.models import Action,Risk
@dataclass(frozen=True)
class Decision:allow:bool;approval:bool;reason:str
class Policy:
 deny={"payment.execute","wire.execute","credential.read","admin.impersonate","raw_sql"}
 def decide(self,a:Action,roles:list[str]):
  if a.tool in self.deny:return Decision(False,False,"prohibited capability")
  if a.risk==Risk.PRIVILEGED and "admin" not in roles:return Decision(False,False,"admin role required")
  if a.risk==Risk.FINANCIAL and "financial_operator" not in roles:return Decision(False,False,"financial role required")
  if a.risk in {Risk.WRITE,Risk.COMMUNICATE,Risk.PRIVILEGED,Risk.FINANCIAL}:return Decision(True,True,"human approval required")
  return Decision(True,False,"read capability")
