# S003 learning log : Trend fatigue

Purpose: turn the study into things the owner actually understands and can explain (course work, interviews, a report). Claude writes entries in plain language, at most 5 new entries per research session, each tied to something that really happened in THIS study (cite V / F / E ids). The owner marks "understood" only after the self-check question is answered in his own words.
Rules: no invented references; a source goes into the reading list as `unverified` until someone opened it (web search / fetch or the owner) and the line says what was checked. Wrong beliefs are kept (section 4), never deleted.

## 1. Concepts (plain explanation, where it showed up, self-check)
| Term | Plain explanation (2-3 sentences, with a number from the study if possible) | Seen in (ids) | Self-check question | Understood (no / partly / yes) |
|---|---|---|---|---|
| Future leak (look-ahead) | The model uses data that did not exist yet at decision time. On random prices it lifted accuracy from about 50 to about 68 percent in an illustration. | H006, E007 | Why can a random price never be honestly predicted? | no |
| Centred and past-only filter | A centred filter uses candles on both sides; a past-only one reads the slope at the newest candle. | E007 | Which of the two can you run live? | no |

## 2. Methods learned (what the technique is, why it was chosen, its limit)
| Method | Why used here | Assumption / limit | Seen in (ids) |
|---|---|---|---|

## 3. How to explain it
- In 30 seconds (no jargon):
- In 3 minutes (question, method, result, limit):

## 4. What I believed, what the data said (kept, never deleted)
| Date | Belief before | What the evidence showed | Ids |
|---|---|---|---|

## 5. Reading list (all `unverified` until opened; say what was checked)
| Topic | Source (author, title, year, link) | Status: unverified / opened / read | What it supports |
|---|---|---|---|

## 6. Open questions for me (things I still cannot answer)

## Reading list addition
- SciPy `savgol_coeffs` documentation (https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.savgol_coeffs.html): opened 2026-12-31; checked that `pos` sets where in the window the fit is read and defaults to the middle.
