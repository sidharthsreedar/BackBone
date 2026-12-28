# OSF form, ready to paste

**Title:** BackBone: does vertebral shape predict trunk muscle size? A scoping review

Answers for the OSF template **Generalized Systematic Review Registration**, in the same order as the form. Only the end date is left to fill in. Attach `scoping-review-protocol.md` and `search-strategies.md` (as PDFs) to the registration.

**OSF registrations can't be edited after you submit.** Read every answer once before you do.

## Review Methods

**1. Type of review**

Scoping review with one reviewer, reported with PRISMA-ScR. It draws on JBI guidance but does not meet its requirement for two reviewers.

**2. Review stages**

Search, screening, extraction, synthesis.

**3. Current review stage**

A first pass of search, screening and extraction is finished (24-27 December 2026). It was done with an AI assistant and has not been fully checked by a person. The final search, manual screening, manual checking of extraction, and synthesis have not started. This is not a prospective registration.

**4. Start date**

24 December 2026 (actual).

**5. End date**

**[FILL IN: your target date]**

**6. Background**

Muscle loss is hard to judge in one person without knowing how much muscle to expect. Age, sex, height and weight give part of the answer. Vertebral size or shape might add more. The first pass found no study testing whether 3D vertebral shape predicts trunk muscle size, so this review maps what is known at each step leading up to that question.

**7. Primary research question(s)**

In healthy adults, how much of trunk muscle size is explained by age, sex, height, weight, vertebral size and vertebral shape, and does shape add anything beyond the rest?

**8. Secondary research question(s)**

1. Do these links differ by age, sex, ancestry or body size? 2. How accurately can ordinary X-rays recover 3D vertebral shape, and has that been used to estimate muscle size?

**9. Expectations / hypotheses**

From the first pass: sex and weight explain most of what is known, vertebral size adds little once body size is counted, and no study has tested 3D shape. These expectations come from data already seen.

**10. Dependent variable(s) / outcome(s) / main variables**

Size of a named trunk muscle or muscle group: volume, cross-sectional area or thickness, from MRI, CT or ultrasound. For X-ray studies: error in rebuilt vertebral shape, or accuracy of estimated muscle size.

**11. Independent variable(s) / intervention(s) / treatment(s)**

Age, sex, height, weight, height squared, height x mass, vertebral size, spine length, lumbar curve, vertebral position, vertebral shape. No interventions.

**12. Additional variable(s) / covariate(s)**

Ancestry, spine level, scan type, body position, physical activity where reported.

**13. Software**

Spreadsheets for screening and extraction. Python for removing duplicates. Claude (Anthropic) for the first pass.

**14. Funding**

None.

**15. Conflicts of interest**

No financial conflicts. The author is a research intern in the Stanford group that produced one likely included preprint (Kaptan 2026, 10.64898/2026.06.19.26356062). That group has no role in this project.

**16. Overlapping authorships**

None. The author did not write any of the 135 studies found in the first pass.

## Search Strategy

**17. Databases**

PubMed, Scopus, Web of Science Core Collection, Embase.

**18. Interfaces**

pubmed.ncbi.nlm.nih.gov, scopus.com, webofscience.com, embase.com.

**19. Grey literature**

Preprints and conference abstracts returned by the databases, plus Europe PMC for preprints. Theses are used where the published paper can't be obtained.

**20. Inclusion and exclusion criteria**

See "What counts" in the attached protocol (population, concept, context).

**21. Query strings**

See the attached search-strategies.md.

**22. Search validation procedure**

Each string is checked against a list of known relevant papers. In the first pass, the trimmed PubMed string found 15 of 16. A librarian will be asked to check the strings before the final search.

**23. Other search strategies**

Reference lists of included studies, and papers citing the closest ones.

**24. Procedures to contact authors**

Authors may be emailed once for a paper that can't be obtained or a result that is unclear.

**25. Results of contacting authors**

Reported in the notes column of the data table.

**26. Search expiration and repetition**

All searches will be rerun once, on one date, before manual screening. Repeated if more than 12 months pass before submission.

**27. Search strategy justification**

Four databases cover medicine, biomechanics and engineering. Separate strings are used because no single string found body-size, vertebral and X-ray studies together.

**28. Miscellaneous search strategy details**

Known gaps to close first: the X-ray string has not been run in Web of Science or Embase, two strings have been run in PubMed only, and no string targets spine curve.

## Screening

**29. Screening stages**

Duplicates removed by DOI, then title. Title and abstract screening by a person. Full-text screening by a person. An AI first pass already exists and is used only to find disagreements.

**30. Screened fields / blinding**

Title, abstract, authors, year and journal are visible. The first-pass decision is hidden. The author has already seen the first-pass list of included studies, so this is not truly blind.

**31. Used exclusion criteria**

See "What counts" in the attached protocol.

**32. Screener instructions**

The criteria table in the attached protocol.

**33. Screening reliability**

One person, the author, screens everything. At least two weeks after finishing, the author rescreens a random 20% of titles and abstracts without seeing the earlier decisions. Percent agreement and Cohen's kappa are reported. This measures consistency, not agreement between two people.

**34. Screening reconciliation procedure**

Where the author and the AI first pass disagree, the author reads the full paper before deciding and logs the reason. If agreement on the rescreened 20% is under 90%, the criteria are clarified and every record is screened again.

**35. Sampling and sample size**

All eligible studies are kept. No minimum number.

**36. Screening procedure justification**

This is an unfunded single-author project, so one person screens. Single screening misses more studies than double screening. The rescreened sample and the cross-check against the first pass reduce that risk but do not remove it. It will be reported as a main limitation.

**37. Data management and sharing**

All decisions are shared as CSV files on GitHub, with an archived copy and DOI on Zenodo at submission.

**38. Miscellaneous screening details**

None.

## Extraction

**39. Entities to extract**

Reference, group, number of people, ages, scan type, muscles, how size was measured, plan step, main finding, key number, adjustment, testing in new people, shared participants, reading depth, notes.

**40. Extraction stages**

First pass by AI (done). Every value then checked by the author against the full paper.

**41. Extractor instructions**

Column definitions are in review/README.md.

**42. Extractor masking**

None.

**43. Extraction reliability**

The author checks all values, then checks a random 10% of included studies again at least two weeks later.

**44. Extraction reconciliation procedure**

Return to the paper. The value printed there is used, and the change is logged.

**45. Extraction procedure justification**

The columns follow the five steps of the planned imaging study that this review prepares for.

**46. Data management and sharing**

Same as screening.

**47. Miscellaneous extraction details**

Papers known only from an abstract are labelled and not used for key conclusions.

## Synthesis and Quality Assessment

**48. Planned data transformations**

r converted to r squared where useful, and labelled as calculated here.

**49. Missing data**

Reported as missing. Not estimated.

**50. Data validation**

Retractions and corrections checked for every included paper before submission. Odd values checked against the paper.

**51. Quality assessment**

No formal risk-of-bias score, as is usual for scoping reviews. Study limits are listed in the table.

**52. Synthesis plan**

Description by step, healthy adults first. Within-sex results are shown apart from pooled results. No meta-analysis.

**53. Criteria for conclusions / inference criteria**

No statistical threshold. A step is called well supported only if several separate groups of people agree.

**54. Synthesist blinding**

None.

**55. Synthesis reliability**

One person.

**56. Synthesis reconciliation procedure**

Not applicable.

**57. Publication bias analyses**

None planned. Conference abstracts and preprints are included to reduce it.

**58. Sensitivity analyses / robustness checks**

Main conclusions are checked again using only studies read in full, and only healthy adults aged 20-60.

**59. Synthesis procedure justification**

Studies differ too much in muscle, level and method to pool.

**60. Synthesis data management and sharing**

Tables and code are on GitHub, with an archived copy on Zenodo.

**61. Miscellaneous synthesis details**

The related analysis of the Michigan dataset in analysis/ is original data analysis, not part of this review.
