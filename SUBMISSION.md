# RecallGuard — Portal submission (copy one field at a time)

## 1. Title
RecallGuard — FDA Product-Recall Safety Oracle

## 2. Notes (932 chars, no links inside)
RecallGuard checks drug, food, and device products, models, or lots against live official openFDA recall records before an AI shopping or inventory agent buys, sells, or recommends them. It stores EXACT_RECALL, POSSIBLE_RECALL, NO_RECALL_FOUND, or INSUFFICIENT_DATA with FDA severity, matched recall numbers, canonical action codes, and risk. Correction for steward feedback: validators must now reproduce the exact canonical action-code list, spelling and order, on every verdict in assess and challenge, so DO_NOT_USE and do_not_use no longer both pass. Codes are normalized to uppercase canonical order, deduped, before storage; unknown codes or synonyms are rejected. Basket checks strictly re-normalize before union, so DO_NOT_USE cannot be dropped. Studio v8 tests include exact Class I recall, basket mix, challenge held, and insufficient identity. Decision support only, not medical advice; openFDA data may lag FDA notices.

## 3. Evidence 1 — Explorer / contract URL
https://explorer-studio.genlayer.com/address/0xfc574c54B6f6d72A8b4C5c55551009f2C58060d9

## 4. Evidence 2 — GitHub repo URL
https://github.com/busrolana1212/recallguard
