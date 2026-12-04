# Business logic safeguards

Enforce prices, quantities, ownership and allowed state transitions on the server. Use integer minor currency units or Decimal, database constraints, atomic transactions and scoped idempotency keys. Never trust client-supplied totals. Review concurrent updates and ensure rejected operations do not change state.

Defensive tests should cover invalid quantities, unauthorized operations, duplicate requests and prohibited state transitions using fictional local data.
