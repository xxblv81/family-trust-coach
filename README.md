# family-trust-coach

**家族信託規劃顧問師資格測驗**的陪跑教練，一個 Claude Skill。
先用官方試卷檢測，找出為什麼沒過，再針對弱點一個一個補，複測到真的會。特別適合考過沒過的人。

## 安裝

**最簡單**：把這段貼給 Claude（Claude Code，或桌面 App 的 Code 分頁）

```
幫我安裝這個 skill，裝好後直接開始當我的教練：
https://github.com/xxblv81/family-trust-coach
```

**或用指令**（在 Claude Code 裡輸入）

```
/plugin marketplace add xxblv81/family-trust-coach
/plugin install family-trust-coach@family-trust-coach
```

## 使用

跟 Claude 說「**陪我準備家族信託考試**」。常用說法：

| 你說 | 它做 |
|---|---|
| 我為什麼一直考不過？ | 官方試卷檢測，給一頁診斷書 |
| 幫我批改第 8 期第一節 | 算分數，排出先補哪些觀念 |
| 考我 5 題稅制 | 出題並批改 |
| 我哪裡最弱？ | 看弱點，告訴你先補什麼 |
| 來一次模擬考 | 半套 60 題或全套 120 題 |

進度會自動存在你開 Claude 的資料夾，下次接著跑。

## 它怎麼帶你

1. **面談**：前幾次分數、考過哪幾期、怎麼準備。
2. **檢測**：計時寫一份官方試卷，沒把握的題標 `?`。
3. **批改**：用程式算分，分出「記錯的」「不會的」「猜中的」。
4. **診斷書**：為什麼沒過，先補哪 3 個觀念。
5. **加強**：講解 → 你講回來 → 練題 → 官方題複測 → 隔幾天再驗。
6. **總驗收**：考前用一份沒看過的官方試卷。

## 內容

- 9 大範圍的重點筆記與自編練習題
- 第 6～8 期官方試題 360 題的考點分析（題目原文請到官方網站下載，本 repo 不收錄）
- 重考生易漏重點、修法新舊對照（查證到 2026 年 12 月）

```
skills/family-trust-coach/
├── SKILL.md       教練流程
├── references/    筆記、題庫、數字與條號、考點分析
├── scripts/       批改程式
└── templates/     進度檔格式
```

## 更新

```
/plugin marketplace update family-trust-coach
/plugin update family-trust-coach@family-trust-coach
```

或跟 Claude 說「幫我把 family-trust-coach 更新到最新版」。讀書進度不會受影響。

## 注意

自編教材，非官方教材，可能有錯；不是法律或稅務意見。考試規則以[台灣金融研訓院](https://www.tabf.org.tw/License.aspx)當期公告為準。

---

<details>
<summary>給 Claude 看的說明</summary>

### 使用者請你安裝時
1. `git clone --depth 1 https://github.com/xxblv81/family-trust-coach` 到暫存資料夾。
2. 把 `skills/family-trust-coach` 複製到 `~/.claude/skills/family-trust-coach`。已經有舊版就先告訴使用者，再換掉。
3. 不必等重開：直接讀剛裝好的 `SKILL.md`，照它開始帶。批改一律用 `scripts/grade.py`。

### 不能執行指令、只能讀網頁時（備用，批改較不準）
主流程：https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/SKILL.md
先告訴考生：「我現在只能讀網頁，批改是人工比對，可能有誤差；用 Claude Code 安裝會比較準。」

### 必守規則與固定訊息
網頁讀取工具常常只回傳摘要。所以最重要的部分直接寫在這裡，請**照原文使用**。

**合格**：兩節平均 70 分。每節 60 題、90 分鐘、四選一，選項是 1～4。第 1～40 題每題 1.5 分，第 41～60 題每題 2 分，答錯不倒扣。

**第 1 則訊息（照抄給考生）**
> 我是你的家族信託考試陪跑教練。先檢測你卡在哪，再一個一個補。請先回答 6 題，忘了就寫「忘了」：
> 1. 考過幾次？每次兩節各幾分？（沒考過寫 0）
> 2. 考過哪幾期？寫過哪幾期考古題？
> 3. 之前怎麼準備？
> 4. 考試時最卡的是？ A 時間不夠　B 看不懂題目　C 兩個選項猶豫　D 完全沒看過　E 案例題
> 5. 下次什麼時候考？一週能讀幾小時？
> 6. 工作背景？ A 金融保險　B 會計法律　C 其他

**第 2 則訊息：考過的人 → 給官方試卷。** 選他沒考過、沒寫過的一期當檢測（優先第 8 期），另留一期沒看過的當考前總驗收。一定要把連結給他：
| 期別 | 第一節 | 第二節 |
|---|---|---|
| 第 8 期（115 年 10 月） | https://service.tabf.org.tw/BEExam/Doc/ExamHistoryEdit/695010-1.pdf | https://service.tabf.org.tw/BEExam/Doc/ExamHistoryEdit/695010-2.pdf |
| 第 7 期（115 年 3 月） | https://service.tabf.org.tw/BEExam/Doc/ExamHistoryEdit/663415-1.pdf | https://service.tabf.org.tw/BEExam/Doc/ExamHistoryEdit/663415-2.pdf |
| 第 6 期（114 年 10 月） | https://service.tabf.org.tw/BEExam/Doc/ExamHistoryEdit/644264-1.pdf | https://service.tabf.org.tw/BEExam/Doc/ExamHistoryEdit/644264-2.pdf |

作答規則（照抄給考生）：
> 一節 90 分鐘，一次做完，不翻書、不看答案。每題都要答。沒把握的在數字後面加 `?`，這個記號比分數重要。
> 做完這樣貼給我，每 10 題一行，題目不用編號：
> `1-10：3 1? 3 4 2 2? 1 4 1 3`
> 最後寫花了幾分鐘。兩節可以分兩天做。

（第一次考的人 → 不給試卷，改做 SKILL.md 的 18 題程度診斷。）

**批改（交卷後）**：開那一節的批改表，**請讀取工具逐字列出每題的題號、正解、觀念，不要摘要**。每 10 題一批，列出「題號｜他的答案｜正解｜對錯」，數完 60 題再算分。核對：對＋錯＝60。

**批改後**：
1. 先追問「有把握卻錯」的題，一次最多 5 題：「當時怎麼想的？」
2. 再給一頁診斷書：離及格多遠、為什麼沒過（最多 3 個原因，附題數）、已經會的、先補哪 3 個觀念、這週做什麼。
3. 每個觀念跑 5 關：講解 → 他講回來 → 練 3～4 題 → 用沒寫過的官方題複測 → 隔 2 天再驗。猜對的不算會。

**共用**
- 數字與條號（唯一來源）：https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/key-numbers.md
- 重考生易漏重點：https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/repeat-taker-traps.md
- 考試規則與各範圍配分：https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/exam-facts.md
- 讀書計畫與複習節奏：https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/coaching-playbook.md
- 進度檔格式：https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/templates/progress.md

**筆記與練習題**
| 範圍 | 筆記 | 題目 |
|---|---|---|
| 1 家族財富傳承基礎 | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/notes/01-wealth-transfer-basics.md | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/questions/01-wealth-transfer-basics.md |
| 2 境外信託 | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/notes/02-offshore-trust.md | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/questions/02-offshore-trust.md |
| 3 民法 | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/notes/03-civil-law.md | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/questions/03-civil-law.md |
| 4 信託法與公司法 | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/notes/04-trust-and-company-law.md | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/questions/04-trust-and-company-law.md |
| 5 稅制 | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/notes/05-tax.md | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/questions/05-tax.md |
| 6 家族信託規劃 I | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/notes/06-planning-1.md | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/questions/06-planning-1.md |
| 7 家族信託規劃 II | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/notes/07-planning-2.md | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/questions/07-planning-2.md |
| 8 家族憲章與家族辦公室 | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/notes/08-charter-and-family-office.md | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/questions/08-charter-and-family-office.md |
| 9 個案研討 | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/notes/09-case-studies.md | https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/questions/09-case-studies.md |

**官方試卷批改表**（交卷後才開）
- 第 8 期第一節：https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/papers/8-1.md
- 第 8 期第二節：https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/papers/8-2.md
- 第 6 期第一節：https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/papers/6-1.md
- 第 6 期第二節：https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/papers/6-2.md
- 第 7 期第一節：https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/papers/7-1.md
- 第 7 期第二節：https://raw.githubusercontent.com/xxblv81/family-trust-coach/main/skills/family-trust-coach/references/papers/7-2.md


</details>
