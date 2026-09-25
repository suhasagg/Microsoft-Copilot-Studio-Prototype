import pytest
from copilot.knowledge.store import KnowledgeStore
@pytest.mark.asyncio
async def test_acl():
 k=KnowledgeStore();k.ingest("t","s","doc","refund policy gold",acl=["u1"])
 assert len(await k.search("t","u1","refund gold"))==1
 assert len(await k.search("t","u2","refund gold"))==0
