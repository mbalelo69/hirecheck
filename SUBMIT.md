# HireCheck — Portal submission fields (siap copas)

Repo yang harus dibuat user dulu (publik, kosong): `hirecheck`
→ https://github.com/new — lalu beri Muse GitHub App akses, bilang
"repo siap", agent push semua file + user aktifkan Pages
(Settings → Pages → Deploy from a branch → main / (root) → Save).
Website baru valid setelah Pages aktif.

Primary tag saran: AI & Agents · Tag 1: Source Verification ·
Tag 2: AI Policy Enforcement (atau Fraud Prevention kalau ada).

## 1. Project name
```
HireCheck
```

## 2. One-liner (≤180 char)
```
Validators fetch a company's own careers page and judge whether a job posting is really listed there, storing a consensus verdict with revision history.
```

## 3. Description (≤1000 char)
```
HireCheck is a public verification desk for job postings. Fake job ads copy a real company's name, invent a role, and ask applicants for training fees or deposits. Anyone submits the company, the role claim exactly as advertised, and the company's own careers page URL. The Intelligent Contract stores the case OPEN; resolve_case makes GenLayer validators independently fetch that page and judge whether the role is really listed, storing a consensus verdict (GENUINE / SUSPICIOUS / GHOST_JOB / UNVERIFIABLE) with confidence and a reason. recheck_case re-judges later and appends a revision, never overwriting history. GenLayer is central: matching a claimed role against a live careers page is a natural-language judgment over web evidence, with consensus on the discrete verdict label. The frontend reads finalized Studionet state with no wallet. Examples on-chain: a real jobs board GENUINE, a deposit-asking ad SUSPICIOUS (2 revisions), an invented $500k role GHOST_JOB.
```

## 4. How-to (heading + instruction)
Heading:
```
Read a finalized verification
```
Instruction:
```
Open the website and read case #1: a "Senior Blockchain Engineer" ad asking for a refundable training deposit. Validators fetched the evidence page and returned SUSPICIOUS (HIGH), already with 2 revisions. No wallet needed. Then compare case #0 (GENUINE) and case #3 (GHOST_JOB) — the same jobs board, opposite verdicts.
```

## 5. Expected verification outcome
```
Case #1 shows SUSPICIOUS (HIGH) with a reason citing the placeholder page and the deposit red flag, plus 2 revisions; case #0 shows GENUINE and case #3 shows GHOST_JOB, all read live from the Studionet contract without a wallet.
```

## 6. Website (required, setelah Pages aktif)
```
https://mbalelo69.github.io/hirecheck/
```

## 7. GitHub + contract/evidence
GitHub Repository:
```
https://github.com/mbalelo69/hirecheck
```
Contract link:
```
https://explorer-studio.genlayer.com/address/0x43EB71e0817BF968D5EdEE44c37169Dc764D5D17
```
Evidence txs:
```
Deploy: https://explorer-studio.genlayer.com/tx/0xf3b0fe7435b87b40575aa755fbd5bae9d61cf654a2b0aca75dfd689c034914ca
Resolve case 0 (GENUINE): https://explorer-studio.genlayer.com/tx/0x077bf5da18e8c95500d736437ac767af80b13f8933268fffb71a92d42a582336
Resolve case 1 (SUSPICIOUS): https://explorer-studio.genlayer.com/tx/0x9255623d96c79b6d2acf275c720c868b6ad774bf6a62be57dca608a9b21d3238
Recheck case 1 (revision 2): https://explorer-studio.genlayer.com/tx/0x757f261c122bc9e2af76125ee88dde5b9aecf0b8eb45398fd0eeafbc3fc9823d
Resolve case 3 (GHOST_JOB): https://explorer-studio.genlayer.com/tx/0x02e43199cbd5af06301aa38c134dde27c8065c153b0fb2864dadc98c07566f6c
```

Demo video: kosongkan (optional).

Logo prompt saran: "Logo for HireCheck, a job-posting verification
desk: a briefcase with a magnifying glass and a shield checkmark,
dark navy background, blue and green accents, trustworthy mood, no text"
