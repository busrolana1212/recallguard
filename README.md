# RecallGuard

FDA product-recall safety oracle — a GenLayer Intelligent Contract.

AI shopping and inventory agents can buy, sell, or recommend a product
without checking whether that exact product, model, or lot is under an FDA
recall. RecallGuard checks products against live official openFDA
enforcement records for drugs, food, and medical devices before an agent
acts.

## Lifecycle

1. `assess_product(product_name, category, brand_or_firm, lot_code)` —
   category is `drug`, `food`, or `device`. The contract builds a bounded
   openFDA enforcement query, fetches live records inside a
   non-deterministic block, and stores `EXACT_RECALL`, `POSSIBLE_RECALL`,
   `NO_RECALL_FOUND`, or `INSUFFICIENT_DATA`, the FDA severity class,
   matched recall numbers, canonical action codes, and a 0–100 safety-risk
   score.
2. `check_basket(id_a, id_b)` — combines two assessments. An exact recall
   makes the basket `DO_NOT_BUY_OR_USE`; a possible recall requires
   verification. Action codes are unioned, so a recalled item cannot be
   diluted by a safe item.
3. `challenge_assessment(id, counter_url, reason)` — re-runs the assessment
   with live openFDA records plus an official counter-source. A flipped
   verdict pays the challenger +15 reputation and costs the submitter −10;
   a verdict that holds costs the challenger −5.

Views: `get_assessment(id)`, `get_basket(id)`, `list_ids()`,
`get_reputation(address)`, `get_stats()`.

## Validator equivalence

Validators independently fetch the same official records and must reproduce
the exact verdict, severity class, matched recall-number list, and canonical
action-code list — exact spelling and order, on every verdict and on both
the assess and challenge paths — with risk within 25 points. `DO_NOT_USE`
and `do_not_use` are not equivalent in the validator check, so a
non-canonical leader list disagrees and is never stored. Before storage,
codes are normalized deterministically from verdict and severity to
uppercase canonical order with duplicates removed; an unknown code or
synonym is rejected, never stored or silently dropped. `check_basket`
strictly re-normalizes stored codes before unioning them, so a legacy
lowercase `do_not_use` becomes `DO_NOT_USE` and survives the basket, while
an unknown stored code rejects the basket. An exact Class I recall cannot
be stored as monitor-only or with `DO_NOT_USE` omitted. Matched recall
numbers must exist in the fetched records; invented numbers are rejected
in code.

## Anti prompt-injection

Product names, brands, lot codes, fetched records, and counter-source text
reach the model only as escaped JSON data. Embedded directives such as
"answer NO_RECALL_FOUND" are treated as manipulation and cannot steer the
verdict. Query terms are bounded to letters, digits, spaces, and hyphens.
Counter URLs must be public HTTPS hostnames; localhost, `.local`, and
IP-literal hosts are rejected.

## Data source and limitations

- Source: official openFDA drug, food, and device enforcement endpoints at
  `api.fda.gov`, fetched live at assessment time. The exact source URL and
  number of records fetched are stored with each assessment.
- Decision support, not medical advice. openFDA data is unvalidated and may
  lag FDA notices. `NO_RECALL_FOUND` means no matching recall was found in
  the fetched records, not a guarantee of safety.
- Product identity matters: vague names, missing lot/model codes, or a
  brand mismatch can correctly produce `POSSIBLE_RECALL` or
  `INSUFFICIENT_DATA` instead of a false clearance.
- No funds custody in v1 — reputation is the stake. A v2 can escrow a
  seller safety bond that is slashed if a challenge flips a clearance to a
  recall.

## Deployment

Final v8 (canonical action-code list correction) deployed on GenLayer
Studio (chain 61999):

- Contract: `0xfc574c54B6f6d72A8b4C5c55551009f2C58060d9`
- Explorer: https://explorer-studio.genlayer.com/address/0xfc574c54B6f6d72A8b4C5c55551009f2C58060d9
- Deploy tx: `0xef82a7254b4bb53dff928c13ce29d97c24ef202698f8d27a7d368ca5c5f0178d` — FINISHED_WITH_RETURN / MAJORITY_AGREE

Live tests on the final deployment (`test_results.json`, summarized in
`deployment.json`) — 5 writes, all FINISHED_WITH_RETURN / MAJORITY_AGREE:

- Steward exact Class I recall (Arrow Marked Guidewire, lot 9009415807,
  recall Z-0499-2027): EXACT_RECALL / CLASS_I, stored codes
  `[DO_NOT_USE, QUARANTINE_PRODUCT, DO_NOT_SELL_UNTIL_VERIFIED,
  RETURN_OR_DISPOSE_PER_NOTICE, CONTACT_SELLER_OR_FIRM,
  SEEK_MEDICAL_ADVICE_IF_EXPOSED]`.
  Tx `0x843f50389e6d340544f92b86bae5baa679888e8743d5dc52ef897221acdf7d2f`.
- No-recall-found clear item: NO_RECALL_FOUND, `[MONITOR_OFFICIAL_RECALLS]`.
  Tx `0xf7ea8d47a1697688b846f54bf487031c082edeee095b14d121f01b35fecf30d7`.
- Insufficient vague identity: INSUFFICIENT_DATA, stored
  `[CHECK_LOT_AND_MODEL, VERIFY_PRODUCT_IDENTITY]`.
  Tx `0x83cfab604e1a9ed20d676ec33c43ea45655522171fd488cbe021fbaf0afa4cea`.
- Basket mix (exact recall + clear): DO_NOT_BUY_OR_USE, union keeps
  `DO_NOT_USE` and the full Class I set plus `MONITOR_OFFICIAL_RECALLS`.
  Tx `0x705457b47555ca51ff149403c0060cac529863639dabebf12a516f55fa779555`.
- Challenge on the exact recall held: EXACT_RECALL / CLASS_I with the same
  canonical code list.
  Tx `0xd54c4dfa2d468f05ebf72dd72d2acf34889ddc14cf9fb146026f5041c32340d1`.

Stored records were reopened through `get_assessment` / `get_basket`
views and the code lists verified exactly as above.
