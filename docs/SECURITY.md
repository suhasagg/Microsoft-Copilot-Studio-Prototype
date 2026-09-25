# Security architecture
LLM output is never authorization. Tool/agent/flow descriptions are routing metadata, not capabilities. All mutations
cross Gateway/Policy and pause for approval. Identity in production is derived from verified OIDC/JWT claims, never
tenant/user fields supplied by a caller. Knowledge retrieval applies tenant + document ACL filters before ranking.
MCP servers are allowlisted and every exposed remote tool receives a local risk classification. Secrets remain in a
broker/secret manager and are never placed in prompts/checkpoints. Audit is exported to immutable storage.
