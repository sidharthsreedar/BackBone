# Review data

**First pass only.** An AI assistant did this screening and extraction in December 2026. It still needs a full check by a person, so do not cite numbers from these files without opening the paper.

| File | Rows | What it holds |
|---|---|---|
| [`STUDIES.md`](STUDIES.md) | 135 | The studies in readable form, grouped by model |
| `studies.csv` | 135 | The full table, one study per row |
| `dois.txt` | 130 | DOIs, ready to paste into Zotero |
| `screening_main.csv` | 997 | Decisions for the main search |
| `screening_xray.csv` | 466 | Decisions for the X-ray to 3D search |
| `screening_extra.csv` | 566 | Decisions for the two extra PubMed searches |
| `screening_parts.csv` | 453 | Decisions for the trial search on the parts of the vertebra |
| [`search-flowcharts.md`](search-flowcharts.md) | | A flowchart of the records for each question |

## Where the 135 came from

| Source | Studies |
|---|---|
| Main search | 68 |
| X-ray search | 26 |
| Extra searches | 23 |
| Found elsewhere: unmerged Embase abstracts, reference lists, web searches | 18 |

## How much has been read

| `reading_depth` | Studies | Meaning |
|---|---|---|
| Full text | 75 | Methods, results and tables checked in the paper's own text |
| Full text (summary) | 27 | Checked through an automatic summary of the full paper |
| Abstract, or first page only | 29 | Full paper not seen yet |
| Conference abstract | 4 | No full paper exists |

## Columns in `studies.csv`

- `group`: healthy or general adults, mostly over 60, patients, related evidence (other body regions), or X-ray studies
- `plan_step`: which model in the [study plan](../plan/study-plan.md) the study speaks to. M1 age and sex, M2 height and weight, M3 vertebral size, M4 curve and position, M5 shape
- `key_number`: the main result as reported. Values worked out here are labelled
- `notes`: limits, overlap with other studies, and corrections

Some studies share people (for example Framingham, UK Biobank and the Michigan donor papers), so do not add up the `people` column.
