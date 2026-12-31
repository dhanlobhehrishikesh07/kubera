# Trend fatigue: plan and upkeep

Status: written 2026-12-31. Structure is in place; pass numbers and open choices still need the owner.

## One home for each thing
| What | Home | Updated when |
|---|---|---|
| Question, stages, threats | [STUDY.md](STUDY.md) | the plan changes |
| Model design and definitions | [SPEC.md](SPEC.md) | a definition is approved or changed |
| Original seed in the owner's words | [idea page](../../../MAPS/strategies/ideas/IDEA_trend_fatigue.md) | never rewritten; add corrections |
| Hypotheses, findings, gates, evidence | CSV files here, through `tools/research.py` only | after each run |
| Experiment rules | `experiments/` | before a run; locked once `ready` |
| Research code | `scripts/`, `spikes/` here | during research |
| Product code | `CODE/strategies/trend_fatigue/` (not created) | only after G008 passes and a task card exists |
| Downloaded prices | `DATA/` on the owner's PC, registered in [DATA](../../../DATA/README.md) | never uploaded |
| Picture for readers | strategy page, plan board, mind map | a step changes state |

## Order of work
| Session | Mode | Result | Needs the owner |
|---|---|---|---|
| 1 | discuss | approve stall and trend definitions, indicators, candle size | yes |
| 2 | R-BUILD | E007 script and run sheet, rules locked | approve numbers |
| 3 | R-ANALYZE, R-SYNTH | decide G005 | run the script |
| 4 | R-PLAN | 15 minute history experiment (G006) | broker account |
| 5 onward | R-PLAN, R-BUILD | simple model, then one change at a time (G007) | runs |
| last | R-SYNTH | costs, locked test, paper trade (G008) | decision |

## Rules for upgrades
- One change per experiment; keep it only if unseen results improve, else record it as dropped.
- A changed definition gets a `Correction:` line and a new experiment, never an edited old one.
- Every upload runs the repository check.

## Open choices
Candle size; stall and trend definitions; which 11 indicators; start now or after collector step 1; coursework or portfolio (`Depth: deep`).

Original files: [originals](originals/README.md), never edited.
