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
