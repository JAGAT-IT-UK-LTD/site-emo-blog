# BRIEF, EarningMoneyOnline (site-emo-blog)

## What it is
earningmoneyonline.co.uk, a plain HTML blog about earning money online (456 article files, 8 category pages). Income is affiliate links, no customer pays the site directly.

## Where it is live
- https://earningmoneyonline.co.uk, 200 on 6 Nov 2026. `www` also 200 (no redirect to the bare name).
- No healthz (`/healthz` 404). Live `index.html` was byte for byte the same as `main` on 6 Nov 2026. Live sitemap and repo sitemap both have 410 URLs.
- 12 Dec 2026: footer on every page shows only "EarningMoneyOnline is a trading name of JAGAT IT UK LTD." (no company number); number and office stay on Terms, Privacy, Contact (ICO on Privacy and Contact). Generator `tools/build-preview.py` footer() changed too. Test: `BASE=https://earningmoneyonline.co.uk bash scripts/test-footer.sh`.
- 9 Nov 2026: R said go on, so every page now uses the new design (navy indigo Liquid Glass, articles as a book page in Literata). /preview/ stays as the test bed (noindex).

## Content state
- 24 Dec 2026 indexing: Google URL Inspection showed 294 of 710 articles never crawled (230 "URL is unknown to Google", 64 "Discovered, currently not indexed") and 16 crawled and left out; 400 indexed. 152 of the 230 unknown had no link from any indexed article (only 5 of the indexed lack one). First batch: 4 or more links from indexed guides, one homepage link and a direct first answer for january-sales-reselling-uk-2027-checklist, january-2027-money-reset-uk-side-hustle-plan, facebook-marketplace-christmas-january-selling-uk, energy-price-cap-january-2027-2166-what-the-26-percent-rise-costs-uk, what-sells-on-vinted-uk-winter-2026-real-margins, current-account-switch-bonuses-uk, etsy-uk-beginner-guide-digital-products-fees, gumroad-uk-beginner-guide-fees-free-first-funnel, gumroad-vs-etsy-vs-own-website-digital-products-uk, amazon-kdp-uk-beginner-guide-royalties-niches, tiktok-shop-uk-seller-fees-25-pound-product, facebook-marketplace-beginner-first-week-plan-uk, facebook-marketplace-what-sells-best-uk-2026, proofreading-side-hustle-uk, how-to-make-money-with-ai-uk-depth-guide, make-money-with-ai-voiceovers-uk-2026, trending-products-to-sell-uk-december-2026, selling-an-online-course-uk-costs, how-to-pick-an-affiliate-niche-uk, refurbished-phones-laptops-ebay-uk-real-margin. Compare on 7 January 2027.
- 25 Dec 2026 fact correction: settlement dates corrected in ilr-after-skilled-worker-visa-5-years-uk and life-in-the-uk-test-for-ilr-or-citizenship-uk (10 years normal for Skilled Workers from 27 January 2027, HC 791; B2 English for settlement applications from 26 March 2027, HC 1691). Text, dates and official sources only, no internal link changed. Leave both pages out of the 7 January 2027 comparison.
- 24 Dec 2026 link test: group A 20 pages (links and rewrite), group B 142 pages (links only), group C untreated, compare on 7 January 2027. Group B got one or two links each where a reader of the linking page would want the target; some have none because no natural source exists.
- Keep EMO_N8N_IMPROVE off and publish no new articles until the comparison on 7 January 2027, so the test stays clean.
- 24 Dec 2026: the 40 pages with the most Google impressions got new titles, descriptions and first paragraphs, related guide links and 12 homepage links (edited by hand, `build-preview.py --live` would wipe the homepage section). jury-service-pay-uk-what-you-lose now points its canonical at the "what you actually get" guide. Later the same day: the electricity VAT end date was corrected to 30 June 2027 across the articles, and the hand-written claim was removed from author boxes.
- 12 Dec 2026: /contact.html scrolled sideways about 11 px at 375 wide (the support email is one long word inside the article card). Fix: `.ab a{overflow-wrap:anywhere}` in `preview/assets/glass.css`, pages rebuilt for the new CSS hash. Note: `/contact` without `.html` is a 404 (nginx serves only the file name); every site link uses `/contact.html`.
- 9 Nov 2026: the 8 September articles are published (dated 9 Nov 2026, every figure checked again that day). Biggest fix: Severn Trent bills used water on 95% of supply, so the metered rate is £4.0945 a cubic metre, not £4.1758.
- 9 Nov 2026: six articles whose dates had passed now say what happened: Budget 28 Oct 2026 (Chancellor John Healey; savings and property income tax 24/44/49% from April 2027; trading allowance £3,000; National Living Wage £13.21), Bank Rate 5 Nov 2026 (raised to 4%, vote 8 to 1, next decision 17 Dec), Bank Rate 17 Sep (held at 3.75%), two mortgage pieces, September CPI 3.5% and the April 2027 uprating. They are marked done in `data/improve-queue.json`.
- `sitemap.xml` was missing 26 older articles as well; `tools/sync-sitemap-feed.py` adds every article and rebuilds `feed.xml` (newest 30). `feed.xml` had not changed since 21 Aug.
- Older live articles still use £4.1758 for Severn Trent water (water butt, low flow shower head and others). The nightly improvement should correct them to £4.0945.
- 15 Nov 2026: R asked for 10 trending articles on money tricks and new kinds of income, on top of the nightly run. Published: trading allowance £3,000, savings tax 24%, landlord property tax 24%, £100 Household Energy Payment, paid to use less electricity, Black Friday fake discounts, phone trade in vs resale, paid to train AI, UGC creator, renting out your car (only Turo and Hiyacar still run in the UK). Cash ISA article rewritten: the £12,000 cut was scrapped at Budget 2026, the limit stays £20,000. The three Severn Trent articles now use £4.0945.
- Out of date and moved to the front of the improve queue: `side-hustle-tax-rules-uk`, `autumn-budget-2026-uk`, `bank-rate-3-75-percent-what-your-savings-should-do-uk`.
- Some older covers have alt text that does not match the photo (Pexels 3943729 is euro notes, not a smart meter; 1370704 is San Francisco houses). The nightly run should fix alt text when it meets them.
- 15 Nov 2026 site upgrade (R: make the site better and more useful): `/calculators.html` (side hustle tax with the trading allowance, savings tax 2026 to 2027 vs 2027 to 2028, payback, water meter cost; rates from HMRC OOTLAR Annex A, maths tested), `/money-dates.html` (UK money dates Nov 2026 to Apr 2027 with sources), both on the homepage ("Do the sums yourself") and in every footer. Footer is now one line on every page (R's rule of 15 Nov); full company details on Contact, Terms and Privacy. `llms.txt` added. `robots.txt` now keeps /docs/, /tools/, /data/, /project/, .md and .py files out of search.
- Repo files such as BRIEF.md, CLAUDE.md, docs/ and tools/ are served publicly by the site (the 5 minute sync copies the whole repo). robots.txt only stops search engines. Blocking them needs an nginx or sync change on uk-vps (R's yes).
- `data/articles.json` is stale (51 entries, 16 Aug 2026). The preview builds its own index from the article files.

## Why new articles stopped (found 9 Nov 2026)
- Articles were written by two Claude Cowork scheduled tasks (Mon, Wed, Fri daily task and a Thursday weekly task) on the old Windows computer, saved under Downloads/emo-data, then approved in the Studio and committed.
- The computer moved to the Mac on 14 Oct 2026. The files came across (now in ~/Documents/from-windows/Downloads/emo-data) but the Cowork tasks did not. No article task exists on this Mac, local or cloud. The Studio was also split out of this repo on 15 Oct.
- Only the cloud routine "Monthly trending topics" (trig_01CVoS68gMvgrzDoM2m8hHJ1) is left, and it is turned off.
- Eight finished articles from 13 Sep 2026 were never published (about 2,050 words each, in emo-data/articles-home-2026-09-13): artificial grass vs lawn, deposit deductions fair wear and tear, eco 40 60 programme, heating oil price volatility, leaky toilet on a water meter, surface water drainage rebate, washer dryer vs separate machines, Water Smart rising block tariff. Their figures need a fresh check before publishing.

## Affiliate state (from the code, 9 Nov 2026)
- Amazon Associates: the account ID from Amazon's welcome email (27 Jul 2026) is `earningmon051-21`. Until 9 Nov 2026 the site used `earningmoneyonline-21`, which no Amazon email mentions, so those clicks may never have counted. All 212 links in 89 articles now carry `earningmon051-21`.
- Amazon emailed on 26 Oct 2026 that the account has no three qualified sales yet. Amazon closes an account without three qualified sales within 180 days, so around 23 Jan 2027 (counted from 27 Jul). Earnings are only visible in Associates Central (owner login).
- Awin: account approved 19 Aug 2026 (publisher 3046515). Only WebHosting UK approved the site (20 Aug). One link (eukhost) on the site, no approval email found for it. No commission emails.
- Skimlinks: written about in articles, but its script is not on the site, so it earns nothing.
- GA4 id G-GQ2B6EM9YC loads only after cookie consent.

- ElevenLabs (19 Dec 2026, R's order): affiliate link `https://try.elevenlabs.io/0d567pqkunsa` (partner programme link; it redirects to elevenlabs.io with a partner key; HEAD requests return 404, GET returns 200). Used in 3 new articles (`make-money-with-ai-voiceovers-uk-2026`, `elevenlabs-review-uk-creators-plans-uses-limits`, `faceless-youtube-channel-ai-voice-uk-step-by-step`) and 6 older ones (`ai-side-hustles-that-actually-pay-uk-2026`, `make-money-with-ai-uk`, `how-to-make-money-with-ai-uk-depth-guide`, `trending-ai-tools-free-tiers-earn-uk-december-2026`, `youtube-earnings-uk`, `best-ai-tools-uk-small-business`). Rules: an "Ad:" label at the top of each page, `rel="sponsored nofollow noopener"`, new tab, no income claims. Plan facts were read from elevenlabs.io on 18 Dec 2026 (USD, excluding tax; free plan non-commercial with attribution); recheck before editing. Not tested: no clicks, signups or commission are visible yet, and the affiliate dashboard is R's.

## Audit 19 Dec 2026 (Claude Opus 5.5)
- Google: impressions fell from about 580 a day (23 Nov) to 134 (24 Nov) and about 25 a day from 25 Nov. Pages that ranked stay indexed (11 of 12 sampled) but sit lower (for example Tesco vs Nectar position 21 to 57). 31% of the old impressions came from one page at position 77 (best cashback credit cards). Clicks were never more than 42 in 28 days.
- URL Inspection sample, 19 Dec: 0 of 14 December articles indexed (8 unknown to Google, 6 discovered not crawled); 7 of 10 random September articles still unknown to Google.
- The n8n article workflow is skipped every day (repo variable EMO_N8N_ARTICLES is not on). December articles came from hand batches (125 on 5 Dec, 48 on 14 Dec).
- Fixed: about and author pages no longer claim every guide is written by hand or that the site publishes a handful a week; they say guides are drafted with AI tools. Home town removed again (schema homeLocation). Homepage rebuilt (710 guides, newest guides, FAQ schema kept). Three exact duplicate topics now point their canonical at the stronger guide and left the sitemap: induction-vs-gas-hob, fix-your-mortgage-now-or-wait-september-2026, energy-price-cap-1723. Category counts corrected.
- Warning: `tools/build-preview.py --live` overwrites hand edits on articles (author url and sameAs in Article JSON-LD), category hub intros and the about Person schema. Rebuild only index.html, or port those edits into the generator first.
- Still open: repo files (BRIEF.md, docs/, tools/) are public on the live site; www does not redirect to the bare domain; about 527 followed links to about 30 sister sites.

## No hiding, 24 Dec 2026 (R)
- R: articles are written to bring visitors, so the job is to get them shown, not to hide them. For a short time that day 279 articles carried a Google-only noindex (PR 113, 115); all of it was reversed.
- Anything that hides, removes or unlists many pages goes to R first, with the number.
- Next: find the reason per page in Search Console, then improve 10 to 20 pages at a time and compare after two weeks.

## Affiliate next steps
See `docs/AFFILIATE-SETUP.md`: Awin shortlist of 12 checked programmes, profile text, and the Skimlinks steps. The site loads Skimlinks only after cookie consent once `data/affiliate.json` has an ID.

## Traffic, 9 Nov 2026
Search Console 28 days: 29 clicks, 7.44K impressions, average position 51.4, 325 indexed, 153 not indexed (110 discovered, 39 crawled, 2 not found). GA4 12 Oct to 8 Nov: 357 sessions, Bing 170, Yahoo UK 103, DuckDuckGo 43, Google 12.

## Cloudflare cache
Cloudflare caches CSS and JS for 4 hours. The preview asset URLs carry a content hash (`?v=`) for that reason. The live `css/style.css` has no hash, so a change to it can take up to 4 hours to show.

## Nightly improvement (from 5 Dec 2026: n8n)
- The Mac task `emo-nightly-improve` is PAUSED (R said yes, 5 Dec 2026): `docs/IMPROVE-RULES.md` and `tools/improve.py next` tell it to stop. R or Claude should also switch it off in the Claude app on the Mac.
- New: GitHub Action `emo-n8n-improve` (22:30 UTC) runs `tools/n8n_improve.py`, which sends up to 15 of the weakest articles (`data/n8n-improve-queue.json`) to R's n8n workflow "EMO nightly article improve" (Claude Sonnet, daily credit cap). Checks before writing: same links, images and tables, no new figures, body not shorter than 85%, title and description lengths. Never touches dates or sitemap lastmod. Commits straight to main, live in about 5 minutes (repo variable `EMO_N8N_AUTOMERGE` = `false` pushes a branch for review instead, `EMO_N8N_IMPROVE` = `off` to stop runs). Secret `N8N_KEY`.

## Old nightly improvement (9 Nov to 4 Dec 2026)
- R asked: every night at 11 pm improve 10 existing articles (SEO, keywords, gripping and easy to read). No new articles.
- Scheduled task `emo-nightly-improve` on this Mac (Claude app must be open; if it is closed at 11 pm the run starts when it opens).
- Order: `data/improve-queue.json`, rules: `docs/IMPROVE-RULES.md`, log: `docs/IMPROVE-LOG.md`, helper: `tools/improve.py` (queue, next, check, done, status).
- 456 articles, 10 a night, about 46 nights. Articles whose dates have passed go first (36 of them).

## How pages are built now
- `python3 -I tools/build-preview.py --live` rebuilds homepage, 8 categories, every article and the static pages (about, contact, privacy, terms, disclosure). Page text is never touched, each page keeps its own title, description, canonical and social tags.
- Safe to rerun: a new design page is read back through `<!--emo:...-->` markers, an old template page is read the old way. So a new article written in the old template is converted on the next run. Category pages and the search index come from the article files, never edit them by hand.
- The design source is `preview/assets/glass.css` and `glass.js`; live mode copies them to `/assets/emo.css` and `/assets/emo.js`. Every asset URL, including `/js/analytics.js`, carries a content hash so Cloudflare never serves an old copy.
- Structured data (Article and BreadcrumbList, or WebSite) is written into each page. `js/analytics.js` still does cookie consent, GA4, Organization and FAQ schema; its old template DOM patches stay quiet on new pages (they check `data-root` on the html tag).
- Before and after check on 9 Nov: 471 pages, title, description, canonical, og:url, og:image and article word count unchanged; 12,096 links, none broken; all sitemap URLs exist.

## Design work, 6 Nov 2026
- Six docs in `docs/` (SPEC is the index). Design brief: `docs/DESIGN-BRIEF.md`, plan: `docs/PLAN.md`.
- `tools/build-preview.py` rebuilds `/preview/` from the real article and category files. Run `python3 -I tools/build-preview.py` from the repo root after any content change.
- Preview has homepage with search, 8 categories, 5 articles. Other cards link to the live article.
- 9 Nov: colour A navy to indigo is the default, B is the old green, switch in the preview badge. Articles read as a book page in Literata.

## New articles from the cloud (from 9 Nov 2026)
- Routine `trig_01G9cJwhUBfKYaaWwpkwoM87` (claude.ai/code/routines), Sonnet 5.5, repo JAGAT-IT-UK-LTD/site-emo-blog. The prompt is short; the real rules live in `docs/WRITE-RULES.md`, so change the rules there, not in the routine.
- Each run: pick a topic (dated UK money change in the next 2 to 8 weeks, or a buyer decision), research primary sources, copy a recent article of the same category, fill the markers, run the generator, `tools/sync-sitemap-feed.py`, `tools/improve.py check`, log, PR, merge.
- The old Cowork routine "Monthly trending topics" (`trig_01CVoS68gMvgrzDoM2m8hHJ1`) stays off; it was bound to the Windows computer.
- The routine has the account connectors attached by default (Gmail, Drive and others), but its allowed tools do not include them.

## How it deploys
Not the GitHub image pipeline, and nothing is built. Static nginx on uk-vps, box folder `/root/earningmoneyonline`, synced every 5 minutes from a git checkout `/root/emo-uk-repo` (its remote is the old owner URL, which redirects to this repo). Source: `project/project.yaml`. A push to `main` goes live within minutes.

## Money
Off. No checkout, no gateway in the code. Affiliate links only, with an affiliate disclosure page.

## RAM on the box
Not measured.

## Session
The Claude session that owns this repo is named "EarningMoneyOnline (site-emo-blog)" in the app.

## Next steps
1. Design is live on every page (9 Nov). Next design step only if R asks.
2. Nightly improvement runs 10 articles a night (Mac). New articles: cloud routine "EMO article writer (Mon Wed Fri)" `trig_01G9cJwhUBfKYaaWwpkwoM87`, 07:00 UK time, one article per run, rules `docs/WRITE-RULES.md`, log `docs/WRITE-LOG.md`. It opens a PR and merges it itself when every check is green (switch `AUTO_MERGE` in the rules). It runs in the cloud, so it does not need any computer on.
3. Decide whether this site stays on the 5 minute git sync or moves to the image pipeline like the other sites.
4. Two old open PRs (3 and 4, from 3 Sep 2026) are for other projects (DriverJagat, a voice stack) and do not belong in this repo.
5. `www` should 301 to the bare name.

## Owner clicks
- Affiliate accounts and their payouts (owner accounts).
- Yes or no on closing the two stray PRs 3 and 4.

## Rules
Read `CLAUDE.md`, `AI.md` and `README.md` first. Rules source is JAGAT-IT-UK-LTD/ai-memory `CHARTER.md`.

Last updated: 15 Nov 2026, Claude Opus 5.5 (article restart session).
