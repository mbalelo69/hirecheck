# HireCheck

A public verification desk for job postings, built on GenLayer.

Fake job ads are a major fraud vector: scammers copy a real company's
name, invent a role, and ask applicants for "training fees", bank
details or crypto deposits. HireCheck checks a posting against the
company's own careers page — GenLayer validators independently fetch
that page and judge whether the role is really listed there.

## Lifecycle

1. `submit_case(company, role_claim, evidence_url)` — case stored OPEN.
   `evidence_url` is the company's own careers/jobs page.
2. `resolve_case(case_id)` — validators fetch the evidence page and
   judge the claim; consensus stores a verdict
   (**GENUINE / SUSPICIOUS / GHOST_JOB / UNVERIFIABLE**), a confidence
   bucket and a reason citing what the page shows. Status → RESOLVED.
3. `recheck_case(case_id, note)` — re-audit later (posting filled, page
   updated); the new verdict is **appended as a revision**, never
   overwriting history.
4. `get_case` / `list_cases` — read finalized state, no wallet needed.

Consensus uses a custom leader/validator pair
(`gl.vm.run_nondet_unsafe`): the leader fetches and judges, every
validator re-fetches and re-judges, accepting only if its own verdict
label matches. Fetched page content is treated as untrusted data
(prompt-injection defense).

## Deployment (Studionet, chain 61999)

- Contract: `0x43EB71e0817BF968D5EdEE44c37169Dc764D5D17`
  https://explorer-studio.genlayer.com/address/0x43EB71e0817BF968D5EdEE44c37169Dc764D5D17
- Frontend: https://mbalelo69.github.io/hirecheck/

## Finalized examples on-chain

| Case | Claim | Verdict |
|---|---|---|
| #0 | PSF jobs board lists Python developer openings | GENUINE (HIGH) |
| #1 | "Example Domain" hiring Senior Blockchain Engineer, pay a training deposit | SUSPICIOUS (HIGH), 2 revisions |
| #3 | PSF hiring Chief Meme Officer, $500k, no experience | GHOST_JOB (HIGH) |

Case #2 (a GitHub careers claim) is OPEN: the evidence page could not
be fetched by validators, so it stays unresolved rather than guessed —
anyone can call `resolve_case(2)` to retry.

## Files

- `contracts/hirecheck.py` — Intelligent Contract
- `index.html` — single-file frontend (reads finalized state live via
  genlayer-js, snapshot fallback; wallet form to submit new cases)
- `scripts/deploy_and_seed.py` — deploy + seed script
