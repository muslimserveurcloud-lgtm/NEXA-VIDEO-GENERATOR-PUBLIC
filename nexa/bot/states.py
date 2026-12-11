# Per-process conversation state. For multi-instance deployments, replace with Redis-backed state.
PENDING: dict[int, str] = {}
