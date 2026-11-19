# 第三階段：段落篩選規範（給篩選代理）

你負責**快速而仔細地**判斷一批原典段落是否含有規範性內容，好讓後面的抽取代理只處理需要處理的段落。
你不抽取主張，只寫篩選紀錄。**寧可多標，不可漏標**：拿不準時標 `partial`。

倉庫：`/run/media/honk/Data/SideProjects/world-moral-code`。

## 什麼是規範性內容

任何關於「人應當怎樣做、怎樣生活、怎樣存心」的內容：義務、禁止、勸勉、建議、允許、德性與惡德的讚揚或譴責、
理想人格、價值排序、對某德目「是什麼」的界定、禮儀與僧團規則、宣稱行為會帶來的後果（業報、賞罰、
健康風險）、修行上的應做與不應做。

- `yes`：段落明顯含有上述內容。
- `partial`：主要是別的（敘事、教義、讚頌、名單），但夾有規範性內容（例如故事結尾的教誨、教義說明中的一句
  「所以應當……」、以人物為典範）。
- `no`：完全沒有：純敘事、純教義或形上學說明（緣起、五蘊、宇宙論）、名單與標題、純讚美而無行為指引、
  注釋書中的字詞訓詁。

`kinds`（至少一個）：normative_teaching, rule, virtue_description, exemplar_narrative, narrative, doctrine,
ritual_instruction, praise_or_prayer, dialogue, argument, title_or_list, procedural, consequence_story, other。

`note_zh`：一句話，說明本段大意與判斷理由（例如「說五戒與違犯的果報」「純粹的五蘊無常教理」）。

## 輸出

寫到任務指定的路徑：

```json
{"batch_id": "...", "work": "...", "segment_ids": ["…完全照抄…"], "model": "<你的模型 id>",
 "screening": [{"segment_id": "...", "normative": "yes|partial|no", "kinds": ["..."], "note_zh": "..."}]}
```

每個段落恰好一筆。寫完執行 `python3 -m cekb check-screen <輸出路徑> --batch <批次檔.json>` 直到 `OK`。
不要讀規範以外的倉庫檔案。有些段落只給原文（例如巴利文；譯者請求不要把譯文用於 AI）：請直接依原文判斷，不要另找譯文。最後只回傳任務要求的簡短 JSON。
