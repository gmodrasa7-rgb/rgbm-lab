# GitHub Sponsors — Korea / IBK Bank / Tax & Legal Checklist — 2026-09-15

Status: execution checklist for an individual South Korea-based sponsored developer.

## Bottom line
A separate personal IBK demand-deposit account is operationally suitable as a **GitHub Sponsors receipt/ledger account** while the Sponsors profile is in the individual's name. It improves bookkeeping and later compliance, but opening or designating a separate account does **not** itself make the funds tax-free or turn it into a statutory donation account.

An existing low-activity personal IBK account may be reused instead of opening a new account, provided it is still transaction-enabled, is in the same individual's name, can receive the relevant payout type, and is kept operationally separate from ordinary household spending from the designation date forward.

Do not publicly label the bank account as a Korean statutory `기부금품 전용계좌` unless/until the Korean Donation Act route is actually determined to apply and registration is completed. Internally call it `GitHub Sponsors 수취 전용계좌` or `연구 지원`.

## Current account execution status
- An existing personal IBK ordinary-deposit account has been designated in the banking app with the nickname `연구 지원` for this purpose.
- The exact account number is intentionally **not stored in the repository**.
- Historical inactivity by itself is not disqualifying.
- Before submitting it to Stripe/GitHub, verify that it is not transaction-suspended and that both incoming and outgoing domestic transfers work.
- Bank interest/settlement entries appearing in history do not by themselves prove that ordinary transfer restrictions are absent.

## GitHub / Stripe facts
- South Korea is a supported GitHub Sponsors payout region.
- For individual sponsored developers, residence region and bank-account region must match.
- GitHub uses Stripe to process Sponsored Developer payments; for South Korea the Stripe Recipient Agreement route applies rather than a normal standalone Korean Stripe merchant account.
- GitHub requires W-8BEN from non-US individual sponsored developers before the profile can go live.
- GitHub says it does not generally withhold tax from GitHub Sponsors payments; the sponsored developer is responsible for evaluating and paying taxes.
- First developer payment is processed 60 days after the first sponsorship is initiated; later payouts follow the normal monthly schedule.

## IBK suitability
- IBK's official SWIFT/BIC is `IBKOKRSE`.
- A personal demand-deposit account is the simplest first receiving account while GitHub Sponsors is in the individual's personal name.
- An IBK foreign-currency account exists and can be opened in i-ONE Bank, but it should not be used merely because the source amount is USD. GitHub's terms allow local-currency conversion. Use a USD foreign-currency account only if the live Stripe payout flow explicitly supports/requests that settlement type.
- The beneficiary/account-holder name entered in Stripe must match the bank's registered customer name in English exactly.
- If Stripe requires an 11-character BIC, confirm the exact IBK form with IBK rather than guessing.

## Korean income-tax working classification
Do not assume that the word `sponsorship`, `후원`, or `Pure Node` determines tax treatment.

NTS guidance for platform-linked creator support says that money received under names such as `후원금` can still be taxable income. If the activity is continuous and business-related, it can be included in business gross receipts; a truly temporary one-off personal service can instead fall under other income.

For Project Intersection / GitHub Sponsors, recurring open-source research sponsorship tied to an ongoing independent research activity is therefore safer to plan as potentially **business income**, not tax-free gifts.

### Business-registration trigger
If the activity is run continuously/repeatedly as an independent sponsored research activity, prepare for sole-proprietor registration. NTS states business registration should be filed before business starts or within 20 days after business commencement.

Do not choose an industry code by guess. Ask NTS for the closest code based on facts: independent AI-safety research, open-source software/evaluation work, public documentation, recurring sponsorship, no employer.

## VAT
Do not make a blanket claim of VAT-exempt support.

GitHub notes that pure goodwill/general support without a good or service of value is not normally sales-taxable, but Korean VAT treatment depends on Korean law and the actual facts. NTS guidance for creator support shows that business-related supporter receipts can enter taxable-business calculations.

To keep the facts clean:
- no sponsor governance rights;
- no equity/profit share;
- no publication veto;
- no IP ownership transfer;
- no paid private access as a default sponsor benefit;
- no consulting promise attached to a sponsorship tier;
- no claim that PN is a token/security/utility asset.

Request a Korean tax ruling/consultation on whether these receipts are VAT taxable, outside scope as no-consideration support, or subject to another treatment.

## Foreign-currency bookkeeping
Record separately:
1. sponsor transaction/earning date;
2. gross USD amount;
3. GitHub/Stripe/platform fees if any;
4. FX conversion amount/rate;
5. bank settlement date and KRW amount;
6. refund/chargeback if any;
7. research/business expenses paid from the dedicated account.

NTS has ruled for foreign-platform income that foreign-currency gross receipts should be converted using the applicable basic/recalculated exchange rate when the gross revenue becomes fixed. Preserve both GitHub/Stripe payout records and IBK statements.

## Donation Act fork
GitHub Sponsors is **not automatically** a Korean Donation Act donation merely because it is called a sponsorship.

The current Donation Act defines donation around public-interest transfer without consideration. If the sponsorship is truly no-consideration public solicitation for scientific advancement, the Donation Act route may become relevant; science promotion is among eligible public purposes. The current enforcement decree sets KRW 10,000,000 as the registration threshold for covered fundraising.

If this legal characterization applies and intended/public solicitation reaches that scale, registration should be treated as a scale-transition requirement, not something to fix after the fact. The statutory registered-donation route has dedicated-account, ledger, receipt, use and disclosure duties.

Because the same cash flow could instead be classified as business sponsorship income depending on facts, get fact-specific guidance before publicly calling the campaign a statutory donation drive.

## Immediate user actions
1. Keep the designated existing IBK personal ordinary-deposit account as the provisional GitHub Sponsors / research-support receipt account; no need to open another account merely for separation.
2. Run a small domestic transfer **into** the account and a small transfer **out** of it. If either direction fails, resolve any dormant/transaction-stop restriction before entering it in Stripe.
3. In IBK, confirm the exact English account-holder name used for incoming international remittance and save it exactly.
4. Confirm IBK SWIFT/BIC shown by IBK for the account; official IBK code is `IBKOKRSE`.
5. Enter beneficiary name + SWIFT/BIC + account number in Stripe; do not submit a different bank's BIC.
6. Finish Stripe identity/bank verification.
7. Complete W-8BEN inside GitHub/Stripe. Do not share TIN/resident-registration/bank numbers in public chat or repository.
8. Enable GitHub 2FA, complete Sponsors profile and tiers, then Request approval.
9. Keep sponsor benefits non-controlling and non-commercial until Korean VAT classification is settled.
10. Start a ledger from the first sponsorship even though first bank payout is delayed by the 60-day probation.
11. Submit a fact-specific NTS inquiry covering: business-vs-other-income classification, business-registration timing and industry code, VAT treatment, and foreign-currency revenue recognition.
12. Separately ask the relevant Gyeonggi-do/administrative authority whether this exact GitHub Sponsors structure is outside the Donation Act as business sponsorship income or, if treated as public donation solicitation, what registration path applies at KRW 10M+.
13. If continuous sponsored research is confirmed as business activity, register a sole proprietorship within the required timing and then decide whether to keep the personal receipt account or move payouts to an IBK business account.

## Do not do
- do not mix family/personal spending directly into the receipt account before recording transfers;
- do not promise Korean tax deductions to sponsors;
- do not label PN as a crypto/token/security/claim on future value;
- do not use a fake foreign address/company;
- do not hide gross sponsorship revenue because net bank receipts are smaller after fees/FX;
- do not assume a separate bank account alone satisfies Korean Donation Act registration.
