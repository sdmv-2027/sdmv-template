# Data dictionary: running_summary.csv

**Source:** Wyvern running club platform export (synthetic). **One row =** one uploaded run file.
**Rows:** ____ **Period:** ____ to ____ **Written by:** ____ **Date:** ____

| Field | Type | Unit | Valid range or values | Meaning | Known issues |
| --- | --- | --- | --- | --- | --- |
| run_id | text | – | X0001 upwards, unique | One uploaded file | Duplicate uploads get a new id with identical content |
| runner | text | – | R0001–R0160 | Club membership number; joins `runners.csv` | |
| date | | | | | |
| device | | | | | |
| distance_km | | | | | |
| duration | | | | | |
| avg_pace | | | | | |
| avg_hr_bpm | | | | | |
| cadence_spm | | | | | |
| uploaded | | | | | |

## Fitness for purpose

In three or four sentences: what could this data reliably be used for, and what should it not be used for without fixing first?
