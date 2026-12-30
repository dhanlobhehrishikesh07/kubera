# Exchange timings: evidence

Checked 2026-12-30. Table: [timing_table.csv](timing_table.csv). All times India time.
Anything not in the table is `unknown`. Never fill it by guessing.

## Sources

"Assistant" means the text was opened by the assistant. "Owner" means the owner downloaded the file and shared it.

| ID | Document | Read by | SHA-256 of the owner's file |
|---|---|---|---|
| S1 | [SEBI circular, 16 Jan 2026](https://www.sebi.gov.in/sebiweb/home/HomeAction.do?doListingAll=yes&search=Session), HO/47/11/11(3)2025-MRD-POD2/I/2765/2026 (link is SEBI's list) | Owner | `cdd882291c3e788e1f8dcf478b4284604e9d939e12adf1b103e6a50a9d618571` |
| S2 | [SEBI circular, 15 Oct 2026](https://www.sebi.gov.in/sebi_data/attachdocs/oct-2026/1792079571420.pdf) | Assistant | |
| N1 | [NSE/CMTR/74969, 1 Jul 2026](https://nsearchives.nseindia.com/content/circulars/CMTR74969.zip) | Owner | `b6bfea1a5acad4a33019ff722ae04d280cf8af11dfa98e423f75d870969ffebc` |
| N2 | [NSE pre-open FAQ](https://www.nseindia.com/static/trade/continuous-markets-FAQs), version 1.0, July 2026 | Owner | `c3750bc4e69cd5436803982351afb90a8428afe8c0e1df21829e2b6b2a7b97c6` |
| N3 | [NSE/CMTR/77754, 3 Dec 2026](https://nsearchives.nseindia.com/content/circulars/CMTR77754.pdf) | Assistant | |
| B1 | [BSE notice 20261117-35](https://www.bseindia.com/downloads/UploadDocs/Notices/20261117-35/20261117-35.pdf) | Owner | `8cb496c988df7c79f5da49715172ca30efb598276fb8a5c882504bb7646abdba` |

Also read: [NSE/CMTR/73362](https://nsearchives.nseindia.com/content/circulars/CMTR73362.pdf) (auction rules),
[NSE/CMTR/75479](https://nsearchives.nseindia.com/content/circulars/CMTR75479.pdf) (3 Aug go-live).

Page pictures: [SEBI circular list](2026-12-30_sebi_list.png), [NSE FAQ page](2026-12-30_nse_faq_page.png).
The PDF files themselves are not copied here; the hashes identify the exact files read.

## Known future change
From 2027-02-08, unfilled iceberg orders move into the auction differently (S2, para 4.8 and 6.2). Session times do not change.

## Not proved yet
- When the 09:00 to 09:08 pre-open started.
- Cash market open and close before 2026-08-03.
- Close of stocks without an auction from 2026-08-03 to 2026-12-06.
- Derivatives pre-open and open times, and derivatives close before 2026-08-03.
- BSE's own pre-open notice.
- Holidays and special sessions.
- NSE 15:30 to 15:31 and 15:40 to 15:50 (no rows in the table yet).
