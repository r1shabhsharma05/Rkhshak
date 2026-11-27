# Business Logic — price, quantity, money movement, races, exceptions

Business-logic bugs have no scanner signature: the request is well-formed, the server answers 200, and the business rule is what breaks. They are found by understanding the flow, not by fuzzing it.

## Price / quantity / coupon abuse

- **Negative quantity** in a cart: a negative line item reduces the total — prove with a checkout total on a test account, never a real payment.
- **Price tampering:** a `price` field in the request that the server trusts instead of its own catalogue price.
- **Coupon stacking:** apply the same coupon twice, combine mutually exclusive coupons, reuse a single-use coupon — especially where coupon + points + refund interact (complex flows hide edge cases).
- **Decimal / rounding abuse:** money movement that rounds in the attacker's favour, repeated many times.
- **Quantity limits:** buy more than stock, buy zero, buy a fractional unit where only whole units exist.

## Money-movement flaws (fintech surface)

Transfers, redemptions, withdrawals, card top-ups: test idempotency-key bypass (replay the same request with a changed or omitted idempotency key — does the transfer execute twice?), ledger/balance query IDOR, and decimal-precision abuse. A double-spend or double-credit demonstrated on test accounts is Critical; a theoretical double-spend is not — show the second credit landing.

## Race conditions

Two requests that must not both succeed, sent at the same time: redeem a coupon twice, spend a balance twice, claim a one-time reward twice. Single-packet / parallel-send techniques exist for this; the proof is two success responses and the resulting state (balance, redemption count) showing both applied. One success + one failure is the system working. Timing claims need interleaved trials (see `payload-arsenal.md`) — a single fast response proves nothing.

## Exceptional conditions (fail-open)

Feed an endpoint malformed or unexpected input — wrong type, broken JSON, oversized field, null byte, empty object — and watch whether it fails **open** (grants access, skips a check, returns data) or leaks internals (verbose stack trace, framework error page). A stack trace alone is hygiene; a stack trace that reveals a path to the next bug is context; a malformed input that bypasses a check is the finding. Always re-test with a well-formed input afterwards — if the well-formed input is correctly rejected, the malformed input only tripped an earlier parser (see the layer-ordering trap in `auth-session.md`).
