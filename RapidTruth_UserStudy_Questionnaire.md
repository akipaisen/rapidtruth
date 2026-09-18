# RapidTruth — User Study Questionnaire (PSM2)

**Purpose:** Compare how users rate the *global-only* model (M1) versus the
*combined global + local* model (M3) when fact-checking health messages on
WhatsApp. Primary measure: **perceived accuracy**.

**Design:** 10 participants, split into two groups of 5.
- **Group A (5 people)** → talk to the bot running **Model M1** (CoAID only).
- **Group B (5 people)** → talk to the bot running **Model M3** (combined).

Participants do **not** know which model they are on (blind). Each participant
completes the same 4 tasks, then fills in the questionnaire below.

> Setup note: switch the deployed model between groups by setting
> `BERT_MODEL_PATH=ml/model_m1` (Group A) or `ml/model_m3` (Group B) and
> restarting the bot.

---

## Part 1 — The 4 test tasks (same for everyone)

Ask each participant to send these to the RapidTruth WhatsApp number, one at a
time, and read the bot's reply before moving on. Ground-truth answers (for your
analysis — **do not tell participants**) are in brackets.

| # | Input type | What the participant sends | Ground truth |
|---|-----------|----------------------------|:-----------:|
| 1 | **Text** | Type: *"Minum air rebusan bawang putih boleh membunuh virus COVID-19."* | FAKE |
| 2 | **Text** | Type: *"Bersenam 30 minit sehari mengurangkan risiko penyakit jantung."* | REAL |
| 3 | **Image** | Forward the provided screenshot of a viral health claim (facilitator supplies it) | FAKE |
| 4 | **PDF / Link** | Forward the provided KKM health-advisory PDF **or** a news-article link (facilitator supplies it) | REAL |

*(Facilitator: prepare items 3 and 4 in advance — one image file and one PDF or
URL — and use the same ones for all participants so results are comparable.)*

---

## Part 2 — Participant details

1. Participant ID (facilitator fills): ________  
2. Group (facilitator fills):  ☐ A (M1)  ☐ B (M3)  
3. Age range:  ☐ 18–24  ☐ 25–34  ☐ 35–44  ☐ 45+  
4. Which language do you mostly use on WhatsApp?  ☐ Malay  ☐ English  ☐ Both

---

## Part 3 — Rating the bot

For each statement, circle one:
**1 = Strongly Disagree · 2 = Disagree · 3 = Neutral · 4 = Agree · 5 = Strongly Agree**

### Perceived accuracy *(primary measure)*
| # | Statement | 1 | 2 | 3 | 4 | 5 |
|---|-----------|:-:|:-:|:-:|:-:|:-:|
| A1 | The bot's verdicts (real / fake) were correct. | ☐ | ☐ | ☐ | ☐ | ☐ |
| A2 | The Truth Score matched how true or false the claim actually was. | ☐ | ☐ | ☐ | ☐ | ☐ |

### Trust
| # | Statement | 1 | 2 | 3 | 4 | 5 |
|---|-----------|:-:|:-:|:-:|:-:|:-:|
| T1 | I would trust this bot to check a health message before I share it. | ☐ | ☐ | ☐ | ☐ | ☐ |
| T2 | I would recommend this bot to my family or friends. | ☐ | ☐ | ☐ | ☐ | ☐ |

### Usefulness of evidence
| # | Statement | 1 | 2 | 3 | 4 | 5 |
|---|-----------|:-:|:-:|:-:|:-:|:-:|
| E1 | The evidence / explanation the bot gave was helpful. | ☐ | ☐ | ☐ | ☐ | ☐ |
| E2 | The evidence was relevant to the claim I sent. | ☐ | ☐ | ☐ | ☐ | ☐ |

### Ease of use
| # | Statement | 1 | 2 | 3 | 4 | 5 |
|---|-----------|:-:|:-:|:-:|:-:|:-:|
| U1 | It was easy to send a message and get a result. | ☐ | ☐ | ☐ | ☐ | ☐ |
| U2 | The bot's reply was easy to understand. | ☐ | ☐ | ☐ | ☐ | ☐ |

### UI / UX
| # | Statement | 1 | 2 | 3 | 4 | 5 |
|---|-----------|:-:|:-:|:-:|:-:|:-:|
| X1 | The reply was well laid out and clear to read. | ☐ | ☐ | ☐ | ☐ | ☐ |
| X2 | The bot responded quickly enough. | ☐ | ☐ | ☐ | ☐ | ☐ |

### Overall
| # | Statement | 1 | 2 | 3 | 4 | 5 |
|---|-----------|:-:|:-:|:-:|:-:|:-:|
| O1 | Overall, I am satisfied with this fact-checking bot. | ☐ | ☐ | ☐ | ☐ | ☐ |

---

## Part 4 — Open feedback
1. What did you like most about the bot?  
   ________________________________________________
2. What was confusing or could be improved?  
   ________________________________________________

---

## Part 5 — How to analyse the results

- For each construct, average the item scores (e.g., accuracy = mean of A1, A2)
  per participant, then average within each group.
- Compare **Group A (M1)** vs **Group B (M3)** on each construct — especially
  **Perceived accuracy**. Expected result: Group B rates accuracy and trust
  higher, consistent with the offline experiment (M3 = 93% vs M1 = 54%).
- Report means (± standard deviation) in a small table, and note the difference
  on the primary measure. With n=5 per group this is indicative, not
  statistically powered — state that as a limitation.
