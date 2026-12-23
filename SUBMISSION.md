# RecallGuard — Portal submission (copy one field at a time)

## 1. Title
RecallGuard — FDA Product-Recall Safety Oracle

## 2. Notes (1389 chars)
RecallGuard checks whether a drug, food, or device product, model, or lot is under an FDA recall before an AI shopping or inventory agent buys, sells, or recommends it. assess_product builds a bounded openFDA enforcement query and fetches live official records inside a non-deterministic block, storing EXACT_RECALL/POSSIBLE_RECALL/NO_RECALL_FOUND/INSUFFICIENT_DATA, FDA severity, matched recall numbers, canonical action codes, and risk. Validators must reproduce the exact verdict, severity, matched recall-number set, and action-code set; severity is derived from matched FDA records and action codes are normalized in code, so a Class I exact recall cannot be stored monitor-only or without DO_NOT_USE. check_basket unions action codes so a recalled item cannot be diluted. challenge_assessment re-runs with live records plus a counter-source. Anti-injection: user and fetched text are escaped JSON untrusted data. Studio final tests: 7 writes FINISHED_WITH_RETURN/MAJORITY_AGREE including exact Class I Z-0499-2027, injection lot text still EXACT_RECALL, basket, and challenge held; vague identity returned INSUFFICIENT_DATA/MAJORITY_DISAGREE and was not stored. Contract 0xa4C83B613c8924A8f2136eA1DCaE4A776eb9D07f, deploy tx 0x88a7681725116424100ff740e31a356814946a462a2750018759afe0ca70979d. Decision support, not medical advice; openFDA data is unvalidated and may lag FDA notices.

## 3. Explorer / contract evidence URL
https://explorer-studio.genlayer.com/address/0xa4C83B613c8924A8f2136eA1DCaE4A776eb9D07f

## 4. GitHub repo URL
https://github.com/busrolana1212/recallguard
