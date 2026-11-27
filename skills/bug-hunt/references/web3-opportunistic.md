# Web3 Opportunistic — smart-contract + token classes (one reference, never a standalone engagement)

This reference rides inside `bug-hunt` opportunistically. It is **not** a standalone skill and **not** a reason to start a web3 engagement. Use it only when the owner explicitly asks for a contract/token review on a target they own or are authorized to test, and only with source code or a test deployment — never against a live mainnet contract with real funds.

## Pre-dive kill signals (check BEFORE any code review)

- No real usage / negligible locked value — not worth a hunt.
- Unverifiable or proxy-hidden source — cannot establish what the code does.
- Owner-controlled mint / upgrade with no timelock — centralization risk, not a bug (killed by Q4 of the gate).
- No test deployment available — findings cannot be proven, and unproven findings are not submitted.

## The one rule

A contract finding is proven only by an executable proof (a test that demonstrates the exploit on a test deployment), never by reading the code and asserting the flaw. Same evidence standard as the rest of this skill.

## Smart-contract bug classes (10)

1. **Accounting desync:** internal ledger and actual token balances disagree — deposits/withdrawals that credit the wrong amount.
2. **Access control:** a sensitive function callable by anyone, or by a role that should not have it.
3. **Incomplete code path:** a branch (edge case, error path, first/last user) the accounting or access logic never covers.
4. **Off-by-one / boundary:** first-depositor, last-withdrawer, zero-amount, and rounding edges.
5. **Oracle / price manipulation:** a price feed an attacker can move, then a function that trusts it.
6. **Vault attacks (ERC4626-style):** share-price manipulation via donation or first-deposit inflation.
7. **Reentrancy:** state updated after an external call, so the call can re-enter and repeat the effect.
8. **Flash-loan attacks:** a single-transaction loan used to move a price or a vote, then profit before repayment.
9. **Signature replay:** a signed message usable twice, or on another chain/contract (missing nonce, chain ID, or domain separator).
10. **Proxy / upgrade issues:** storage collisions, uninitialized implementation, upgrade that bricks or hands over control.

## Token / meme-coin classes (8)

Rug-pull detection (honeypot — can buy but not sell; hidden mint; fee manipulation; liquidity-lock bypass), token authority abuse (freeze authority, mint authority, mutable metadata), and token-standard extension abuse. Fast red-flag sweep first: authorities, holders distribution, liquidity lock, sell test on a test deployment — a token that cannot be sold on a test deployment is the finding; a token with an owner mint function is centralization, not a bug, unless the mint is exercised against holders.

## What this reference does not cover

Live mainnet exploitation, fund recovery, private-key handling, bridge security, and consensus-layer issues are out of scope. Any of those is a human-expert engagement, not this skill.
