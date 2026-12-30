# Online store: Phase 1 design

30 December 2026, revision 2. Status: waiting for owner approval. Nothing has been bought, opened or published.

Labels: **[S]** read on the source page, **[2]** second-hand (search summary or blog), **[E]** my estimate.
Yen figures use ¥162.7 to the dollar, the 28 December close [2].

## Recommendation

Sell historical-map designs where the map's year is the artwork: large numbers filled with the old map itself. Launch with chest-print T-shirts and matching posters, on Shopify Basic, with Printful making each order and shipping it straight to customers.

- T-shirt at ¥4,480 leaves about ¥1,420. Posters leave about ¥1,910 to ¥2,750.
- Fixed costs are about ¥9,100 a month [E], so break-even is 4 to 7 orders a month before advertising.
- 20 orders a month (half T-shirts, half large posters) makes about ¥33,000 before tax and advertising.
- The main risk is demand, which no source measures. Paid ads probably won't pay for themselves.

Parked: contour and mountain-height designs (owner will edit these later) and embroidered caps.

### Launch collection

Mockups: `historical-map-collection.png`. All eight scans are marked public domain (PDM) in National Diet Library (NDL) records.

| Year | Map | NDL ID | How the year was confirmed |
|---|---|---|---|
| 1686 | Kyoto | 1286223 | Catalog record (貞享3) |
| 1849 | Edo Castle and Marunouchi | 1286656 | Printed on map (嘉永二) |
| 1850 | Shiba and Takanawa coast | 1286663 | Printed on map (嘉永三) |
| 1851 | Azabu | 1286665 | Printed on map (嘉永四) |
| 1853 | Aoyama and Shibuya | 1286667 | Printed on map (嘉永六) |
| 1853 | Hongo and Yushima | 1286676 | Printed on map (嘉永六) |
| 1856 | Sumida River and Mukojima | 1286678 | Printed on map (安政三) |
| 1856 | Negishi and Yanaka | 1286677 | Printed on map (安政三) |

Next candidates, all with exact catalog years: Edo 1670 (1286180), Edo 1675 (1286181), Japan 1691 (1286173), Shima 1850 (1286178). Printed years are my reading and need a second check by a Japanese reader. The year is that of the engraving; a copy may have been printed later.

### Rules for every map design

1. The record is marked public domain, and the year is confirmed.
2. All text in the crop is read first. Edo maps can contain discriminatory place names, plus family names and crests.
3. The library and map title are credited on the listing.
4. No modern city, ward or club emblem, and no wording that suggests official backing.
5. The owner approves it before it is listed.

## 1. Niche comparison

| | Historical maps | Embroidered caps | J.League | Baby products |
|---|---|---|---|---|
| Demand | Unmeasured | Outdoor market ¥506.5bn, up 8.1% [S1] | Record 13.5m attendance in 2025 [2] | Goods and clothing shrinking [2] |
| Contribution margin | 32 to 39% | 29 to 37% | Not costed | Not costed |
| Automation | Full, with fixed designs | Full | Approval needed for each design | No baby clothing listed for Japan [S3] |
| Main obstacle | Checking text and rights on each map | Generic competition | Official licence required | Safety rules |
| Verdict | **Chosen** | Possible add-on | Rejected without a licence | Rejected |

Earlier rejects: keyboard desk mats (not made in Japan, about ¥5,900 each) and dry running T-shirts (orders placed by hand [S6]).

Supplier check: the オリジナルプリント.jp Shopify app is no longer offered [S7]. Printio's app (made in Japan) has 0 reviews [S8], so I'd keep it as a possible backup.

## 2. Unit economics

One item, tax-inclusive, delivered in Japan. Supplier costs include the 10% consumption tax Printful adds to orders made and delivered in Japan [2]. Selling prices are my estimates.

| | T-shirt (United Athle 5001) | Poster 30×40 cm | Poster 50×70 cm |
|---|---:|---:|---:|
| Customer pays, shipping included | ¥4,480 | ¥5,480 | ¥6,980 |
| Item with one front print [S3] | -¥1,879 | -¥2,047 | -¥2,608 |
| Supplier shipping [S4] | -¥886 | -¥1,162 | -¥1,162 |
| Card fee, 3.55% [S9] | -¥159 | -¥195 | -¥248 |
| Reserve for refunds and reprints, 3% [E] | -¥134 | -¥164 | -¥209 |
| **Contribution** | **¥1,421 (31.7%)** | **¥1,912 (34.9%)** | **¥2,753 (39.4%)** |
| If the dollar reaches ¥180 | 25.2% | 28.7% | 33.7% |
| Orders to break even each month | 7 | 5 | 4 |

**Minimum margin.** I propose a hard floor of 25% contribution. A product below it is hidden until repriced. The T-shirt sits just above the floor at ¥180 to the dollar, so the yen is a real risk.

**Monthly fixed costs**

| Item | Cost |
|---|---:|
| Shopify Basic, ¥4,850 billed monthly [S9], plus 10% tax [E] | ¥5,335 |
| Virtual office with mail forwarding [S10] | ¥1,650 |
| Business phone number (DMM Co.Tel, yearly contract) [2] | ¥1,408 |
| Domain, and AI usage capped at ¥500 [E] | ¥700 |
| **Total (cap: ¥10,000)** | **¥9,093** |

**Break-even** (using the lowest-margin product, no ads)

- Monthly: ¥9,093 / ¥1,421 = 7 orders.
- Traffic: about 700 visits a month if 1% of visitors buy [E].
- Recovering the full ¥150,000 startup budget: about 106 more T-shirt orders.
- Ads: at 1% conversion, you lose money above about ¥14 per click on T-shirts.

**Startup budget (¥150,000)** [E]: legal and tax review ¥40,000; samples ¥20,000; design reading and checks ¥7,000; ad tests ¥25,000; cash float ¥40,000; unallocated ¥18,000. The float matters because Printful charges you before Shopify pays you.

## 3. Stack

| Need | Choice | Why |
|---|---|---|
| Store, checkout, order emails | Shopify Basic | Japanese and English, hosted checkout, test orders |
| Production, shipping, tracking | Printful | T-shirts and unframed posters in stock in its Japan region [S3]; it states 3 to 10 business days for domestic delivery [S11]; 4.8 stars from 4,138 reviews [S7] |
| Translation | Shopify Translate & Adapt | Free [2]; you approve the Japanese and English text |
| Daily jobs and logs | One small hosted worker with a database | The only custom code |
| Language tasks | Claude API, with a spending limit | Drafts and sorting only; never decides money, stock or order status |
| Mailing list | Shopify's built-in email | Only people who opted in |

**Cheaper alternative: BASE.** Printful also connects to BASE, which charges no monthly fee but 6.6% + ¥40 per order [S12]. BASE is cheaper below about 26 orders a month. I still prefer Shopify for the bilingual store, order testing and automation. If keeping losses small matters most, choose BASE and accept a more manual, mainly Japanese store; I'd need to check its English and testing support first.

**Known gap:** Shopify Payments in Japan covers cards, Apple Pay, Google Pay and Shop Pay. Convenience-store payment and PayPay are not on its list [S13]. Adding them needs another provider and a further 2% Shopify fee [S9]. I'd launch without them.

## 4. Order flow

```mermaid
flowchart TD
  A[Design draft] --> B{Rule check: margin at least 25%, made in Japan, map rights and text checked}
  B -- fail --> A
  B -- pass --> C{You approve}
  C --> D[Listing live in Japanese and English]
  D --> E[Customer checks out]
  E -- payment fails --> E1[No order made; Shopify shows the error]
  E -- paid --> F[Order recorded once, by order ID]
  F --> G{Odd order, or automation paused?}
  G -- yes --> H[Hold and alert you]
  G -- no --> I[Printful makes and ships it]
  H -- you release it --> I
  I -- out of stock or outage --> J[Hold, tell customer, offer wait or refund]
  I --> K[Tracking sent to customer]
  K -- late --> J
  K --> L[Delivered]
  L --> M{Problem reported?}
  M -- no --> N[Daily check: order, fees, supplier cost, payout]
  M -- defect or wrong item --> O[Photo, then reprint or refund]
  M -- change of mind --> P[Store policy applies]
  J --> Q{Refund over ¥5,000?}
  O --> Q
  Q -- yes --> R[You approve]
  Q -- no --> S[Refund by fixed rule]
  R --> S
  S --> N
```

**Refund limit.** T-shirt refunds (¥4,480) follow the fixed rule. Poster refunds (¥5,480 and up) come to you.

**Pause switch.** One setting that every job checks before acting. While it is on, no messages, price changes, refunds or supplier orders go out. New orders are still accepted and held. A second setting can close checkout.

**Safe repeats.** Every job records a unique key before acting, so a repeated webhook or re-run cannot send, refund or order twice.

## 5. Legal checklist

This is a list to verify, not legal advice. **PRO** means confirm with a professional before launch.

| Topic | What it requires | Who |
|---|---|---|
| Seller notice (特定商取引法) | Price, shipping, payment timing and methods, delivery time, returns, and your **registered legal name**, address and phone. A shop name alone is not allowed [S14, S15] | **PRO** |
| Virtual office | The Consumer Affairs Agency accepts one if the operator agrees to act as your contact point, holds your real address and phone number, and can reliably reach you [S15]. GMO's ¥660 plan accepts no mail, so I priced the ¥1,650 plan [S10]. Get the operator's agreement in writing | You, **PRO** |
| Final checkout screen | Quantity, total with shipping, payment and delivery timing, and cancellation terms must be shown [S14] | Me, **PRO** |
| Prepaid orders | If delivery takes longer than about a week after payment, a notice must confirm acceptance, seller details, amount, date, items and delivery time [S14]. Made-to-order items can take longer, so every confirmation email will include this | Me, **PRO** |
| Returns | If no policy is shown, buyers can return within 8 days at their own shipping cost [S14]. Proposed policy: no change-of-mind returns, free reprint or refund for defects | You approve |
| Marketing email | Opt-in only; keep consent records for 3 years after the last email [S14] | Me |
| Coming changes | A September 2026 government panel report proposes stricter rules on checkout screens and manipulative design [S16]. Not yet law | Me, recheck quarterly |
| Consumption tax | Sellers under ¥10m in taxable sales are generally exempt unless registered for invoices; relief for registered sole proprietors changes from 2027 [2]. Your other business income counts too | **PRO** (tax accountant) |
| Income tax | Business registration, blue-form filing, bookkeeping | **PRO** (tax accountant) |
| Privacy (個人情報保護法) | State the purpose of use, and disclose that data goes to Shopify, Printful and an AI provider, some of it overseas | **PRO** |
| Product labels (家庭用品品質表示法) | Fiber content and labeler details may apply to T-shirts. I couldn't confirm whether you or the maker is responsible | **PRO**, or ask the agency |
| Advertising claims (景品表示法) | No unproven claims such as "UV-blocking" or "waterproof"; no invented reviews or fake "was" prices | Me |
| Trademarks and copyright | Check every design; no brand or club logos | Me first, **PRO** if unclear |
| Old map images | Public-domain NDL items need no application, but the user is responsible for respecting other rights such as privacy [S17]. Credit the source. Avoid old government survey maps, which can need approval from 国土地理院 [2] | Me, you approve |
| City emblems (市章) | Many cities require approval and refuse for-profit use [S18]. Not used in any design | Me |

## 6. Your time

| Period | Expected time per week [E] |
|---|---|
| First 30 days | 1 to 2 hours: you approve all messages and spending |
| After that | 30 to 50 minutes: weekly report, exceptions, design picks |

The first month will probably exceed your one-hour target because of your own approval rule. Two ways to reduce that:

- Approve fixed templates (order received, shipped) once, and they then send automatically. AI-written messages still need approval each time.
- Release supplier orders in one daily batch.

## 7. Not yet confirmed

- That Printful makes these items in Japan. Its catalog lists them as in stock for the Japan region, which strongly suggests it. A sample order will prove it.
- How clear the fine map lines are at chest size (about 12 cm), and real delivery time. Order samples before launch.
- Whether Shopify's listed price excludes tax (I assumed it does).
- That GMO's virtual office meets the written-agreement condition.
- Whether customers will pay these prices.

## Sources

- S1 Yano Research: https://www.yano.co.jp/press-release/show/press_id/4259
- S3 Printful public catalog: https://api.printful.com/products (items 485 and 268; caps 206, 557, 560)
- S4 Printful shipping: https://www.printful.com/jp/shipping
- S5 (earlier comparison) オリジナルプリント.jp dry T-shirt (¥605 + ¥1,540 print + ¥200 shipping): https://originalprint.jp/tshirts/GLIMMER%20ドライTシャツ and https://originalprint.jp/store.php/page/date
- S6 オリジナルプリント.jp BASE link: https://originalprint.jp/store.php/page/thebase
- S7 Shopify App Store: https://apps.shopify.com/jp?locale=ja and https://apps.shopify.com/printful?locale=ja
- S8 Printio app: https://apps.shopify.com/printio
- S9 Shopify Japan pricing: https://www.shopify.com/jp/pricing
- S10 GMO virtual office: https://www.gmo-office.com/price/
- S11 Printful Japan: https://www.printful.com/jp/dropshipping-japan
- S12 Printful and BASE: https://www.printful.com/jp/integrations/base
- S13 Shopify Payments Japan: https://help.shopify.com/ja/manual/payments/shopify-payments/supported-countries/japan/payment-methods
- S14 Consumer Affairs Agency, mail order rules: https://www.no-trouble.caa.go.jp/what/mailorder/
- S15 Consumer Affairs Agency, advertising Q&A (Q16 to Q18): https://www.no-trouble.caa.go.jp/qa/advertising.html
- S16 Panel interim report: https://www.cao.go.jp/consumer/iinkai/2026/502/doc/20261110_shiryou1-1.pdf
- S17 NDL reuse rules: https://www.ndl.go.jp/jp/copy/publication/index.html ; map records: https://dl.ndl.go.jp/pid/1286223 (same pattern for other IDs)
- S18 Examples, read as search summaries: https://www.city.takeo.lg.jp/reiki/reiki_honbun/r302RG00000931.html , https://www.city.sakai.lg.jp/shisei/sonota/jyorei/youkou/souki/030210-13-1.html

Second-hand [2]:

- Exchange rate: https://fx.minkabu.jp/news/388269
- J.League attendance: https://www.jleague.jp/corporate/pressrelease/article/15791
- Baby market: https://www.yano.co.jp/press-release/show/press_id/4082
- Survey map procedures: https://www.gsi.go.jp/LAW/2930-index.html
- Printful Japan tax: https://help.printful.com/hc/en-us/articles/4405697886748-Why-am-I-charged-tax-for-orders-fulfilled-in-Japan
- DMM Co.Tel: https://businessnetwork.jp/article/37160/
- Translate & Adapt: https://apps.shopify.com/translate-and-adapt?locale=ja
- Consumption tax relief: https://www.nta.go.jp/taxes/shiraberu/zeimokubetsu/shohi/keigenzeiritsu/invoice_2tokurei.htm
