# Pilot findings

Updated 1 January 2027. **Exploratory: nothing here was registered in advance or peer reviewed.**

**[See all 100 people: each scan next to its 3D reconstruction](PEOPLE.md)**

**In short:** age, sex, height and weight already explain about 80% of the difference in trunk muscle volume between these people. Bone size and spine length add little. Of the parts of the vertebra, none of the eight planned main pairs passed. Lamina width, a secondary measure, goes with multifidus size and needs testing in new people. Full 3D shape has not been tested yet.

## Who was measured

100 healthy volunteers from Denmark ([Hinge 2026](https://doi.org/10.1038/s41597-026-08157-4), CC BY 4.0). All 100 scans were measured and none failed. **96 are used here.** The other four do not have five lumbar vertebrae ([see below](#four-people-with-a-different-number-of-lumbar-vertebrae)).

Mean (SD):

| | Women | Men |
|---|---|---|
| People | 48 | 48 |
| Age, years | 50.5 (18.6) | 51.8 (17.6) |
| Height, m | 1.70 (0.06) | 1.82 (0.07) |
| Weight, kg | 72.4 (15.2) | 81.1 (10.9) |
| L1-L5 bone volume, cm³ | 279 (40) | 348 (39) |
| L1-L5 length, mm | 136 (7) | 143 (7) |
| Multifidus, cm³ | 215 (24) | 255 (31) |
| Erector spinae, cm³ | 520 (77) | 688 (110) |
| Psoas, cm³ | 226 (45) | 367 (66) |
| Quadratus lumborum, cm³ | 73 (20) | 109 (28) |
| All four muscles, cm³ | 1,034 (145) | 1,418 (202) |

Ages run from 22 to 88. Muscle is counted from the top of L1 to the bottom of L5, left and right together.

## How much each model explains

Percent of the difference in muscle volume explained, in people the model had not seen (95% interval). 96 people.

| Muscle | 1: age, sex | 2: + height, weight | 3: + bone volume, spine length |
|---|---|---|---|
| Multifidus | 37 (19-49) | 49 (26-62) | 50 (23-63) |
| Erector spinae | 57 (39-67) | 69 (52-78) | 72 (56-81) |
| Psoas | 72 (61-80) | 77 (66-84) | 79 (68-86) |
| Quadratus lumborum | 61 (46-71) | 71 (59-79) | 73 (60-80) |
| **All four** | **69 (56-77)** | **80 (71-86)** | **84 (75-88)** |

<img src="results/models.png" alt="Percent of muscle size explained by models 1, 2 and 3 for each muscle, as volume and as volume divided by spine length" width="760">

## What stands out

1. **Body size sets a high bar.** Model 2 explains 80% for all four muscles together, close to the [82% in 2,171 kidney donor candidates](../analysis/README.md), which used muscle area on one slice.
2. **Bone size adds little.** Model 3 gains 4 points for muscle volume (95% interval -1 to 10). Part of that is built in: muscle is counted between L1 and L5, so a longer spine includes more muscle. Divide muscle volume by spine length and the gain falls to 1 point (77% to 78%, interval -4 to 6).
3. **Multifidus is the least explained.** About half of the difference in its volume is left over, more than for any other muscle here.
4. **Within one sex, more is left over.** Model 2 explains 49% in women (-2 to 70) and 65% in men (39 to 78). With 48 people in each group, these intervals are too wide to compare the sexes.

## The seven parts of the vertebra

Every vertebra from L1 to L5 was split into [seven parts](../plan/vertebral-parts.md) in the same 96 people. Each part was then compared with each muscle, **on top of age, sex, height, weight, total vertebral volume and L1-L5 length**. The plan was [written before any part was measured](../plan/study-plan.md).

![Partial correlations of the parts with the muscles, and lamina width against multifidus volume](results/parts.png)

1. **None of the eight main pairs passed.** The closest were the vertebral body with psoas (partial correlation 0.22, p = 0.04) and the superior articular processes with multifidus (0.21, p = 0.05). After correcting for eight tests, both are p = 0.3. None improved prediction in held-out people by more than about 1 point.
2. **Lamina width goes with multifidus size.** Partial correlation 0.40 (0.21 to 0.56), p = 0.0001, or p = 0.001 after correcting for the 12 length and width tests. A lamina 1 mm wider than expected went with about 4 cm³ more multifidus (the average is 235 cm³). In held-out people, multifidus explained rose from 50% to 57%, but the interval for that gain includes zero (-2 to 21 points).
   - It is similar in women (0.38) and men (0.39), using ranks (0.39), without three unusual spines (0.40), and after adding whole-vertebra width (0.35). It is there at L2 to L5, but not clearly at L1.
   - One man (sub-029) has both a narrow lamina and a small multifidus for his size. Without him it is weaker but still there: 0.33 (0.13 to 0.51).
   - [Stokes 2005](https://doi.org/10.1016/j.math.2004.08.013) also linked lamina width with multifidus, by ultrasound in other people.
   - **The other three muscles:** erector spinae 0.26 (0.06 to 0.45), quadratus lumborum 0.15 (-0.06 to 0.35), psoas -0.05 (-0.26 to 0.15). Of the four, only multifidus attaches to the lamina. Once multifidus is accounted for, erector spinae drops to 0.12 (-0.10 to 0.32). The link is stronger for multifidus than for psoas (difference 0.44, 0.15 to 0.73), but not clearly stronger than for erector spinae (0.13, -0.09 to 0.33).
   - It was a **secondary** measure in the plan, not one of the eight main pairs, so it still has to be tested in new people.
3. **All 140 part-by-level comparisons:** 18 had p < 0.05. Shuffling the data gives about 6 on average and 13 or fewer 95% of the time, so there may be some real signal. No single one passes after correcting for 140 tests (smallest corrected p = 0.14), so none is claimed.
4. **Adding every part at once made prediction worse** for all four muscles. 96 people are too few for that many measures.

**What a group this size can miss:** with 96 people, a partial correlation below about 0.3 would often be missed. A main pair that did not pass is not proof of no link.

**How the split was checked:** in every person the seven parts add up to 97-101% of the whole vertebra. Claude (Anthropic) looked at a picture of every person, and a person has not checked them yet. In three people with mixed-up vertebra labels (sub-046, sub-086, sub-092), the levels were counted up from L5 instead. Three spines are unusual: in sub-060, L5 sits forward on the sacrum and its back part is incomplete; in sub-048, L5 may be partly joined to the sacrum; and sub-076 is curved and worn. Leaving them out does not change the result.

## Four people with a different number of lumbar vertebrae

The software tries to name five lumbar vertebrae. In four people it could not do that cleanly, and it split or merged bones. Looking at the ribs and sacrum on the scans shows why:

| Person | Vertebrae without ribs above the sacrum | Note |
|---|---|---|
| sub-009, sub-074 | 4 | The next vertebra up has very short ribs |
| sub-026, sub-050 | 6 | |

This is a known variation: among 418 patients with whole-spine MRI, 7.7% had one vertebra more or fewer than usual ([Tins 2016](https://doi.org/10.1007/s13244-016-0468-7)). "L1 to L5" does not mean the same bones in these people, so they are left out of the main numbers. Adding three of them back, using their lowest five vertebrae, does not change the result (80% for model 2 and 84% for model 3, 99 people). sub-074 is not in that check because its muscles have not been measured over the full region.

**Everyone was then counted (1 January 2027).** The other 96 all have five lumbar vertebrae, so nobody else is left out. [`count_vertebrae.ipynb`](count_vertebrae.ipynb) used the rib and vertebra labels that come with the dataset to find the lowest vertebra with a rib, and Claude (Anthropic) looked at a front view of every spine. A person has not checked these pictures yet.

- In 92 of the 96 the last ribs are on T12 on both sides. In sub-006 and sub-086, T12 has one small rib, on the right only. Any rib counts, so these two are kept. The other two are sub-046 and sub-092, whose mixed labels were already checked on the scan.
- The count cannot show an L5 that is partly joined to the sacrum. That needs a look at the scans.

**Rule for Study 1:** only people with exactly five lumbar vertebrae are used ([study plan](../plan/study-plan.md)). The count for each person is in [`vertebra_count.csv`](results/vertebra_count.csv).

## What was checked

- One check picture per person was looked at (a slice through L3 and a side view), and the bone outlines were also checked by code for stray pieces, uneven spacing and the wrong number of vertebrae.
- **Two mislabeled spines were fixed:** sub-046 and sub-092 have five lumbar vertebrae, but pieces of one bone had been given different names. The pieces were joined, and in sub-092 a label covering T12 and part of L1 was split where the bones meet. Both were checked on the scan, and the five vertebrae are evenly spaced.
- **Stray specks:** in 11 of the 96, small specks labeled as bone far from the spine had stretched the region where muscle is counted, which made muscle totals 5-13% too high. These numbers are corrected, and the notebook now keeps only the main piece of each vertebra.
- **Two people to look at again:** sub-076 has a visibly curved, worn spine. Leaving that person out does not change the result for all four muscles. In sub-098, part of the L3 spinous process is missing from the outline, and in sub-086 the labels are partly mixed where T12 meets L1. Both were handled in the parts analysis.

## Limits

- 96 people is a small group, so the intervals are wide.
- The outlines come from software. They were checked on pictures, not redrawn by hand.
- Slices are 2 mm thick, which is coarse for the small parts of a vertebra.
- These models assume straight-line effects. Muscle may fall faster at older ages, and this group goes up to 88.
- This says nothing yet about full 3D **shape**.

## Next

1. Measure lamina width by hand on some scans, to check the software.
2. Test whether 3D shape adds anything beyond model 3. This is still exploratory. The real test is Study 1, registered first, in new people.

## Files

- [`results/models.csv`](results/models.csv): every model, for everyone, women and men
- [`results/people.csv`](results/people.csv): averages and ranges
- [`results/vertebra_count.csv`](results/vertebra_count.csv): the number of lumbar vertebrae in each person
- [`results/parts_by_muscle.csv`](results/parts_by_muscle.csv): every part, summed over L1-L5, against every muscle
- [`charts.py`](charts.py): the charts on the front page
- [`3d/`](3d/README.md): how the 3D pictures are made
- [`results/parts_tests.csv`](results/parts_tests.csv): all 160 tests of the parts
- [`parts.py`](parts.py): the code for the parts
- [`vertebral_parts.ipynb`](vertebral_parts.ipynb): the notebook that split the vertebrae
- [`first_look.py`](first_look.py): the code
- [`backbone_pilot.ipynb`](backbone_pilot.ipynb): the notebook that measured the scans
