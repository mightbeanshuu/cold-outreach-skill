# SDE slice research (3 Dec 2026). STATUS: 2 provisional PASS (Transak, Parspec); target of 6 NOT reached. People lists are partial (see notes).

## Transak (transak.com)
- Funding: $16M strategic round Aug 2025 led by Tether + IDG Capital (Primal, 1kx, Protein, Genting) (https://www.theblock.co/press-releases/transak-raises-16m-strategic-round-from-tether-and-idg-capital-to-scale-stablecoin-payments-infrastructure-366612); CB Insights also lists an Apr 2026 round (unverified). Series A $20M May 2023 (CE Innovation). · Staff/growth: >70 staff in Bengaluru, aimed 150+ India team (https://www.businessinsider.in/cryptocurrency/news/ex-paytm-employees-join-crypto-focused-transak-as-it-doubles-down-on-its-india-expansion-plans/articleshow/90542349.cms); offices Bengaluru/Miami/London; multiple open roles (https://careers.transak.com) · Role: Software Engineer, Backend: Multiple Levels (SDE 1 - EM), Bangalore, posted 2026-11-16 (https://transak-inc.breezy.hr/p/750b99be3a2101-software-engineer-backend-multiple-levels-sde-1-em) · Pay: UNKNOWN (not stated; funded by Tether/IDG, so allowed). Caveat: JD says SDE1-EM, check if it says 1+ yrs before pitching as fresher.
- Hooks: Fiat/crypto on-ramp payments infra; FIU-India VDA SP registration (https://transak.com/eu/blog/transak-registers-with-fiu-india-as-a-virtual-digital-assets-service-provider); open-source SDK repos github.com/Transak.
- FIT: LimitPlane (Go/Redis rate limiter, Stripe webhook verification) fits payments-API backend with high-QPS/abuse limits.
- Email convention: first@transak.com (also first.last@ for some). Evidence from public GitHub commit authors in github.com/Transak repos: shiva@transak.com, debajit@transak.com, sachin@transak.com, anshul.garg@transak.com, harsh.shah@transak.com, shashank@transak.com, rushil@, rineesh@, pranjal@, shivam@, chandrasekar@, sandeep@, ahmed@ (gh api repos/Transak/*/commits). Note: two shapes seen, so first@ most common.

| name | title | linkedin | email | source |
|---|---|---|---|---|
| Yeshu Agarwal | Co-founder & CTO | (search linkedin "Yeshu Agarwal Transak"; URL not captured) | NEED-REVEAL | WebSearch result naming CTO |
| Sami Start | Co-founder & CEO | not captured | NEED-REVEAL | transak.com release |
| Rajat Mehrotra | Engineering lead (ex-Paytm Money; 2022 hire, verify current) | not captured | NEED-REVEAL | https://bwpeople.in/article/as-part-of-transaks-expansion-plans-rajat-mehrotra-and-sharad-agarwal-join-its-leadership-424095 |
| Sharad Agarwal | Product/design/data lead (2022 hire, verify current) | not captured | NEED-REVEAL | same |
| Shefali Singh | Transak (title unverified; surfaced for TA/HR query) | https://www.linkedin.com/in/shefali-singh-51359551/ | NEED-REVEAL | LinkedIn search |
| Chandrasekar Kuppusamy | Product & Solutions Engineering lead, Bengaluru | https://in.linkedin.com/in/ckdevrel | chandrasekar@transak.com (GitHub commits) | LinkedIn + gh commits |
| Sachin Thakur | Senior Software Engineer (backend/platform), Bengaluru | https://www.linkedin.com/in/thakursachin467/ | sachin@transak.com (GitHub commits) | LinkedIn + gh commits |
| Sajid Hussain Magadi | Transak, Bengaluru (title unverified) | https://www.linkedin.com/in/sajid-hussain-magadi-2a7818b6/ | NEED-REVEAL | LinkedIn search |
| Amit Kumar Rath | Transak (Bengaluru, title unverified) | https://www.linkedin.com/in/amitkumarrath/ | NEED-REVEAL | LinkedIn search |
| Aman Doshi | Transak (title unverified) | https://www.linkedin.com/in/aman-doshi-lavi/ | NEED-REVEAL | LinkedIn search |
| Chethan Gowda | Transak (title unverified) | https://www.linkedin.com/in/chethan-gowda-b9b90b1b9/ | NEED-REVEAL | LinkedIn search |
| Satya Sandeep | Transak (title unverified) | https://www.linkedin.com/in/satyasandeep/ | NEED-REVEAL | LinkedIn search |
Also: a New Delhi-based "Manager, Talent Acquisition" reposted the SDE-III Fiat Payments post (name not captured; find via careers page). Staff Product Manager in Bengaluru seen (name not captured). Titles flagged "unverified" need a LinkedIn check before use.

## Parspec (parspec.io)
- Funding: $20M Series A, July 2025, led by Threshold Ventures with Innovation Endeavors, Building Ventures, Heartland, Hometeam (https://builtin.com/articles/parspec-raises-20m-series-a-20250709); ~$31.5M total · Staff/growth: Bengaluru engineering expansion post (ML, QA lead, SDET) by Sameer Kulkarni; many fresh Ashby postings Nov 2026 (https://jobs.ashbyhq.com/parspec); HQ San Mateo, India dev centre in Bengaluru. Headcount not verified (assumed >20; verify) · Role: Software Engineer - 1 (Backend), Hybrid Bangalore, posted 2026-11-17 (https://jobs.ashbyhq.com/parspec/33854703-7d89-4bf1-9a08-9555f22cd21b); also SWE-2 Backend 2026-11-16. JD mentions "experienced"; hiring map says 1+ yrs. · Pay: UNKNOWN (not on JD; Threshold-backed).
- Hooks: AI inference infra duty in the JD (deploy/scale model inference across CPU/GPU, sub-second latency APIs); AI catalogue of millions of construction products.
- FIT: LimitPlane (Go/K8s, low-latency distributed backend) + Knative MCP (LLM-to-infra), matches "AI Inference Infrastructure" bullet.
- Email convention: unknown (no commits/published addresses found).

| name | title | linkedin | email | source |
|---|---|---|---|---|
| Pratyush Havelia | Co-founder & CTO (Bangalore hiring) | https://www.linkedin.com/in/pratyush-havelia-9a139550/ | NEED-REVEAL | LinkedIn |
| Forest Flager | Co-founder & CEO | not captured | NEED-REVEAL | Parspec JD |
| Sharique Arshi | Lead Software Architect | not captured | NEED-REVEAL | Parspec leadership listing |
| Jolan Martin | Product Manager | not captured | NEED-REVEAL | same |
| Saurabh Khemka, PhD | AI Lead | not captured | NEED-REVEAL | Havelia post |
| Sameer Kulkarni | Parspec, posts Bengaluru eng hiring / talent work | https://www.linkedin.com/in/sameer-kulkarni1994/ | NEED-REVEAL | LinkedIn |
| Rajasekar Murugan | Parspec, Bengaluru | https://www.linkedin.com/in/rajasekar-murugan-a249174/ | NEED-REVEAL | LinkedIn |
| Sunny Pathak | ML Engineer II / Sr SWE, Bengaluru | https://www.linkedin.com/in/sunny-pathak-55660b151/ | NEED-REVEAL | LinkedIn |
| Parikshit Misra | Parspec, Bengaluru | https://www.linkedin.com/in/parikshit-misra-a2721a30/ | NEED-REVEAL | LinkedIn |
Only 9 names; no verified HR/TA head or EM found. Titles for the last 3 unverified.

## FAIL list
- AiPrise, DevRev, Atlan, Sprinto, Last9, Cashfree, Setu, Hevo, Decentro, Juspay, Smallcase, Hasura, Nanonets, Zeta, Postman, Razorpay, Univest, Observe.AI, Vahan, SigNoz, Runable, Bolna, Stable Money, Plum, Zenskar: jh check HIT (already contacted)
- Infinity (YC W24): 15 staff (<20)
- Cardboard (YC W26): ~8 staff
- Even Healthcare: Series B Oct 2026 Khosla, but only role is 4+ yr backend posted 6+ months ago, no live roles
- Dezerv: only Senior SWE (Sept) and testing intern
- Vegapay: Series A Nov 2026 (Vertex/Prosus) but HQ Mumbai, only FDE 2-3 yrs, backend listings stale
- KoinX: no 2025-26 round, HQ not Bengaluru
- Loadshare: last round 2022, roles only on aggregators
- Bluno: no company evidence found
- Khatabook: no 2025-26 round verified, role 1-2 yrs, portal unverified
- Oolka: Accel Series A but no SDE role found
- Gushwork: Lever shows no engineering SDE role
- UptimeAI, Prodigal, Emergent, Bolna: AI-first slice (other agent) / FDE
- Slice (greenhouse board): is slice.com pizza software, not Indian fintech
- Xflow, Different, Botsync, Multiplier, Khatabook, Superleap: not verified (no ATS role fetched)

## ROUND 2 ADDENDUM (3 Dec, later)
### Transak: more COMMIT-VERIFIED addresses (latest commit date in Transak org repos, gh api repos/Transak/*/commits)
debajit@transak.com (Debajit Roy, 2026-11-26) · harsh.shah@transak.com (Harsh, 2026-08-26) · rineesh@transak.com (rineesh-tsk, 2026-08-04) · rushil@transak.com (2026-07-17) · chandrasekar@transak.com (Chandrasekar Kuppusamy, 2026-07-08) · sandeep@transak.com (Sandeep Kumar, 2026-03-06) · anshul.garg@transak.com (2025-06-17) · pranjal@transak.com (2025-02-17) · shiva@transak.com (Shiva Kumar Mangina, 2024-02-29; older) · sachin@transak.com (Sachin Thakur, last 2021, stale) · shashank@ (2022) · shivam@ (2021) · ahmed@ (2020). Convention: first@transak.com (first.last@ for anshul.garg, harsh.shah). Recent (2026) usable: Debajit Roy, Harsh (Shah), rineesh, rushil, Chandrasekar, Sandeep Kumar. Commit-author != confirmed current employee or Bangalore; no LinkedIn matched for Debajit/Harsh/rineesh/rushil/Sandeep (search by name + Transak before sending).

### New PASS this round: none. Checked and failed
- Botsync (botsync.co): IvyCap-led $11M, 18 Nov 2026 (https://yourstory.com/2026/11/botsync-raises-11m-to-expand-industrial-automation), Singapore HQ with Bengaluru office; roles on Workable "SDE-I (Integrations)" https://apply.workable.com/botsync-1/j/4A201D8F01 (Python/C++, backend, Golang desirable) BUT requires 1-3 yrs and posting date not shown; robotics/hardware firm. Weak/borderline, not a clean PASS. Only emails seen: contact@botsync.co, nikhil@botsync.co (ROS package author, old). Convention unknown.
- Xflow: careers page lists no engineering role visible; email jobs@xflowpay.com was published in old postings; no live role verified.
- Different (GC+Together $48M seed, 20 Oct): Ashby board returns no Bengaluru role today.
- Multiplier, Khatabook, Superleap: no fetchable board / no role verified (Superleap jh = INFO, previously contacted/researched).
- Revefi: Lever backend role dated 2024, last round Sept 2024, HQ Redmond. FAIL.
- Pixxel: BLR, big 2026 round, but all software roles ask 3+ yrs; only AI&Data intern posted Jul 2026 (>60 days). FAIL on role.
- Cent (Blume/SPC $15M Series A, Oct 2026), PowerUp Money (Peak XV/Accel $10M, Nov 2026), Scimplify, Superhealth, Amaha, Mitti Labs, Vaaree, altM, Agni Robotics: funded in 2026, jh NEW, but no engineering role found on any ATS/search. Not verified; leads for a manual LinkedIn jobs check (Cent and PowerUp Money are the best).
- Proximity Works, AI Accountant, YouTrip, Updraft (Workable BLR roles): senior/SDE-II only.
