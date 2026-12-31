# Handoff (2026-12-27)

## Where we are
- One strategy: Black Box Flow (ST002). Order flow imbalance is its first module.
- Studies: S001 (data foundations: E001 to E003), S002 (order flow: E004, E005). Nothing measured. CODE/ is empty.
- This data collection plan is written and awaits owner review.

## Owner's working rules
- Discuss, fine tune, then commit. Add to history, do not overwrite. Explain in plain language with analogies; owner is not a finance person.
- Wants no compromise: fallbacks and proper logging for every limit.
- Git: assistant cannot push; it gives a .patch, owner runs `git am` and `git push` in kubera-update. Commit email: 280594632+dhanlobhehrishikesh07@users.noreply.github.com

## Next
Owner reviews this folder and opens Upstox, Fyers, Dhan. Then build step 1.

## Update (2026-12-27, review in progress)
- Added: `live_window` setting (live only) and a market session tag on every record; one Kubera ID per instrument; automatic login with fallback levels and screen warnings.
- One project clock (NPL time over NTP).
- The four review gaps are closed. Open: "tick" may really be snapshots (E004); timing table needs NSE circulars. Next: build step 1 after owner approval.

## Paste into a new session
"Continue Kubera: https://github.com/dhanlobhehrishikesh07/kubera. Read RESEARCH/data_collection/HANDOFF.md and README.md first."

## Latest state (2026-12-27, after review)
Correction: "awaits owner review" under "Where we are" is out of date; the owner reviewed the plan and the changes are recorded as D008 to D012.
Next: build step 1 (see 05_BUILD_ORDER.md), after the owner says go. Accounts are not needed for it.
Open:
- Timing table: confirm with NSE circulars; fill timings before 3 Aug 2026.
- "tick" may be snapshots (E004). Raised with owner once, not discussed on its own.
- Whether each broker allows unattended login.
- Clock limits (0.2 s, 0.5 s) are proposals.
- Phone alert: possible later, not decided.
- E001 pass rule must allow adjusted prices (P001).
Also a working rule: explain one issue at a time, in short plain words.
Deliver changes as a one-click bundle (GITHUB_UPDATES.md); this replaces the `git am` steps above.

## Front page and check (2026-12-27)
Done: D014 and D015. When status changes, update the status line and table in README.md.

## Parked idea (2026-12-30)
[Multi-valve market twin](../../MAPS/strategies/ideas/IDEA_multivalve_twin.md). Resume after the MPSAS audit and wiring. The next build step is unchanged.

Update (2026-12-30): P001 is fixed. E001 itself is still to be built and run.

Update (2026-12-30): [exchange timings evidence](evidence/EXCHANGE_TIMINGS.md) added. Use it for the timing table; older gaps stay unknown.

Update (2026-12-30): step 1 has started. Done: market session tag (CODE/collector/session_tag.py). Left: connector contract, settings, instrument IDs, fallback levels and warnings, clock check, raw vault, logging. Open for later: unknown times listed in evidence/EXCHANGE_TIMINGS.md, holidays, F&O tags.

## Parked idea (2026-12-31)
[Trend fatigue](../../MAPS/strategies/ideas/IDEA_trend_fatigue.md). Redo plan proposed, not approved. The next build step is unchanged.

## Trend fatigue (2026-12-31)
Correction: no longer only parked. It is study [S003](../studies/S003_trend_fatigue/PLAN.md), planning. Definitions await the owner. The next collector step is unchanged.
