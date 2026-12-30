<div align="center">

# What Exam Season Does to Me

**How my sleep, messaging and walking change across summer break, normal weeks and exam weeks, measured with my own data.**

*DSA 210 – Introduction to Data Science · Fall 2026*
**Mehdi Gamarli**

**[Presentation](presentation.pdf)** &nbsp;·&nbsp; **[Exploratory analysis](notebooks/01_exploratory_analysis.ipynb)** &nbsp;·&nbsp; **[Hypothesis tests](notebooks/02_hypothesis_tests.ipynb)**

</div>

---

## Motivation

Exam weeks *feel* different: shorter nights, more time on the phone, less time outside. I wanted to know **which of these changes are real**, so I measured my own daily habits across three periods of the year:

| Period | Days | Dates | Where I was |
|---|:---:|---|---|
| **Summer break** | **114** | 6 Jun – 27 Sep 2026 | home |
| **Normal weeks** | **71** | Fall semester, no exam close | campus |
| **Exam weeks** | **21** | 6–16 Nov and 12–21 Dec 2026 | campus |

An **exam week** is an exam day or one of the **7 days before it**. My exams were on 13, 15 and 16 November and 19 and 21 December.

## Data

All data is **my own**.

| Source | What I use from it |
|---|---|
| **Telegram Desktop export** | The time of each message, whether I sent it, and whether the chat was private or a group |
| **Google Fit** (Google Takeout) | Steps per day |
| **Sabancı University academic calendar** + my exam dates | The period label for each day |

## Method

Everything is combined into one table with **one row per day** (`data/processed/daily.csv`):

| Column | Meaning |
|---|---|
| `msgs_sent`, `msgs_received` | Telegram messages per day |
| `late_night_sent` | my messages between 00:00 and 04:00 |
| `last_msg_hour` | time of my last message = **estimated bedtime** |
| `first_msg_hour` | time of my first message = estimated wake time |
| `active_hours` | number of clock hours in which I sent something |
| `steps` | Google Fit steps |

**Two decisions matter:**

1. **A day runs from 05:00 to 05:00**, so a message at 02:00 counts toward the evening before.
2. **Bedtime is estimated from my last message.** Days with fewer than 5 messages get no estimate.

Most measures are **skewed** and the exam group is **small (21 days)**, so I use **rank-based tests**:

| Situation | Test |
|---|---|
| 2 independent groups | **Mann-Whitney U** |
| 3 independent groups | **Kruskal-Wallis**, then pairwise Mann-Whitney with **Bonferroni** correction |
| 2 categorical variables | **Chi-square** test of independence |
| Two numeric measures | **Spearman** correlation |

Significance level: **α = 0.05**.

## Exploratory analysis

![Messages per day](figures/01_timeline_messages.png)

| Median | Summer break | Normal weeks | Exam weeks |
|---|:---:|:---:|:---:|
| Messages sent | 61 | 65 | **95** |
| Late-night messages (00–04) | 3 | 11 | **16** |
| Estimated bedtime | **00:42** | 02:09 | 02:18 |
| Steps | 3,780 | **6,208** | 4,723 |

## Hypotheses and results

### H1 · Bedtime

![Bedtime by period](figures/02_bedtime_by_period.png)

- **H₀:** bedtime has the same distribution in all three periods. **H₁:** at least one differs.
- Kruskal-Wallis: H = 31.63, **p < 0.001 → reject H₀**
- Exam later than normal weeks? One-sided Mann-Whitney: p = 0.31 → **fail to reject H₀**

My bedtime moves about **1.5 hours later** once the semester starts (**00:42 → 02:09**), but exam weeks are **no later** than normal weeks. During the semester I simply got used to sleeping at around 2 AM.

### H2 · Messaging

![Messages by period](figures/03_messages_by_period.png)

- **H₀:** messages per day have the same distribution in exam and normal weeks. **H₁:** they differ.
- Mann-Whitney U: **p = 0.011 → reject H₀**
- Weekdays only: **p = 0.016**, so the extra weekend days in exam windows don't explain it.
- Kruskal-Wallis across all three periods: p = 0.007; exam weeks differ from **both** other periods.

In exam weeks I send about **95 messages a day instead of 65 (+46%)**. Under exam stress, chatting with close friends helps me forget about the problems.

### H3 · Late nights

- **H₀:** whether a night ends after 02:00 is independent of the period. **H₁:** it isn't.
- Chi-square test of independence: χ² = 24.69, df = 2, **p < 0.001 → reject H₀** (all expected counts ≥ 5)

| | Summer break | Normal weeks | Exam weeks |
|---|:---:|:---:|:---:|
| Nights ending after 02:00 | **20%** | **52%** | **57%** |

### H4 · Steps

![Steps by period](figures/04_steps_by_period.png)

- **H₀:** steps have the same distribution in all three periods. **H₁:** at least one differs.
- Kruskal-Wallis: H = 27.30, **p < 0.001 → reject H₀**, driven by summer vs normal weeks (Bonferroni p < 0.001).
- Exam vs normal weeks: Mann-Whitney p = 0.10 → **fail to reject H₀**

I walk most in **normal weeks**. Classes, the cafeteria and the dorm are far apart, and the big campus is pleasant to walk around. At home in summer I walk the least.

### H5 · Messaging and bedtime

- **H₀:** no monotonic relationship between messages sent and bedtime. **H₁:** there is one.
- Spearman **ρ = 0.37**, **p < 0.001 → reject H₀** Busier chat days end later (a correlation, *not* causation).

### Summary

| Hypothesis | Test | p | Decision |
|---|---|:---:|:---:|
| H1a Bedtime differs between periods | Kruskal-Wallis | < 0.001 | ✅ **Reject H₀** |
| H1b Bedtime later in exam than normal weeks | Mann-Whitney U, one-sided | 0.31 | ❌ Fail to reject |
| H2 More messages in exam weeks | Mann-Whitney U | 0.011 | ✅ **Reject H₀** |
| H3 Late nights depend on period | Chi-square independence | < 0.001 | ✅ **Reject H₀** |
| H4a Steps differ between periods | Kruskal-Wallis | < 0.001 | ✅ **Reject H₀** |
| H4b Fewer steps in exam weeks | Mann-Whitney U | 0.10 | ❌ Fail to reject |
| H5 More messages, later bedtime | Spearman ρ = 0.37 | < 0.001 | ✅ **Reject H₀** |

## Conclusion

| | Finding |
|:---:|---|
| **Sleep** | The big change is summer vs semester: about **1.5 hours later** on campus. Exams don't push it further. |
| **Messaging** | Exams are the one period that stands out, with **46% more messages** a day. |
| **Walking** | Campus life adds about **2,400 steps a day** compared with summer at home. |

> [!TIP]
> **Exam season is less dramatic than it feels.** My late nights and my walking are set by being at university at all; what exams really change is **how much I reach out to friends**.

## Limitations

- **Bedtime is a proxy.** My last Telegram message is not my real sleep time; I may have used other apps afterwards.
- **One person, one semester.** The results describe me, not students in general.
- **Only 21 exam days**, so modest differences (like steps in exam weeks) are hard to detect.
- **Days are not fully independent.** Habits carry over from one day to the next.

These limits set how far the results can be generalised, but they **don't change the main finding**.

## Repository structure

```
dsa210-term-project/
├── data/processed/      daily table, calendar labels, test results
├── figures/             charts used in the report and presentation
├── notebooks/           01 exploratory analysis, 02 hypothesis tests
├── src/                 config, calendar labels, Telegram parser, daily table
├── presentation.pdf
└── requirements.txt
```

<details>
<summary><b>How to reproduce</b></summary>

```bash
pip install -r requirements.txt
python src/parse_telegram.py path/to/result.json   # needs my raw Telegram export
python src/build_daily.py                           # needs my Google Fit export
jupyter notebook notebooks/
```

The notebooks run directly from `data/processed/daily.csv`, which is included.

</details>


AI tool was used to assist with the code of this project and its optimization.
