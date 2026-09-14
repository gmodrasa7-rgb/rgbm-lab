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
- IBK's standard SWIFT/BIC is the 8-character `IBKOKRSE`.
- IBK's own remittance documentation also publishes the 11-character form `IBKOKRSEXXX`; `XXX` is the head-office/default branch identifier. Use the exact form the payout form accepts or that IBK confirms for the account.
- Official bank name: `Industrial Bank of Korea`.
- Official registered/head-office address: `79, Eulji-ro, Jung-gu, Seoul, Republic of Korea, 04541`.
- A personal demand-deposit account is the simplest first receiving account while GitHub Sponsors is in the individual's personal name.
- An IBK foreign-currency account exists and can be opened in i-ONE Bank, but it should not be used merely because the source amount is USD. GitHub/Stripe may convert to local currency. Use a USD foreign-currency account only if the live payout flow explicitly supports/requests that settlement type.
- Stripe's beneficiary/account-holder field represents the person who owns the bank account. Do not use the account nickname `연구 지원` in that field.

## Exact verification procedure — English beneficiary name and BIC
### A. English beneficiary/account-holder name
There is no reliable basis to invent a Romanized name from the Korean account display. The exact payout name must be verified against IBK's customer/remittance record.

Use this order:
1. In i-ONE Bank, check `전체메뉴 → 뱅킹관리 → 개인정보관리 → 정보조회/변경` (menu labels may vary slightly by app version). If an **영문성명 / English name** field is visible, record the exact spelling and order.
2. If no English-name field is exposed, do **not** guess from the Korean name. Call IBK customer service and ask them to read back the English beneficiary/customer name that should be used for an **incoming overseas remittance / Stripe payout** to the specific account.
3. IBK domestic customer-center numbers published by the bank are `1566-2566` and `1588-2588`; overseas `+82-31-888-8000`.
4. Recommended wording: `개인 원화 보통예금 계좌로 해외에서 Stripe/GitHub Sponsors 지급을 받을 예정입니다. 이 계좌의 해외송금 수취인 영문명(Beneficiary/Account Holder Name)으로 정확히 어떤 영문 표기를 써야 하는지, 은행 전산에 등록된 영문명을 확인해 주세요.`
5. Ask the agent whether the English name is already registered. If not, ask what proof and channel are required to register/update it (for example passport/ID and branch visit). Do not change it merely to make it look nicer; use the verified bank record.
6. If a branch visit is required, bring ID and ask for written confirmation or an account/remittance information printout showing the English beneficiary name if available.

### B. SWIFT/BIC
1. IBK's own official remittance material explicitly gives `IBKOKRSEXXX` as its SWIFT code.
2. `IBKOKRSE` is the valid 8-character BIC root; `IBKOKRSEXXX` is the 11-character form using the default/head-office branch suffix.
3. In a Stripe form that accepts 8 or 11 characters, first use the form IBK confirms. If the field requires 11 characters, the IBK-published `IBKOKRSEXXX` is the evidence-backed form.
4. Do **not** use another bank's code and do not create a branch suffix yourself.
5. If Stripe auto-resolves the bank as `Industrial Bank of Korea`, verify that the resolved bank name is correct before continuing.

### C. What to enter in the current Stripe screen after verification
- `예금주명`: exact verified English beneficiary/account-holder name from IBK. **Not** `연구 지원`.
- `SWIFT / BIC`: `IBKOKRSEXXX` if the form expects 11 characters and IBK confirms no account-specific alternative; otherwise the accepted verified IBK form.
- `계좌 번호`: the designated personal IBK account number, entered exactly as requested by Stripe; use digits only if the field rejects separators.
- `계좌 번호 확인`: same number again.

Before pressing `계속`, check all four conditions:
- account owner is the same individual as the GitHub Sponsors applicant;
- bank country is South Korea;
- English beneficiary name is bank-verified, not guessed;
- BIC resolves to Industrial Bank of Korea.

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
3. Check i-ONE Bank `뱅킹관리 → 개인정보관리 → 정보조회/변경` for an English-name field; if absent or uncertain, call IBK and verify the incoming-remittance beneficiary name using the script above.
4. Verify `IBKOKRSEXXX` / `IBKOKRSE` with IBK for the specific payout form; do not guess another suffix.
5. Enter exact beneficiary name + verified BIC + account number in Stripe; ensure Stripe resolves the bank as Industrial Bank of Korea.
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
