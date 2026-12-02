# Idempotency, REST & TypeScript Interface Patterns

Reference patterns for `api-and-interface-design`.

## 1. Honouring an `Idempotency-Key`

Accepting the header is the contract; honouring it atomically is the implementation.

- **Derive from intent, not attempt:** Never use `crypto.randomUUID()`, `Date.now()`, or `userId:amount` on the retrying layer. Accept `req.headers['idempotency-key']` from the client or derive from an immutable initiating ID (`charge:v1:${orderId}`).
- **Claim atomically via unique constraint (never `SELECT` then `INSERT`):**

```typescript
try {
  await db.insert({ callerId, key, state: 'in_progress', requestHash });
} catch (e) {
  if (isUniqueViolation(e)) return replayOrReject(callerId, key, requestHash);
  throw e;
}
const result = await executeSideEffect();
await db.update({ callerId, key, state: 'succeeded', response: result });
```

- **Guard payload hash:** Same key with a different `requestHash` is a client bug—fail loudly with `422` (`IDEMPOTENCY_KEY_REUSED`), never silently return the first response.
- **In-flight & crash recovery:** Pick deliberately between `409 Conflict` (client retries), bounded wait, or `202` + status URL—never let a concurrent attempt pass because the first "looks stuck". Persist intent *before* calling out so a crash between `executeSideEffect()` and `db.update` leaves an `in_progress` row for bounded reconciliation rather than retrying blindly.
- **Three outcomes:** Every external call yields `success`, `failure`, or `unknown` (timeout). Persist intent *before* calling out so crash/timeout recovery resolves state instead of duplicating charges.
- **Retention:** Outlive the longest retry path (including 7-day DLQ replays or provider dispute windows).

## 2. REST Resource, Pagination & PATCH Patterns

```text
GET    /api/tasks              -> List (paginated + filtered)
POST   /api/tasks              -> Create
GET    /api/tasks/:id          -> Get single resource
PATCH  /api/tasks/:id          -> Partial update (only supplied fields)
DELETE /api/tasks/:id          -> Idempotent delete
GET    /api/tasks/:id/comments -> Sub-resource list
```

Return explicit pagination metadata (`{ data, pagination: { page, pageSize, totalItems, totalPages } }` or keyset cursors for large/live tables).

## 3. TypeScript Interface Patterns

- **Discriminated Unions** for explicit state machines (`{ type: 'pending' } | { type: 'in_progress'; startedAt: Date } | ...`).
- **Input/Output Separation:** Keep caller inputs (`CreateTaskInput`) distinct from server-generated records (`Task` with `id`, `createdAt`, `updatedAt`).
- **Branded IDs:** `type TaskId = string & { readonly __brand: 'TaskId' }` prevents swapping entity IDs across boundaries.

## 4. Common Rationalizations vs. Reality

| Rationalization | Reality |
|---|---|
| "Document the API later" | Types and schemas ARE the contract; define them first. |
| "Skip pagination for now" | Breaks the moment lists pass 100 items. Paginate from day one. |
| "Nobody relies on undocumented quirks" | Hyrum's Law: every observable behavior becomes a dependency. |
| "Maintain two API versions" | Multiplies maintenance and diamond dependency bugs; follow One-Version Rule. |
| "Queue guarantees exactly-once" | Broker ack and DB side effect are not one transaction; design idempotent consumers. |
