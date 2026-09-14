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
- The IBK customer-information screen currently shows the English-name field as the short value `LEP`.
- Fresh IBK i-ONE bot guidance confirms that changing/newly registering the **bank customer-information English name requires the account holder to visit a nearby IBK branch in person with ID**; phone/internet/smart banking cannot perform this change.
- Fresh IBK i-ONE bot guidance also states for incoming international remittance:
  - Bank name: `Industrial Bank of Korea`;
  - SWIFT/BIC: `IBKOKRSE` and `IBKOKRSEXXX` if 11 characters are requested;
  - bank address: `79 EULJI-RO, JUNG-GU, SEOUL, SOUTH KOREA`;
  - KRW or foreign-currency IBK account may receive remittance;
  - the beneficiary English name must correspond to the account holder/recipient name.
- Therefore **do not submit the Stripe bank details with `LEP` merely because that short value appears in the app**. Resolve the bank English-name record first.
- Before submitting the account to Stripe/GitHub, verify that it is not transaction-suspended and that both incoming and outgoing domestic transfers work.

## GitHub / Stripe facts
- South Korea is a supported GitHub Sponsors payout region.
- For individual sponsored developers, residence region and bank-account region must match.
- GitHub uses Stripe to process Sponsored Developer payments; for South Korea the Stripe Recipient Agreement route applies rather than a normal standalone Korean Stripe merchant account.
- GitHub requires W-8BEN from non-US individual sponsored developers before the profile can go live.
- GitHub warns that identity information such as name/date of birth is difficult to update after Stripe Connect submission, so the English-name correction should happen **before** final bank/KYC submission.
- GitHub says it does not generally withhold all local tax obligations for the developer; the sponsored developer remains responsible for evaluating and paying applicable taxes.
- First developer payment is processed 60 days after the first sponsorship is initiated; later payouts follow the normal monthly schedule.

## IBK suitability
- IBK's official SWIFT/BIC is `IBKOKRSE`; IBK's own overseas-remittance guide and i-ONE bot give the 11-character form `IBKOKRSEXXX`.
- A personal demand-deposit account is the simplest first receiving account while GitHub Sponsors is in the individual's personal name.
- An IBK foreign-currency account exists and can be opened in i-ONE Bank, but it should not be used merely because the source amount is USD. GitHub's terms allow local-currency conversion. Use a USD foreign-currency account only if the live Stripe payout flow explicitly supports/requests that settlement type.
- The beneficiary/account-holder name entered in Stripe must match the bank's accepted English customer/account-holder name for that account.
- The banking-app nickname (`연구 지원`) is only an internal label and must never be entered as the Stripe beneficiary name.
- IBK internet banking exposes `받은송금조회` and `타발(해외로부터) 송금 자동입금서비스 신청/해지`. These can be useful after payout setup, but do not enable them blindly: first ask IBK whether Stripe/GitHub Sponsors settlements arrive through a route to which that service applies.

## Branch visit — exact task
Bring a valid ID. A passport is recommended if available because it gives an authoritative Romanized spelling for overseas KYC/remittance.

Tell the teller, in substance:

> I will receive overseas payouts to this personal IBK account through Stripe for GitHub Sponsors. My IBK customer-information English name currently appears as `LEP`. Please change/register the bank customer English name used for international remittance to my full legal Romanized name as shown on my passport/accepted ID, and confirm the exact Beneficiary/Account Holder Name I should enter in Stripe. Please also confirm that this account can receive an incoming international payout using SWIFT/BIC `IBKOKRSEXXX`.

Before leaving, verify:
1. exact English spelling and name order recorded by IBK;
2. that the same spelling is valid as `Beneficiary / Account Holder Name` for incoming remittance;
3. SWIFT/BIC to use (`IBKOKRSEXXX` for an 11-character field);
4. whether any additional branch/automatic-credit setting is required for this account;
5. whether the bank expects any remittance-purpose explanation when the first Stripe/GitHub Sponsors payout arrives.

Do not guess the name order. Use the final spelling/order IBK records after checking the identity document.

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

Preserve both GitHub/Stripe payout records and IBK statements.

## Donation Act fork
GitHub Sponsors is **not automatically** a Korean Donation Act donation merely because it is called a sponsorship.

If the sponsorship is truly no-consideration public solicitation for scientific advancement, the Donation Act route may become relevant. If that characterization applies at scale, registration/compliance should be treated as a scale-transition requirement, not something to fix after the fact.

Because the same cash flow could instead be classified as business sponsorship income depending on facts, get fact-specific guidance before publicly calling the campaign a statutory donation drive.

## Immediate user actions
1. Keep the designated existing IBK personal ordinary-deposit account as the provisional GitHub Sponsors / research-support receipt account.
2. Run a small domestic transfer into and out of the account if not already confirmed.
3. **Pause the Stripe bank-detail submission at the current screen. Do not enter `LEP` as the beneficiary name.**
4. Visit a nearby IBK branch in person with ID; passport recommended if available.
5. Change/register the IBK customer English name to the full legal Romanized identity spelling accepted by the bank and obtain the exact Beneficiary/Account Holder Name spelling/order.
6. Confirm `IBKOKRSEXXX`, incoming-remittance capability, and whether any automatic-credit or remittance-purpose step is needed.
7. Return to Stripe and enter the exact IBK-confirmed beneficiary name + `IBKOKRSEXXX` + the designated account number.
8. Finish Stripe identity/bank verification only after the name is corrected.
9. Complete W-8BEN inside GitHub/Stripe. Do not share TIN/resident-registration/bank numbers in public chat or repository.
10. Enable GitHub 2FA, complete Sponsors profile and tiers, then Request approval.
11. Keep sponsor benefits non-controlling and non-commercial until Korean VAT classification is settled.
12. Start a ledger from the first sponsorship even though first bank payout is delayed by the 60-day probation.
13. Submit fact-specific NTS/administrative inquiries for Korean income-tax, VAT, business-registration, and donation-solicitation classification as the campaign moves toward launch/scale.

## Do not do
- do not mix family/personal spending directly into the receipt account before recording transfers;
- do not promise Korean tax deductions to sponsors;
- do not label PN as a crypto/token/security/claim on future value;
- do not use a fake foreign address/company;
- do not hide gross sponsorship revenue because net bank receipts are smaller after fees/FX;
- do not assume a separate bank account alone satisfies Korean Donation Act registration.
