<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/lumbar-spin-dark.gif">
  <img src="assets/lumbar-spin-light.gif" alt="The average lumbar spine of 96 people turning, with and without its muscles" width="520">
</picture>

# BackBone

**Does the 3D shape of your vertebrae predict how much trunk muscle you should have?**

[Findings](pilot/RESULTS.md) · [All 100 people in 3D](pilot/PEOPLE.md) · [Turn the spine yourself](assets/lumbar-spine-and-muscles.stl) · [Study plan](plan/study-plan.md) · [135 studies](review/STUDIES.md) · [Review protocol](protocol/scoping-review-protocol.md) · [The idea](plan/ideas.md)

<sub>The average L1 to L5 of 96 healthy adults, with the four trunk muscles this project measures (averaged from 91 of them).</sub>

</div>

---

A scan can show how much muscle someone has. It can't show how much they *should* have. Age, sex, height and weight give part of the answer, and two people who match on all four can still carry very different amounts of muscle.

BackBone asks whether a person's own lumbar vertebrae can fill in part of that gap.

An independent, unfunded project by Sidharth Sreedar. **Early stage: nothing here has been peer reviewed.**

## What we have found so far

100 healthy volunteers aged 22-88 were measured in 3D from L1 to L5. 96 are used. The other four have four or six lumbar vertebrae instead of five. **All of this is exploratory.**

### 1. Body size explains most of it. Bone size adds little.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="pilot/results/explained-dark.png">
  <img src="pilot/results/explained-light.png" alt="Percent of the difference in each muscle explained by age and sex, then height and weight, then bone size and spine length" width="760">
</picture>

</div>

- Age, sex, height and weight explain 80% of the difference in total muscle between people.
- Bone size and spine length add 4 points. Once muscle is divided by spine length, they add 1.
- **Half of multifidus is still unexplained**, the most of any muscle. That is where shape has the most room.

### 2. Part by part: lamina width stands out

Every vertebra was split into seven parts, and each part was compared with each muscle **on top of body size and overall bone size**.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="pilot/results/parts-dark.png">
  <img src="pilot/results/parts-light.png" alt="Left: the link between every part and every muscle. Right: lamina width against multifidus volume" width="860">
</picture>

<sub>Left: partial correlations. Volumes are summed over L1 to L5, lengths and widths are averaged. 0 means no link. Right: each dot is one person.</sub>

</div>

- **None of the eight main pairs planned in advance passed** after correcting for eight tests.
- **People with a wider lamina have a larger multifidus:** 0.40 (95% interval 0.21 to 0.56), in women and in men. Multifidus is the only one of the four muscles that attaches to the lamina. Psoas, at the front of the spine, shows nothing (-0.05).
- Lamina width was a secondary measure, so **it has to show up again in new people** before it counts.

### 3. Within one sex, much less is explained

In 2,171 healthy kidney donor candidates from Michigan, age, sex, height and weight explained 82% of trunk muscle area on one slice. Most of that is the difference between men and women. Within women it was 40%, and within men 38%. [All the statistics](analysis/README.md).

**Next:** full 3D shape in the same 96 people. [Every number, check and limit is here](pilot/RESULTS.md).

## The average vertebrae

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/vertebrae-spin-dark.gif">
  <img src="assets/vertebrae-spin-light.gif" alt="The average L1, L2, L3, L4 and L5 turning side by side" width="860">
</picture>

Turn one yourself: [L1](assets/L1.stl) · [L2](assets/L2.stl) · [L3](assets/L3.stl) · [L4](assets/L4.stl) · [L5](assets/L5.stl) · [all five](assets/lumbar-spine.stl) · [with the muscles](assets/lumbar-spine-and-muscles.stl)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/parts-spin-dark.gif">
  <img src="assets/parts-spin-light.gif" alt="The average L3 turning, with its seven parts in different colors" width="460">
</picture>

<sub>The seven parts, on the average L3.</sub>

</div>

Each one is the average of 96 real vertebrae. [How they were made](pilot/3d/README.md).

## The 100 people

<div align="center">

<a href="pilot/PEOPLE.md"><img src="pilot/people/wall.jpg" alt="The lumbar spines of 100 people in 3D" width="860"></a>

**[See every person: their scan next to their 3D spine](pilot/PEOPLE.md)**

</div>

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
- [x] Average the vertebrae and muscles, and [show all 100 people in 3D](pilot/PEOPLE.md), 1 January 2027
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
| [`pilot/`](pilot/) | Notebooks that measure vertebrae and trunk muscles from public CT scans, the [findings](pilot/RESULTS.md), [all 100 people](pilot/PEOPLE.md), and the [3D scripts](pilot/3d/README.md) |
| [`assets/`](assets/) | The average vertebrae and muscles in 3D |

## Run the analysis

1. Download `derstine_sma_reference_2024.csv` from the [Michigan dataset page](https://doi.org/10.7302/ccds-9q38).
2. Run:

```bash
pip install -r requirements.txt
python analysis/models_1_2.py path/to/derstine_sma_reference_2024.csv
python analysis/michigan_statistics.py path/to/derstine_sma_reference_2024.csv
```

The pilot runs in [Google Colab](pilot/README.md). `python pilot/charts.py` redraws the charts on this page.

## Data and AI use

- **No raw scans are stored here.** The pictures and 3D shapes come from [Hinge 2026](https://doi.org/10.1038/s41597-026-08157-4), a public dataset of healthy volunteers shared under CC BY 4.0. They were cropped, colored and rebuilt in 3D for this project. The Michigan data belong to their authors ([Derstine 2024](https://doi.org/10.1038/s41598-024-71613-x)) and are licensed CC BY-NC 4.0.
- **New Mexico scans will never be uploaded, and neither will pictures of them.** Their data use agreement does not allow it.
- **AI use.** Described in the [protocol](protocol/scoping-review-protocol.md#ai-use).

## License

Code is under the [MIT License](LICENSE). Text and review tables are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Results in `analysis/results/` come from CC BY-NC 4.0 data, so use them for non-commercial purposes only. The 3D shapes in `assets/` and the pictures in `pilot/people/` are made from [Hinge 2026](https://doi.org/10.1038/s41597-026-08157-4) and shared under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
