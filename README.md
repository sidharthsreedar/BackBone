<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/l3-spin-dark.gif">
  <img src="assets/l3-spin-light.gif" alt="A third lumbar vertebra turning slowly" width="440">
</picture>

# BackBone

**Does the 3D shape of your vertebrae predict how much trunk muscle you should have?**

[The idea](plan/ideas.md) · [Study plan](plan/study-plan.md) · [135 studies](review/STUDIES.md) · [Pilot findings](pilot/RESULTS.md) · [Michigan statistics](analysis/README.md) · [Review protocol](protocol/scoping-review-protocol.md) · [Turn the bone yourself](assets/L3.stl)

</div>

---

A scan can show how much muscle someone has. It can't show how much they *should* have. Age, sex, height and weight give part of the answer, and two people who match on all four can still carry very different amounts of muscle.

BackBone asks whether a person's own lumbar vertebrae can fill in part of that gap.

An independent, unfunded project by Sidharth Sreedar. **Early stage: nothing here has been peer reviewed.**

## The question, one step at a time

Each model adds one thing to the last, and is tested on people it has not seen.

| Model | Adds | What is known so far |
|---|---|---|
| 1 | Age, sex | Sex matters a lot. Age matters little before about 60 |
| 2 | Height, weight | Weight does most of the work. Much less is explained within one sex |
| 3 | Vertebral size, spine length | Little sign that it adds anything beyond body size, [in our pilot too](pilot/RESULTS.md) |
| 4 | Lumbar curve, vertebral position | Studies disagree |
| **5** | **3D vertebral shape** | **No study found** |

If shape adds nothing, that is a result too, and it will be reported.

## First result: Michigan, one slice

How much of the difference in L3 trunk muscle area is explained, in 2,171 healthy kidney donor candidates aged 20-60:

| Model | Everyone | Women | Men |
|---|---|---|---|
| 1: age, sex | 73% | 5% | 1% |
| 2: height, weight added | 82% | 40% | 38% |

<img src="analysis/results/models_1_2.png" alt="Muscle area explained by each model, for everyone, women and men" width="620">

**The 82% is mostly the difference between men and women.** Within one sex, about 60% is still unexplained. That is the room vertebral shape has to work with. Height² and height × mass did no better than plain height and weight.

This is all trunk muscle on one slice, not back muscle volume, and the dataset has no bone measurements. [All the statistics are here](analysis/README.md).

## Second result: our pilot, whole lumbar spine

Vertebrae and trunk muscles from L1 to L5, measured in 3D in 96 of 100 healthy volunteers aged 22-88. The other four have four or six lumbar vertebrae instead of five. Percent of the difference in muscle volume explained in people the model had not seen:

| Model | Multifidus | Erector spinae | Psoas | Quadratus lumborum | All four |
|---|---|---|---|---|---|
| 1: age, sex | 37% | 57% | 72% | 61% | 69% |
| 2: height, weight added | 49% | 69% | 77% | 71% | 80% |
| 3: bone volume, spine length added | 50% | 72% | 79% | 73% | 84% |

**Bone size adds little.** Once muscle is divided by spine length, its gain falls from 4 points to 1. Multifidus is the least explained, so it has the most room left for shape.

**Part by part:** each vertebra was also split into seven parts. None of the eight planned main pairs of a part and a muscle passed. **Lamina width**, a secondary measure, went with multifidus size beyond body and bone size (partial correlation 0.40, 95% interval 0.20 to 0.56), in women and in men. It has to be tested in new people.

This is exploratory, the intervals are wide, and full 3D shape has not been tested yet. [Full findings and checks](pilot/RESULTS.md).

## The literature so far

135 studies from PubMed, Scopus, Web of Science and Embase, [grouped by the model they speak to](review/STUDIES.md). The closest to this idea:

| Study | What they did | What they left open |
|---|---|---|
| [Ashjaee 2026](https://doi.org/10.1007/s00586-026-09878-1) | Predicted trunk muscle force and path from the center point of each vertebra | Shape was not an input |
| [Riem 2026](https://doi.org/10.1152/japplphysiol.00772.2025) | Bone volume beat height × mass for most of 70 muscles | Back muscles were paired with the ribs, not the vertebrae. No shape |
| [Xu 2016](https://doi.org/10.3233/BMR-160661) | The side with the more front-facing facet joint had 10% smaller multifidus | One angle, in back pain patients |
| [Sella-Tunis 2018](https://doi.org/10.1038/s41598-018-24293-3) | Bone shape tracked muscle size after removing bone size | In the jaw |

## Roadmap

- [x] First-pass literature search, December 2026
- [x] Models 1 and 2 on a public dataset
- [x] [Scoping review registered on OSF](https://osf.io/sahf9), 28 December 2026

**Scoping review**

- [x] Trial search on [the parts of the vertebra](plan/vertebral-parts.md) in four databases, 29 December 2026. No study found measured every part against each trunk muscle
- [ ] Librarian check of the [final search strings](protocol/final-search-strategies.md) (A to G sent 28 December 2026, H sent 29 December 2026)
- [x] First draft of the introduction and methods, 29 December 2026 ([checklists](manuscript/checklists.md))
- [ ] Final search in all four databases on one day
- [ ] Screening by Claude in two passes, then checked by hand ([how](protocol/scoping-review-protocol.md#changes-from-this-protocol))
- [ ] Every extracted number checked by hand against its paper
- [ ] Scoping review preprint and journal submission

**Pilot and studies**

- [x] [Pilot notebook](pilot/) works on a first person, 29 December 2026
- [x] Account approved for the [New Mexico Decedent Image Database](https://nmdid.unm.edu/)
- [x] Measure vertebrae and trunk muscles in 100 healthy volunteers, 31 December 2026
- [x] Check the outlines and run models 1 to 3 ([findings](pilot/RESULTS.md))
- [x] Sort out six mislabeled spines, 1 January 2027: two fixed, four have [four or six lumbar vertebrae](pilot/RESULTS.md#four-people-with-a-different-number-of-lumbar-vertebrae). 96 of 100 are used
- [x] Count the lumbar vertebrae in everyone, 1 January 2027: [96 of 100 have five](pilot/results/vertebra_count.csv)
- [ ] Post the measurements for each person
- [x] Second pass: split each vertebra into [seven parts](plan/vertebral-parts.md) and compare every part with each trunk muscle, 1 January 2027 ([result](pilot/RESULTS.md#the-seven-parts-of-the-vertebra))
- [ ] First look: does vertebral shape add anything in these 100? This is exploratory, not the final test.
- [ ] Register Study 1 on OSF, with the model and the test fixed in advance
- [ ] **Study 1:** test the fixed model in about 400 new adults
- [ ] **Study 2:** does it hold across age, sex, ancestry and body size?
- [ ] **Study 3:** how much can an ordinary X-ray recover?

## What is in here

| Folder | Contents |
|---|---|
| [`plan/`](plan/) | [The idea and where it could go](plan/ideas.md), the [plan for the three studies](plan/study-plan.md), and [the parts of the vertebra](plan/vertebral-parts.md) |
| [`review/`](review/) | [The 135 studies](review/STUDIES.md), [search flowcharts](review/search-flowcharts.md), a DOI list for Zotero, and every screening decision |
| [`protocol/`](protocol/) | Scoping review protocol ([registered on OSF](https://osf.io/sahf9)), first-pass and [final](protocol/final-search-strategies.md) search strings, OSF form answers |
| [`manuscript/`](manuscript/) | Reporting checklist and journal rules for the scoping review |
| [`analysis/`](analysis/) | Michigan statistics, code and results |
| [`pilot/`](pilot/) | Colab notebook that measures vertebrae and trunk muscles from public CT scans, and the [findings](pilot/RESULTS.md) |
| [`assets/`](assets/) | The 3D vertebra |

## Run the analysis

1. Download `derstine_sma_reference_2024.csv` from the [Michigan dataset page](https://doi.org/10.7302/ccds-9q38).
2. Run:

```bash
pip install -r requirements.txt
python analysis/models_1_2.py path/to/derstine_sma_reference_2024.csv
python analysis/michigan_statistics.py path/to/derstine_sma_reference_2024.csv
```

The pilot runs in [Google Colab](pilot/README.md). `python pilot/first_look.py` redraws its chart.

## Data and AI use

- **No scans or personal data are stored here.** The Michigan data belong to their authors ([Derstine 2024](https://doi.org/10.1038/s41598-024-71613-x)) and are licensed CC BY-NC 4.0. The pilot scans are from [Hinge 2026](https://doi.org/10.1038/s41597-026-08157-4), CC BY 4.0. New Mexico scans will never be uploaded, because its data use agreement does not allow sharing them.
- **AI use.** Described in the [protocol](protocol/scoping-review-protocol.md#ai-use).

## License

Code is under the [MIT License](LICENSE). Text and review tables are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Results in `analysis/results/` come from CC BY-NC 4.0 data, so use them for non-commercial purposes only. The vertebra in `assets/` is from [BodyParts3D](https://doi.org/10.1093/nar/gkn613), © The Database Center for Life Science, licensed under [CC Attribution-Share Alike 2.1 Japan](https://creativecommons.org/licenses/by-sa/2.1/jp/).
