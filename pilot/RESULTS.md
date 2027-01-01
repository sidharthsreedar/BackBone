# Pilot findings

31 December 2026. **Exploratory: nothing here was registered in advance or peer reviewed.** The numbers will change a little once six more people are added.

**In short:** age, sex, height and weight already explain about 80% of the difference in trunk muscle volume between these people. Bone size and spine length add little. Vertebral shape has not been tested yet.

## Who was measured

100 healthy volunteers from Denmark ([Hinge 2026](https://doi.org/10.1038/s41597-026-08157-4), CC BY 4.0). All 100 scans were measured and none failed. **94 are used here.** In the other six, the software put the wrong labels on the vertebrae, so they are being traced again.

Mean (SD):

| | Women | Men |
|---|---|---|
| People | 48 | 46 |
| Age, years | 50.5 (18.6) | 51.8 (18.0) |
| Height, m | 1.70 (0.06) | 1.82 (0.07) |
| Weight, kg | 72.4 (15.2) | 81.2 (11.1) |
| L1-L5 bone volume, cm³ | 279 (40) | 347 (38) |
| L1-L5 length, mm | 136 (7) | 143 (7) |
| Multifidus, cm³ | 215 (24) | 254 (32) |
| Erector spinae, cm³ | 520 (77) | 688 (112) |
| Psoas, cm³ | 226 (45) | 367 (68) |
| Quadratus lumborum, cm³ | 73 (20) | 109 (28) |
| All four muscles, cm³ | 1,034 (145) | 1,418 (206) |

Ages run from 22 to 88. Muscle is counted from the top of L1 to the bottom of L5, left and right together.

## How much each model explains

Percent of the difference in muscle volume explained, in people the model had not seen (95% interval). 94 people.

| Muscle | 1: age, sex | 2: + height, weight | 3: + bone volume, spine length |
|---|---|---|---|
| Multifidus | 36 (16-50) | 49 (21-63) | 50 (16-63) |
| Erector spinae | 57 (43-66) | 69 (57-77) | 72 (60-80) |
| Psoas | 72 (62-78) | 76 (65-83) | 79 (67-85) |
| Quadratus lumborum | 61 (47-71) | 71 (59-80) | 73 (61-80) |
| **All four** | **69 (58-76)** | **80 (72-85)** | **84 (76-88)** |

<img src="results/models.png" alt="Percent of muscle size explained by models 1, 2 and 3 for each muscle, as volume and as volume divided by spine length" width="760">

## What stands out

1. **Body size sets a high bar.** Model 2 explains 80% for all four muscles together, close to the [82% in 2,171 kidney donor candidates](../analysis/README.md), which used muscle area on one slice.
2. **Bone size adds little.** Model 3 gains 4 points for muscle volume (95% interval -1 to 9). Part of that is built in: muscle is counted between L1 and L5, so a longer spine includes more muscle. Divide muscle volume by spine length and the gain falls to 1 point (77% to 78%, interval -4 to 5).
3. **Multifidus is the least explained.** About half of the difference in its volume is left over, more than for any other muscle here.
4. **Within one sex, more is left over.** Model 2 explains 49% in women (-1 to 70) and 65% in men (38 to 78). With fewer than 50 people in each group, these intervals are too wide to compare the sexes.

## What was checked

- One check picture per person was looked at (a slice through L3 and a side view), and the bone outlines were also checked by code for stray pieces, uneven spacing and the wrong number of vertebrae.
- **Six people were left out** because vertebrae were mislabeled: sub-009, 026, 046, 050, 074 and 092.
- **Stray specks:** in 11 of the 94, small specks labeled as bone far from the spine had stretched the region where muscle is counted, which made muscle totals 5-13% too high. These numbers are corrected, and the notebook now keeps only the main piece of each vertebra.
- **Two people to look at again:** sub-076 has a visibly curved, worn spine. Leaving that person out does not change the result for all four muscles. In sub-098, part of the L3 spinous process is missing from the outline, which matters for the parts analysis.

## Limits

- 94 people is a small group, so the intervals are wide.
- The outlines come from software. They were checked on pictures, not redrawn by hand.
- Slices are 2 mm thick, which is coarse for the small parts of a vertebra.
- These models assume straight-line effects. Muscle may fall faster at older ages, and this group goes up to 88.
- This says nothing yet about vertebral **shape**.

## Next

1. Fix the six mislabeled spines and add them.
2. Split each vertebra into [seven parts](../plan/vertebral-parts.md) and compare each part with each muscle.
3. Test whether 3D shape adds anything beyond model 3. This is still exploratory. The real test is Study 1, registered first, in new people.

## Files

- [`results/models.csv`](results/models.csv): every model, for everyone, women and men
- [`results/people.csv`](results/people.csv): averages and ranges
- [`first_look.py`](first_look.py): the code
- [`backbone_pilot.ipynb`](backbone_pilot.ipynb): the notebook that measured the scans
