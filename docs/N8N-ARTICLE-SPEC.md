# New articles through n8n: spec, gate and pace

Owner of this spec and the site: the EarningMoneyOnline Claude session. The n8n-staff session builds the workflows to this spec. Written 5 Dec 2026 from R's brief through the Manager.

## Why this is strict

Google's November 2026 core update ran 10 to 24 Nov 2026. Google impressions on this site fell from about 900 a day (13 to 20 Nov) to about 30 a day from 25 Nov. There is no manual action, robots and canonicals are clean, and 390 pages are still indexed. So the cause is a site wide quality reassessment, not a technical fault. A young domain with many AI assisted articles, nightly rewrites that bumped dates, and bursts of new pages is the profile this update demoted.

Google's scaled content abuse policy targets sites that publish many pages mainly to rank. R's target of 1,500 new articles in December can only be safe if every page is genuinely useful and the pace rises only while Google keeps indexing them.

## Every new article must

1. Answer the search in the first paragraph, in under 90 words, with a figure or a plain yes or no.
2. Carry one table of real data, each figure linked to an official or primary source (GOV.UK, ONS, HMRC, Ofgem, FCA, DVLA, the provider's own page) checked on the day.
3. Have a `Frequently asked` H2 with 3 to 5 real People Also Ask questions, 40 to 60 word answers. The generator turns these into FAQPage data.
4. Be at least 900 words, plain British English, short paragraphs, no long dashes, no emoji.
5. Not copy another page: new headline, under 15% shared 8 word runs with any existing article.
6. Never invent a figure, quote, person, case study, review, customer count or result. No "guaranteed pass", no "trusted by", no star ratings.
7. Use the site's markers (`emo:meta`, `emo:h1`, `emo:sf`, `emo:when`, `emo:body`) so `tools/build-preview.py --live` builds it.

`python3 -I tools/article_gate.py articles/<slug>.html` checks 1 to 6. Nothing that fails is published.

## Links to our own sites

1. Only our own sites are linked in comparisons. Other options may be named, not linked, unless the link is an official source.
2. Explain plainly why ours is useful and how to use it.
3. Ownership line: the generator adds "EarningMoneyOnline and <site> are both run by JAGAT IT UK LTD." under any article that links one of our sites. Do not remove it. Hiding ownership breaks the UK DMCC Act 2024 rules on hidden advertising, the ASA CAP code and Google's spam policy.
4. Exams: write "hard mock tests that match the real exam", never "guaranteed pass".

## Sections and first topics

1. Sponsor jobs: free and easy sponsor jobs UK, how to find a licensed sponsor, link https://sponsorjobuk.com only.
2. Exams: SERU, Life in the UK, SIA, CPC, car theory, drone. Compare and link our mock test sites.
3. Care homes: how carers earn, how care homes earn, careers pages of homes that are hiring, and carestaffsync.co.uk.
4. Earning with APIs, free and paid. A placeholder section until our data API hub is live, then link it.
5. Save money with our check sites: free MOT check before buying a used car, flood risk before renting, and so on.

## Pace and stop rules

1. Week 1: 5 new articles a day.
2. Each Monday read Search Console: share of last week's new URLs indexed, and total impressions.
3. Raise to 15, then 30, then 50 a day only when at least 60% of the previous week's new URLs are indexed and impressions are not falling.
4. Stop all publishing and report to the Manager when indexed share falls under 40%, or weekly impressions fall 20% or more.
5. Never publish more than the day's batch, and never rewrite old articles in bulk at the same time.

## Rewrites of old articles

Paused on 5 Dec 2026: repo variable `EMO_N8N_IMPROVE` = `off`. Turn it back on only after Google impressions recover, and then with `EMO_N8N_AUTOMERGE=false` for the first week so a human or Claude reviews each batch.
