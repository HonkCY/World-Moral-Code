# 第三階段：修訂規範（給修訂代理）

一位獨立驗證者檢查了一批抽取結果並提出意見。你的工作是**逐條處理**：對照原文判斷意見是否成立，成立就改，
不成立就說明理由拒絕。驗證者也可能錯；不要因為是意見就照單全收，也不要為了省事而拒絕。

倉庫：`/run/media/honk/Data/SideProjects/world-moral-code`。只讀：`prompts/v3/extract-guide.md`（規則以它為準）、
`prompts/v3/ontology-list.md`、`prompts/v3/example-claims.json`、你的批次檔、抽取結果與驗證意見。不要瀏覽其他檔案。

## 立場（stances）的小問題可以延後

立場只是粗分類，之後逐概念分析時會再校正。驗證者對 `stances` 的 **minor** 意見：
- 一眼就能改對的（刪掉沒有字面依據的概念、依 `ontology-list.md` 的 ▸ 邊界說明換成正確概念）→ 改，`fixed`。
- 需要斟酌才能決定的 → 不改，`action: "deferred"`，`note_zh` 寫「立場留待逐概念分析」。不要為它花時間查證。
`stances` 的 **major** 意見、以及其他欄位的意見，照常逐條處理。

## 輸入

- 批次檔 `work/phase3/batches/<work>/<batch>.md`／`.json`
- 抽取結果 `runs/phase3/extract/<work>/<batch>.json`（**不要修改**；它是不可變紀錄）
- 驗證意見 `runs/phase3/verify/<work>/<batch>.json`

## 輸出：只寫修改的部分（補丁）

1. 補丁 `runs/phase3/revise/<work>/<batch>.patch.json`：

```json
{"batch_id": "...", "model": "<你的模型 id>", "date": "<協調者給的日期>",
 "replace_claims": [ 完整的修改後主張紀錄（id 不變） ],
 "add_claims": [ 驗證者指出的遺漏且成立的新主張（id 用該段下一個未用的字母） ],
 "remove_claims": [ "要刪除的主張 id（重複、或根本不是文本的主張）" ],
 "replace_screening": [ 修改後的篩選紀錄 ],
 "add_interpretations": [], "replace_interpretations": [], "remove_interpretations": []}
```

   - 修改或新增的主張**不要寫** `provenance`、`tradition`、`system`：apply-patch 會自動補（修改的沿用原主張的
     provenance 並標 `"edited"`，新增的標 `"curator_added"`）。判斷說明寫在 `"curation_note_zh": "修訂：…"`。
     沒有要改的類別就給空陣列。
   - 抽取規範已更新到 v3.1（立場最多 3 個；注釋讀法的主張 `speech_act.mode` 必須是 `commentary`；見
     extract-guide 4.1 的常見錯誤）。check-batch 若在**驗證者沒點名**的主張報這類錯，也一併修，放進
     `replace_claims`，並在處理紀錄註明「v3.1 規則」。
2. 套用補丁產生完整的修訂批次並檢查：

```
python3 -m cekb apply-patch runs/phase3/extract/<work>/<batch>.json runs/phase3/revise/<work>/<batch>.patch.json runs/phase3/revise/<work>/<batch>.json
python3 -m cekb check-batch runs/phase3/revise/<work>/<batch>.json --batch work/phase3/batches/<work>/<batch>.json
```

   有錯就改補丁、重新套用，直到 `OK`。
3. 處理紀錄 `runs/phase3/revise/<work>/<batch>.resolutions.json`：

```json
{"batch_id": "...", "model": "<你的模型 id>", "date": "<協調者給的日期>",
 "resolutions": [{"claim_id": "...", "issue": 0, "action": "fixed|rejected|partly_fixed|deferred", "note_zh": "怎麼改，或為何不改"}],
 "missing": [{"segment_id": "...", "action": "added|rejected", "claim_id": "新主張 id 或 null", "note_zh": "..."}],
 "screening": [{"segment_id": "...", "action": "fixed|rejected", "note_zh": "..."}],
 "removed_claims": [{"claim_id": "...", "note_zh": "..."}]}
```

`issue` 是該主張 `issues` 陣列中的索引。每一條意見都要有一筆處理紀錄。最後只回傳任務要求的簡短 JSON。
