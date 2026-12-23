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
the exact verdict, severity class, matched recall-number set, and canonical
action-code set, with risk within 25 points. Action codes are normalized
deterministically from verdict and severity, so an exact Class I recall
cannot be stored as monitor-only or with `DO_NOT_USE` omitted. Matched
recall numbers must exist in the fetched records; invented numbers are
rejected in code.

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

Final v7 deployed on GenLayer Studio (chain 61999):

- Contract: `0xa4C83B613c8924A8f2136eA1DCaE4A776eb9D07f`
- Explorer: https://explorer-studio.genlayer.com/address/0xa4C83B613c8924A8f2136eA1DCaE4A776eb9D07f
- Deploy tx: `0x88a7681725116424100ff740e31a356814946a462a2750018759afe0ca70979d` — FINISHED_WITH_RETURN / MAJORITY_AGREE

Live tests on the final deployment (`test_results.json`): exact Class I
recall, possible recall with unknown lot, no-recall-found, prompt-injection
lot text that still stored EXACT_RECALL with the full Class I action set,
food possible recall, basket DO_NOT_BUY_OR_USE, and a challenge that held
EXACT_RECALL — 7 writes FINISHED_WITH_RETURN / MAJORITY_AGREE. A vague
identity case returned INSUFFICIENT_DATA with MAJORITY_DISAGREE and was not
stored. Views verified: stats, ids, assessment, basket, reputation.
