from copilot.security.policy import Policy
from copilot.core.models import Action,Risk
def test_financial_denied_without_role():assert not Policy().decide(Action(tool="trade.propose",risk=Risk.FINANCIAL),[]).allow
def test_write_needs_approval():assert Policy().decide(Action(tool="crm.write",risk=Risk.WRITE),[]).approval
def test_credential_denied():assert not Policy().decide(Action(tool="credential.read"),["admin"]).allow
