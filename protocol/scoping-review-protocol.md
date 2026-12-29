# BackBone: does vertebral shape predict trunk muscle size? Protocol for a scoping review

**Author:** Sidharth Sreedar, sole author. The idea, question and study plan are his own.
**Version:** 1.0, 27 December 2026
**Registered:** 28 December 2026, [osf.io/sahf9](https://osf.io/sahf9)
**Funding:** none. **Reporting guide:** [PRISMA-ScR](https://doi.org/10.7326/M18-0850).

## Status: read this first

This protocol was written after a first pass of searching, screening and reading. It is therefore **not** a prospective registration, and the final paper must say so.

- **Already done (first pass, 24-27 December 2026):** the searches in [search-strategies.md](search-strategies.md), one round of screening, and data extraction for 135 studies. An AI assistant (Claude, Anthropic) did the screening and extraction. A person has not yet checked those decisions in full.
- **Still to do, under this protocol:** rerun the searches, screen every record by hand, check every extracted value against its paper, and write up.

The first-pass files are kept unchanged in [review/](../review/) so that any change made later can be seen.

## Why this review

Muscle loss is hard to judge in one person without knowing how much muscle to expect. Age, sex, height and weight give part of the answer. A person's own vertebrae might add more, because bone and muscle develop under shared loads and genes. The first pass found no study that tested whether the 3D shape of the vertebrae predicts trunk muscle size. A scoping review suits this question because the evidence is spread over anatomy, radiology and biomechanics, and uses different measures.

## Questions

**Main question:** in healthy adults, how much of trunk muscle size is explained by age, sex, height, weight, vertebral size and vertebral shape, and does shape add anything beyond the rest?

| Step | What the review maps |
|---|---|
| 1 | Age and sex |
| 2 | Height and weight, including height² and height × mass |
| 3 | Vertebral size and spine length |
| 4 | Lumbar curve and vertebral position |
| 5 | Vertebral shape |

**Second questions:**

1. Do these links differ by age, sex, ancestry or body size?
2. How accurately can ordinary X-rays recover 3D vertebral shape, and has that been used to estimate muscle size?

## What counts

| | Include | Exclude |
|---|---|---|
| **People** | Adults 18 and over. Healthy or general adults are the main group. Studies mostly over 60, and patients, are reported separately | Children only. Animals |
| **Muscle** | Size of a named trunk muscle or muscle group (volume, area or thickness) from MRI, CT or ultrasound | Fat content, density or strength alone. Whole-muscle area at one level is kept as background |
| **Comparison** | At least one step above compared with muscle size | No comparison with muscle size |
| **Patients** | Only if vertebral size or shape was compared with muscle, or measured beside it | Patient studies with no vertebral measure |
| **X-ray studies** | 3D vertebral shape rebuilt from X-ray with an error reported, or muscle size estimated from X-ray | Position or alignment only |
| **Type** | Journal papers, preprints and conference abstracts, any language, any year | Reviews (used to find studies), editorials |

A few studies of other body regions that test the same idea (jaw, hip, thigh, leg) are kept as related evidence and not counted in the main answer.

## Search

PubMed, Scopus, Web of Science Core Collection and Embase. Exact strings are in [search-strategies.md](search-strategies.md). Reference lists and papers citing the closest studies will also be checked, along with preprints.

**Before the final search:** close the three gaps listed in that file, and ask a librarian to check the strings. Then run every string in every database on one date.

## Screening

*Steps 2 and 5 changed on 29 December 2026. See [Changes from this protocol](#changes-from-this-protocol).*

1. Remove duplicates by DOI, then by title.
2. The author screens every title and abstract by hand against the table above, with the first-pass decision hidden.
3. The author reads the full paper of every record that passes.
4. Where the author and the first pass disagree on a record, the author reads the full paper before deciding, and logs the reason.
5. At least two weeks after finishing, the author rescreens a random 20% of titles and abstracts without seeing the earlier decisions. Percent agreement and Cohen's kappa are reported. If agreement is under 90%, the criteria are clarified and every record is screened again.

**Main limitation:** one person does all the screening. Single screening misses more studies than double screening, and agreeing with yourself is weaker evidence than two people agreeing. JBI guidance asks for at least two reviewers, so this review does not claim to follow JBI methods in full. The AI first pass is a cross-check, not a second reviewer. The paper will say all of this.

## Data taken from each study

Reference, group, number of people, age range, scan type, muscles, how size was measured, plan step, main result, key number, adjustment for other factors, whether it was tested in new people, overlap with other studies, and how deeply it was read.

The author checks every first-pass value against the full paper, then checks a random 10% of studies again at least two weeks later. Conference abstracts, and papers that can't be obtained in full, are marked as such.

## Putting it together

- Results are described for each step, with healthy adults first. Results from men and women separately are shown apart from pooled results, because sex explains much of the pooled difference.
- Numbers are not pooled. Studies differ too much in muscle, level and method.
- Studies that share people are flagged and not counted twice.
- No formal risk-of-bias score is planned, which is usual for scoping reviews. Study limits are listed in the table.
- A finding of "no study found" is reported as the result of these searches, not as proof that none exists.

## AI use

Claude (Anthropic) was used for first-pass searching, screening, extraction, analysis code and drafting help. It is not an author. The author checks all of it and is responsible for the final text. The paper will describe this in the Methods.

## Conflicts of interest

No funding or financial conflicts. The author did not write any of the studies found in the first pass. The author is a research intern in the Stanford group that produced one likely included preprint ([Kaptan 2026](https://doi.org/10.64898/2026.06.19.26356062)). That group has no role in this project.

## Changes from this protocol

Any change after registration will be dated and explained here and in the paper.

| Date | Change | Reason |
|---|---|---|
| 28 December 2026 | Wrote the [final search strategies](final-search-strategies.md). Added search E (lumbar curve). Wrote versions of B, C and D for the databases where they had not been run. | Closes the three gaps listed in the registered search strategies. |
| 28 December 2026 | Added two searches that were not in the registered plan: F (trunk muscle in population studies) and G (vertebral size and any muscle). | In a PubMed test, searches A to D missed 16 of 113 known studies. With E, F and G, 6 are missed. |
| 29 December 2026 | Added search H (vertebral parts, muscle attachments and muscle size). | [Study 1](../plan/study-plan.md) will now measure each part of the vertebra, so the review needs to find studies that did this. In a PubMed test it added 153 records. |
| 29 December 2026 | Changed the title and abstract screening (steps 2 and 5 under Screening). Claude (Anthropic) will screen every record in two separate passes, the second without seeing the first. A record is excluded only if both passes exclude it. The author checks every record that is kept or marked unsure, plus a random 300 of the excluded ones. If any of the 300 was wrongly excluded, the criteria are clarified, all excluded records are screened again, and a new random 300 is checked. This replaces the author screening every record by hand and rescreening 20% later. The author still reads the full papers, makes every final decision and checks every extracted value. | One person cannot screen every record by hand in the time available. If none of the 300 is wrong, the share of wrongly excluded records is unlikely to be above about 1%. The author remains responsible, and the paper will report the tool, version, dates and check results, as the [Cochrane, Campbell, JBI and CEE statement](https://doi.org/10.1186/s13750-025-00374-5) asks. Decided before the final search was run. |
| 29 December 2026 | Added study funding to the data taken from each study. | PRISMA-ScR item 22 asks for it. |
