# Online store: Phase 1 design

29 December 2026. Status: waiting for owner approval. Nothing has been bought, opened or published.

Labels: **[S]** read on the source page, **[2]** second-hand (search summary or blog), **[E]** my estimate.
Yen figures use ¥162.7 to the dollar, the 28 December close [2].

## Recommendation

Sell original embroidered caps for people who are both outdoor and tech/maker types. Run it on Shopify Basic, with Printful making caps to order in Japan and shipping them straight to customers.

- Customer pays ¥5,480 (¥4,980 + ¥500 shipping). You keep about ¥1,570 to ¥2,010 per order before fixed costs.
- Fixed costs are about ¥9,100 a month [E], so break-even is 6 orders a month before advertising.
- At 20 orders a month, profit is about ¥22,000 before tax and advertising. This is a small side business, not an income.
- The main risk is demand. Paid ads probably won't pay for themselves, so designs and free reach must do the work.

## 1. Niche comparison

| | A. Embroidered caps, outdoor x maker | B. Keyboard desk mats | C. Dry T-shirts for runners |
|---|---|---|---|
| Demand | Outdoor market ¥506.5bn in FY2025, up 8.1%, partly from outdoor clothing worn daily [S1]. About 4.7m hikers [2] | Keen but small: Tokyo's keyboard market sold 1,000 tickets in 2024 and offered 2,000 in 2025 [S2] | 7.58m runners in 2024, down from 10.55m in 2020 [2] |
| Cost to you per order | ¥3,110 to ¥3,550 (made in Japan, tax included) [S3, S4] | About ¥5,900 for a large mat, before import tax [S3, S4] | ¥2,345 [S5] |
| Contribution margin | 29 to 37% | Negative at a ¥5,500 price | 41% at ¥4,480 |
| Competition [E] | High for generic caps, lower for the crossover | High: many cheap imports | Very high: sports brands, club shirts |
| Automation | Full: orders and tracking sync | Full, but not made in Japan | Poor: each order placed by hand [S6] |
| Verdict | **Recommended** | Rejected on cost | Rejected on your time |

No source measures demand for the crossover itself. That is the main thing the first 60 days must test.

Supplier check: the オリジナルプリント.jp Shopify app is no longer offered [S7]. Printio's app (made in Japan) has 0 reviews [S8], so I'd keep it as a possible backup, not the main supplier.

## 2. Unit economics

One item, tax-inclusive, delivered in Japan. Supplier costs include the 10% consumption tax Printful adds to orders made and delivered in Japan [2].

| | Fitted cap (Newhattan 1400) | Bucket hat (Newhattan 1500) | Dad hat (Yupoong 6245CM) |
|---|---:|---:|---:|
| Customer pays | ¥5,480 | ¥5,480 | ¥5,480 |
| Item with embroidery [S3] | -¥2,237 | -¥2,550 | -¥2,674 |
| Supplier shipping, $4.89 [S4] | -¥875 | -¥875 | -¥875 |
| Card fee, 3.55% [S9] | -¥195 | -¥195 | -¥195 |
| Reserve for refunds and reprints, 3% [E] | -¥164 | -¥164 | -¥164 |
| **Contribution** | **¥2,009 (36.7%)** | **¥1,696 (30.9%)** | **¥1,572 (28.7%)** |
| If the dollar reaches ¥180 | 30.6% | 24.3% | 21.8% |

**Minimum margin.** I propose a hard floor of 25% contribution. A product below it is hidden until repriced. The dad hat reaches the floor at about ¥172 to the dollar, so the yen is a real risk.

**Monthly fixed costs**

| Item | Cost |
|---|---:|
| Shopify Basic, ¥4,850 billed monthly [S9], plus 10% tax [E] | ¥5,335 |
| Virtual office with mail forwarding [S10] | ¥1,650 |
| Business phone number (DMM Co.Tel, yearly contract) [2] | ¥1,408 |
| Domain, and AI usage capped at ¥500 [E] | ¥700 |
| **Total (cap: ¥10,000)** | **¥9,093** |

**Break-even** (using the lowest-margin product, no ads)

- Monthly: ¥9,093 / ¥1,572 = 6 orders.
- Traffic: about 600 visits a month if 1% of visitors buy [E].
- Recovering the full ¥150,000 startup budget: about 96 more orders.
- Ads: at 1% conversion, you lose money above about ¥15 per click.

**Startup budget (¥150,000)** [E]: legal and tax review ¥40,000; samples ¥20,000; embroidery setup for 10 designs ¥7,000; ad tests ¥25,000; cash float ¥40,000; unallocated ¥18,000. The float matters because Printful charges you before Shopify pays you.

## 3. Stack

| Need | Choice | Why |
|---|---|---|
| Store, checkout, order emails | Shopify Basic | Japanese and English, hosted checkout, test orders |
| Production, shipping, tracking | Printful | Caps in stock in its Japan region [S3]; it states 3 to 10 business days for domestic delivery [S11]; 4.8 stars from 4,138 reviews [S7] |
| Translation | Shopify Translate & Adapt | Free [2]; you approve the Japanese and English text |
| Daily jobs and logs | One small hosted worker with a database | The only custom code |
| Language tasks | Claude API, with a spending limit | Drafts and sorting only; never decides money, stock or order status |
| Mailing list | Shopify's built-in email | Only people who opted in |

**Cheaper alternative: BASE.** Printful also connects to BASE, which charges no monthly fee but 6.6% + ¥40 per order [S12]. BASE is cheaper below about 26 orders a month. I still prefer Shopify for the bilingual store, order testing and automation. If keeping losses small matters most, choose BASE and accept a more manual, mainly Japanese store; I'd need to check its English and testing support first.

**Known gap:** Shopify Payments in Japan covers cards, Apple Pay, Google Pay and Shop Pay. Convenience-store payment and PayPay are not on its list [S13]. Adding them needs another provider and a further 2% Shopify fee [S9]. I'd launch without them.

## 4. Order flow

```mermaid
flowchart TD
  A[Design draft] --> B{Rule check: margin at least 25%, made in Japan, no trademark hit}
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

**Refund limit.** A single cap costs ¥5,480, so your ¥5,000 limit means you approve every full refund. That is fine at launch. Raising it to ¥6,000 later would save time.

**Pause switch.** One setting that every job checks before acting. While it is on, no messages, price changes, refunds or supplier orders go out. New orders are still accepted and held. A second setting can close checkout.

**Safe repeats.** Every job records a unique key before acting, so a repeated webhook or re-run cannot send, refund or order twice.

## 5. Legal checklist

This is a list to verify, not legal advice. **PRO** means confirm with a professional before launch.

| Topic | What it requires | Who |
|---|---|---|
| Seller notice (特定商取引法) | Price, shipping, payment timing and methods, delivery time, returns, and your **registered legal name**, address and phone. A shop name alone is not allowed [S14, S15] | **PRO** |
| Virtual office | The Consumer Affairs Agency accepts one if the operator agrees to act as your contact point, holds your real address and phone number, and can reliably reach you [S15]. GMO's ¥660 plan accepts no mail, so I priced the ¥1,650 plan [S10]. Get the operator's agreement in writing | You, **PRO** |
| Final checkout screen | Quantity, total with shipping, payment and delivery timing, and cancellation terms must be shown [S14] | Me, **PRO** |
| Prepaid orders | If delivery takes longer than about a week after payment, a notice must confirm acceptance, seller details, amount, date, items and delivery time [S14]. Made-to-order caps can take longer, so every confirmation email will include this | Me, **PRO** |
| Returns | If no policy is shown, buyers can return within 8 days at their own shipping cost [S14]. Proposed policy: no change-of-mind returns, free reprint or refund for defects | You approve |
| Marketing email | Opt-in only; keep consent records for 3 years after the last email [S14] | Me |
| Coming changes | A September 2026 government panel report proposes stricter rules on checkout screens and manipulative design [S16]. Not yet law | Me, recheck quarterly |
| Consumption tax | Sellers under ¥10m in taxable sales are generally exempt unless registered for invoices; relief for registered sole proprietors changes from 2027 [2]. Your other business income counts too | **PRO** (tax accountant) |
| Income tax | Business registration, blue-form filing, bookkeeping | **PRO** (tax accountant) |
| Privacy (個人情報保護法) | State the purpose of use, and disclose that data goes to Shopify, Printful and an AI provider, some of it overseas | **PRO** |
| Product labels (家庭用品品質表示法) | Fiber content and labeler details may apply to caps. I couldn't confirm whether you or the maker is responsible | **PRO**, or ask the agency |
| Advertising claims (景品表示法) | No unproven claims such as "UV-blocking" or "waterproof"; no invented reviews or fake "was" prices | Me |
| Trademarks and copyright | Check every design; no brand, race, park or software logos | Me first, **PRO** if unclear |

## 6. Your time

| Period | Expected time per week [E] |
|---|---|
| First 30 days | 1 to 2 hours: you approve all messages and spending |
| After that | 30 to 50 minutes: weekly report, exceptions, design picks |

The first month will probably exceed your one-hour target because of your own approval rule. Two ways to reduce that:

- Approve fixed templates (order received, shipped) once, and they then send automatically. AI-written messages still need approval each time.
- Release supplier orders in one daily batch.

## 7. Not yet confirmed

- That Printful makes these caps in Japan. Its catalog lists them as in stock for the Japan region, which strongly suggests it. A sample order will prove it.
- Embroidery quality and real delivery time. Order samples before launch.
- Whether Shopify's listed price excludes tax (I assumed it does).
- That GMO's virtual office meets the written-agreement condition.
- Whether customers will pay ¥5,480. I found no reliable price data for this crossover.

## Sources

- S1 Yano Research: https://www.yano.co.jp/press-release/show/press_id/4259
- S2 ITmedia: https://www.itmedia.co.jp/news/article/2503/31/1250331091/
- S3 Printful public catalog: https://api.printful.com/products (items 206, 557, 560, 583)
- S4 Printful shipping: https://www.printful.com/jp/shipping
- S5 オリジナルプリント.jp dry T-shirt (¥605 + ¥1,540 print + ¥200 shipping): https://originalprint.jp/tshirts/GLIMMER%20ドライTシャツ and https://originalprint.jp/store.php/page/date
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

Second-hand [2]:

- Exchange rate: https://fx.minkabu.jp/news/388269
- Hikers: https://www.yamareco.com/modules/diary/252842-detail-381282
- Runners: https://www.ssf.or.jp/thinktank/sports_life/data/jogging_running.html
- Printful Japan tax: https://help.printful.com/hc/en-us/articles/4405697886748-Why-am-I-charged-tax-for-orders-fulfilled-in-Japan
- DMM Co.Tel: https://businessnetwork.jp/article/37160/
- Translate & Adapt: https://apps.shopify.com/translate-and-adapt?locale=ja
- Consumption tax relief: https://www.nta.go.jp/taxes/shiraberu/zeimokubetsu/shohi/keigenzeiritsu/invoice_2tokurei.htm
