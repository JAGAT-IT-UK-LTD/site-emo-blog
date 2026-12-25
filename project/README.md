# Project passport: site-emo-blog

> Family: **Content / Media** · Owner: @ruhulamin0001 · Completeness: **52%** · Generated 2026-10-15
> Auto-filled from repo files only; `TBC` = unknown. **Never put secret values here.** Update after every change.

## Domain & DNS
earningmoneyonline.co.uk (VERIFIED: routed by Traefik on uk-vps 2026-10-15; TLS cert expires 2026-12-16; registrar TBC)

## Hosting/VPS & deploy
uk-vps (Traefik + Docker). Compose project `earningmoneyonline`, path `/root/earningmoneyonline (nginx static; synced from /root/emo-uk-repo by /root/deploy-emo.sh every 5 min)`. Containers: see path. Deploy remote: /root/emo-uk-repo → https://github.com/ruhulamin0001/emo-uk-site.git (OLD owner URL, redirect)

## GitHub
https://github.com/JAGAT-IT-UK-LTD/site-emo-blog (public), default branch main

## Brand
Uses design-system: https://github.com/JAGAT-IT-UK-LTD/design-system (logo/colours TBC)

## Website
https://earningmoneyonline.co.uk (HTTP 200 on 2026-10-15)

## Email
TBC

## Phone/web phone
TBC

## Apps
TBC

## Payment gateway
TBC

## Paperwork/legal
privacy page present, terms page present

## ENV (names only)
TBC

## Credentials
TBC

## Code/stack
Static HTML

## Database
TBC

## Data store/backups
No app-specific backup. Server-wide: nightly /root/ops/backup-databases.sh (every DB, keep 7) + backup-vps.sh (configs, keep 7) into /root/backups on the same disk. Off-site since 15 Oct 2026: nightly 04:30 age-encrypted archive → bd-vps `/srv/offsite/uk-vps` (14 days, sha256 + restore self-test). Cloudflare R2 third copy live since 16 Oct 2026 (encrypted, 7 days).

## Marketing
TBC

## Sales plan
TBC

## AI/agents
Claude Code, GitHub Copilot; last push 2026-10-15

## Progress
2026-11-06, Claude Opus 5.5: six docs in `docs/`, Liquid Glass design preview at https://earningmoneyonline.co.uk/preview/ (noindex), built by `tools/build-preview.py`. 9 Nov: new design live on every page (navy indigo, articles as a book page in Literata), built by tools/build-preview.py --live.

2026-11-09 late, Claude Opus 5.5: 8 September articles fact checked and published, 6 dated articles updated with the real outcome (Budget 28 Oct, Bank Rate 5 Nov and 17 Sep, mortgages, September CPI). New `tools/sync-sitemap-feed.py` keeps sitemap and feed complete. New article writing restarted from the cloud: routine `trig_01G9cJwhUBfKYaaWwpkwoM87`, Mon, Wed and Fri 07:00, rules in `docs/WRITE-RULES.md`, log in `docs/WRITE-LOG.md`.

2026-11-15, Claude Opus 5.5: 10 trending articles (money tricks and new kinds of income) published on R's ask, cash ISA article rewritten (£12,000 cut scrapped), three water articles corrected, three out of date articles moved to the front of the improve queue.
2026-12-25, Claude Opus 5.6: settlement dates corrected in ilr-after-skilled-worker-visa-5-years-uk and life-in-the-uk-test-for-ilr-or-citizenship-uk (10 years normal for Skilled Workers from 27 January 2027, HC 791; B2 English for settlement applications from 26 March 2027, HC 1691).
2026-12-03 night, Claude scheduled task emo-nightly-improve: 10 more articles improved and fact checked (Google fair ranking, heat pump dryer, HMRC nudge letter, immersion heater, induction hob, landline switch off, payrolling benefits, pensions inheritance tax, secondary glazing, student visa maintenance). Energy figures on the January 2027 cap. Queue: 180 of 456 done.
2026-12-03, Claude scheduled task emo-nightly-improve: 10 more articles improved and fact checked (Windows 10 ESU, AI Overviews opt out, boiler payback, boiling water tap, chest freezer, cordless vacuum, dishwasher, double glazing, electric shower, underfloor heating). Energy figures moved to the January 2027 cap. Queue: 170 of 456 done.
2026-11-09 night, Claude scheduled task emo-nightly-improve: 10 dated articles improved (SEO title and description, answer first, FAQ, internal links, every figure checked again, outcomes written in). Queue: 16 of 456 done, `python3 -I tools/improve.py status`.

2026-11-11, Claude scheduled task emo-nightly-improve: 10 more articles improved and fact checked (telecoms charter, UC health element, winter fuel, Chrome extensions, site reputation, pensions dashboards, Self Assessment registration, Renters Rights Act, school uniform, working from home relief). Queue: 26 of 456 done.

2026-11-11 night, Claude scheduled task emo-nightly-improve: 10 more dated articles improved and fact checked (NS&I rates, BNPL FCA rules, DWP driving ban, tipping law, mesothelioma dependants, tribunal time limits, ONS labour market, advisory fuel rates, DWP recovery costs, pensions dashboard connection deadline). Queue: 36 of 456 done.

2026-11-14, Claude scheduled task emo-nightly-improve: 10 more articles improved and fact checked (affiliate marketing for beginners, AI Overviews traffic, Amazon commission rates, Amazon earnings, high ticket trap, Amazon Associates rules, budget smartphone, car detailing, cut energy bills, declutter and sell). Queue: 46 of 456 done.

2026-11-18, Claude scheduled task emo-nightly-improve: 10 more articles improved and fact checked (side hustle tax rules, Autumn Budget 2026 outcome, Bank Rate 4%, DIY savings, freelance day rates, grow your own, coffee cart, password managers, photography income, print on demand). Queue: 60 of 456 done.

2026-11-20, Claude scheduled task emo-nightly-improve: 10 more articles improved and fact checked (side hustle with a full time job, remote jobs no degree, retro games resale, web hosting, fake Amazon reviews, salary sacrifice, budget wedding, sign up bonuses, Amazon FBA fees, laptop buying guide). Queue: 70 of 456 done.

2026-11-22, Claude scheduled task emo-nightly-improve: 10 more articles improved and fact checked (probation period, Budget frozen thresholds, MTD April 2027, MTD 2028, Warm Home Discount, Skilled Worker modern slavery rule, AI tools for small business, budget travel, crypto basics, Etsy fees). Queue: 80 of 456 done.

2026-11-23, Claude scheduled task emo-nightly-improve: 10 more articles improved and fact checked (antivirus, pay rise, budget headphones, free business software, frozen tax thresholds, make money with AI, mattress guide, smart thermostat, cashback credit cards, e-bikes). Queue: 90 of 456 done.

2026-11-24, Claude scheduled task emo-nightly-improve: 10 more articles improved and fact checked (cover letter, CV, dropshipping, interview tips, LinkedIn, no spend challenge, online tutoring, proofreading, rail fares 2027, slow cooker). Queue: 100 of 456 done.

2026-11-25, Claude scheduled task emo-nightly-improve: 10 more articles improved and fact checked (career change, transcription, virtual assistant, sole trader vs limited company, Rent a Room lodger, Amazon Associates vs Awin, apprenticeships, coffee at home, passive income, selling garden produce). Queue: 110 of 456 done.

2026-11-26, Claude scheduled task emo-nightly-improve: 10 more articles improved and fact checked (switch and save bills, VPN, YouTube earnings, Companies House ID verification, food delivery pay, affiliate site cost, driveway rental, UK jobs market, broadband price rises, dog walking). Queue: 120 of 456 done.

2026-11-28, Claude scheduled task emo-nightly-improve: 10 more articles improved and fact checked (HMRC crypto reporting, draught proofing, car insurance ABI Q3, dishwasher running cost, TV running cost, eBay seller fees, Child Benefit 16 to 19, fire and rehire now March 2027, heat pump grant, solar panels payback). Queue: 130 of 456 done.

2026-11-29, Claude scheduled task emo-nightly-improve: 10 more articles improved and fact checked (umbrella vs agency PAYE, Making Tax Digital for Income Tax, affiliate disclosure rules, affiliate vs display ads, air fryer vs oven, bookkeeping side hustle, unclaimed Child Trust Fund, Christmas temp jobs, council tax band challenge, dehumidifier running cost). Queue: 140 of 456 done.

2026-12-01, Claude scheduled task emo-nightly-improve: 10 more articles improved and fact checked (driving instructor cost, electric heater vs central heating, email list cost, flexible working request, fridge freezer replace, Google core update 2026, heated airer vs tumble dryer, Help to Save, HMRC P800, iPhone 18 vs iPhone 17). Queue: 150 of 456 done.

2026-12-02, Claude scheduled task emo-nightly-improve: 10 more articles improved and fact checked (loft insulation payback, Premium Bonds vs savings, redundancy pay, savings interest tax, State Pension April 2027, Statutory Sick Pay, student maintenance loan, TikTok Shop affiliate, Warm Home Discount, water meter). Queue: 160 of 456 done.

2026-11-15, Claude Opus 5.5: 10 trending articles (money tricks and new kinds of income) published on R's ask, cash ISA article rewritten (the £12,000 cut was scrapped), three water articles corrected, three out of date articles moved to the front of the improve queue.

2026-11-15 later, Claude Opus 5.5: calculators page, UK money dates page, one line footer on every page (full company details on Contact, Terms, Privacy), llms.txt, robots.txt keeps repo files out of search.

2026-12-05, Claude Opus 5.5: traffic drop traced to the Google November 2026 core update (10 to 24 Nov). Nightly n8n rewrite paused (repo variable EMO_N8N_IMPROVE=off). Articles that link a JAGAT site now carry "EarningMoneyOnline and <site> are both run by JAGAT IT UK LTD." FAQPage schema on 453 articles, legal name in publisher data. New article spec docs/N8N-ARTICLE-SPEC.md and gate tools/article_gate.py.

2026-12-05 later, Claude Opus 5.5: footer says trading name of JAGAT IT UK LTD, company number 17474995. First 5 section articles published through the gate: free sponsor jobs, easy sponsor jobs, Life in the UK practice, SERU practice, care worker pay. Topic queue for n8n in data/n8n-article-queue.json.

2026-12-05 batch 4, Claude Opus 5.5: 30 more niche articles through the gate, 611 live. Health and Care visa salary corrected (usually £25,000 or the going rate; £31,300 only for listed codes). Ownership line now reads "are all run" when two of our sites are linked.
2026-12-06 batch 5, Claude Opus 5.5: 40 more niche articles through the gate (ILR, chef, refusals, IT jobs, licence revoked, teachers, Life in the UK cost and ILR, citizenship, door supervisor exam, HGV licence cost, ADI parts 2 and 3, PCO cost, SERU booking, safer recruitment, homecare rates, mandatory training, live in care, missed visits, MOT advisories, stolen cars, MOT due date, ULEZ, auctions, tractors, motorbikes, man and van insurance, confirmation statement, CCJs, MOT, flood, EPC and price paid APIs, surface water, licensing fines, Awaab's law, radon in new builds, listed building consent, Article 4 HMO); 651 articles. Pace stays by hand at about 40 a day; n8n writer stays off (its dry run passed 1 of 2).
2026-12-05 late night, Claude Opus 5.5: batch 3, 30 more niche articles through the gate (sponsor jobs, exams, care, vehicles, business, property), 581 live. Writers state plainly where our product does not cover a topic.
2026-12-05 night, Claude Opus 5.5: batch 2, 30 more niche articles through the gate (sponsor jobs, exams and checks, care, vehicles, machinery and boats, property, APIs), 551 live. tools/sync-sitemap-feed.py no longer adds older multi line sitemap entries a second time (26 duplicates removed). Paternity article got its missing date line.
2026-12-05 evening, Claude Opus 5.5: R dropped the slow ramp, target about 40 articles a day. 30 more niche articles live through the gate, DBS fee fixed to £20, fonts load without blocking. n8n writer bridge: tools/n8n_articles.py and .github/workflows/emo-n8n-articles.yml (off until repo variable EMO_N8N_ARTICLES=on).
2026-12-04, Claude Opus 5.5: five high impression, zero click pages rewritten for the queries Google shows them for (best cashback credit cards, best budget phone, driving licence fees, new garage door cost, jobs without a degree). New titles, answer first openings, comparison tables, FAQ, every figure checked today. tools/build-preview.py now uses the "Updated" date for JSON-LD dateModified.
2026-12-03, Claude Opus 5.5: unslop polish pass (labels in sentence case, two calculator tiles centred, cookie bar and author avatar moved from the old green to indigo, no full stops on short subheadings).

2026-12-10, Muse workstream-5: 8 Dec 2026 articles (PR #77) wired into sitemap.xml (674 URLs), feed.xml (newest 30) and their category pages (659 articles linked); fixed their broken 404 cover.jpg image (og/twitter/JSON-LD) with topical Pexels images. 7 of 8 were unindexed on site: checks. assets/search.json update still pending (GitHub MCP CLI argument limit).

2026-12-19, Claude Sonnet 5.5 (R's order): ElevenLabs affiliate link added. Three new articles (make-money-with-ai-voiceovers-uk-2026, elevenlabs-review-uk-creators-plans-uses-limits, faceless-youtube-channel-ai-voice-uk-step-by-step) and tool cards in six existing AI and YouTube articles. Every page with the link opens with an "Ad: This article contains affiliate links..." label; links use rel="sponsored nofollow noopener" and open in a new tab. affiliate-disclosure.html names ElevenLabs.

2026-12-24, Claude Opus 5.5 (Email Desk task): ismybillfair (Awin 130561) tool card with Ad note in broadband-price-rises-uk-true-cost and switch-and-save-bills-uk; Awin section on the affiliate disclosure page. Search Console noindex email checked: every sitemap URL is indexable live; the noindex pages are /preview/ and the old privacy-policy.html, both on purpose. Note: tools/build-preview.py --live no longer matches main (it would rewrite 724 files and drop PR 109 changes), so it was not run.

## Competitors
TBC

## Google traffic/SEO
Google Search Console verification file present; Bing verification present; sitemap present (Search Console property / GA4 id TBC)

## Owner
@ruhulamin0001

## Risks
TBC
