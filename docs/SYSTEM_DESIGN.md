# Distributed production topology
API/WAF -> Identity -> LangGraph control plane -> PostgreSQL checkpoints/state
                                      |-> transactional outbox -> Kafka
                                      |-> connector workers -> Graph/Dynamics/ServiceNow/custom REST
                                      |-> MCP gateway -> approved MCP servers
                                      |-> knowledge retrieval -> governed search/vector stores
                                      |-> computer-use/browser sandbox pool
Use idempotency for external mutations, reconciliation for ambiguous outcomes, deadlines/retries/circuit breakers,
worker leases/fencing, home-region thread ownership, object storage for artifacts and OpenTelemetry end-to-end.
