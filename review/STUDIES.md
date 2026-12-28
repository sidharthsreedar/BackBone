# The 135 studies

Grouped by the question each one speaks to. A study that covers several models is listed once, under the highest one. The full table, with ages, scans, muscles and notes, is in [`studies.csv`](studies.csv).

> **First pass only.** An AI assistant read and summarised these. Open the paper before citing any number.

**Read** shows how much of the paper was seen: *Full* = the paper's own text, *Summary* = an automatic summary of the full paper, *Abstract* or *First page* = the full paper is still needed, *Conf. abstract* = no full paper exists.

PDFs are not stored here because most are under publisher copyright. Every study with a DOI links to its publisher page. To load them all into Zotero, paste [`dois.txt`](dois.txt) into **Add Item by Identifier**.

| Group | Studies |
|---|---|
| [Healthy adults: vertebral shape (Model 5)](#healthy-adults-vertebral-shape-model-5) | 1 |
| [Healthy adults: vertebral size and spine length (Model 3)](#healthy-adults-vertebral-size-and-spine-length-model-3) | 8 |
| [Healthy adults: lumbar curve and position (Model 4)](#healthy-adults-lumbar-curve-and-position-model-4) | 8 |
| [Healthy adults: height and weight (Model 2)](#healthy-adults-height-and-weight-model-2) | 29 |
| [Healthy adults: age and sex only (Model 1)](#healthy-adults-age-and-sex-only-model-1) | 26 |
| [Patients](#patients) | 15 |
| [Mostly over 60](#mostly-over-60) | 16 |
| [Same idea, other body regions or methods](#same-idea-other-body-regions-or-methods) | 5 |
| [X-ray to 3D vertebrae (Study 3)](#x-ray-to-3d-vertebrae-study-3) | 20 |
| [Muscle size from X-ray (Study 3)](#muscle-size-from-x-ray-study-3) | 7 |

## Healthy adults: vertebral shape (Model 5)

One simple angle, not 3D shape. No study of 3D vertebral shape and trunk muscle size was found.

| Study | People | Model | What it found | Key number | Read |
|---|---|---|---|---|---|
| [Sugawara 2016](https://doi.org/10.4184/asj.2016.10.5.886) | 31 | M5 (one 2D angle) | The angle of the facet joints was weakly linked with erector spinae area at L4/L5, and with nothing else. | L4/L5: erector spinae r 0.40 (p 0.031), multifidus 0.19. L5/S1: -0.02 and 0.19 | Full |

## Healthy adults: vertebral size and spine length (Model 3)

| Study | People | Model | What it found | Key number | Read |
|---|---|---|---|---|---|
| [Riem 2026](https://doi.org/10.1152/japplphysiol.00772.2025) | 102 | M2, M3 | Bone volume beat height × mass for most muscles. Bone shape was not analyzed. | Total bone volume r² 0.85 with total muscle; best in 63 of 70 muscles | Summary |
| Bahat 2022 | 482 | M1, M3 | The muscle-to-bone ratio still differed between men and women. | Low-muscle cutoff 97% men vs 67% women | Conf. abstract |
| Lau 2022 | 143 | M1, M3 | The ratio fell with age and differed by sex, so vertebral size does not account for either. | Ratio 0.92 men vs 0.67 women; age r -0.42 and -0.43 | Conf. abstract |
| [Tomov 2020](https://doi.org/10.31616/ASJ.2019.0319) | 295 | M1, M3 | Dividing muscle by vertebral area did not remove the difference between men and women. | L4 psoas ÷ vertebra 2.59 men vs 2.03 women; paravertebral 4.64 vs 4.22 | Full |
| [Gungor 2019](https://doi.org/10.1115/1.4043558) | 35 | M2, M3 | Lean mass plus wrist, ankle and head size predicted better than sex and weight. | L3/L4 adjusted R² 0.78-0.81 with frame size vs 0.68 with sex and weight. Sex and weight or weight alone: 0.55 at L4/L5, 0.20 at L5/S1 | Summary |
| [Menezes-Reis 2018](https://doi.org/10.1371/journal.pone.0200198) | 93 | M1, M2, M3, M4 | Height and weight tracked muscle best, then spine length. Lumbar curve only tracked multifidus. | Height r 0.48-0.72; T1-S1 length r 0.45-0.62; L1-S1 length r 0.20-0.41; curve r 0.31-0.34 (multifidus), about 0.05 (others) | Full |
| [Stokes 2005](https://doi.org/10.1016/j.math.2004.08.013) | 120 | M1, M2, M3 | Within each sex, multifidus area rose with spinous process length and lamina width, but not with height, weight or BMI (one weak link with weight, in women at L4). Age had no effect. Men had larger multifidus. | Spinous process length r 0.38-0.60, lamina width r 0.36-0.52. Weight r 0.26 at most | Full |
| Fouquet 1991 | 14 | M2, M3 | Psoas and erector spinae tracked height. All muscles tracked L3 vertebral area. | Correlations significant; values not in abstract | Abstract |

## Healthy adults: lumbar curve and position (Model 4)

| Study | People | Model | What it found | Key number | Read |
|---|---|---|---|---|---|
| [Ashjaee 2026](https://doi.org/10.1007/s00586-026-09878-1) | 250 | M1, M2, M4 | Vertebral center points plus demographics beat body-size scaling. Shape was not an input. | Force error 27 vs 34 N | First page |
| [Zhao 2025](https://doi.org/10.1186/s13018-025-06345-3) | 168 | M1, M4 | Pelvic incidence and pelvic tilt type predicted extensor muscle area at L5-S1. Psoas did not differ. | Pelvic incidence β 0.399; age β -0.184 | Full |
| [Li 2021](https://doi.org/10.1038/s41598-020-80852-7) | 87 | M4 | Erector spinae ratio tracked pelvic incidence and where the curve peaks. Multifidus did not. | r 0.31 pelvic incidence; -0.28 curve apex; multifidus 0.01 | Full |
| [Shaikh 2020](https://doi.org/10.1007/s00586-020-06409-4) | 6 | M4 | Muscle area changed with posture and partly with curve. | r 0.37-0.45 with curve; area falls up to 19% when flexed | Abstract |
| [Dallaway 2020](https://doi.org/10.1080/13685538.2021.1878130) | 24 | M1, M4 | Older men had smaller erector spinae and quadratus lumborum, but not psoas or multifidus. Only multifidus tracked lumbar curve. | Curve r 0.43 with multifidus; age p 0.040 erector spinae, < 0.001 quadratus lumborum | Full |
| [Berry 2018](https://doi.org/10.2519/jospt.2018.7865) | 43 | M4 | Muscle volume did not predict lumbar posture. Only a microstructure measure did. | Volume: not significant. Microstructure R² 0.20-0.35 | Summary |
| [Castillo 2017](https://doi.org/10.1002/ajpa.23189) | 30 | M4 | Back strength combined with range of motion explained lumbar curve when standing. Vertebral body area was also measured. | R² 0.65 (predicts curve, not muscle) | Summary |
| [Meakin 2013](https://doi.org/10.1111/joa.12047) | 37 | M1, M2, M4 | Age and lower lumbar curve were the two predictors kept. Height and mass were offered to the model but not kept. | R² 0.46 (age + curve). Alone: curve r 0.61, age r -0.53, height r 0.38, mass r 0.15 | Summary |

## Healthy adults: height and weight (Model 2)

| Study | People | Model | What it found | Key number | Read |
|---|---|---|---|---|---|
| [Belzunce 2026](https://doi.org/10.1007/s00256-026-05202-6) | 169 | M1, M2 | Activity, sex and BMI predicted muscle volume. Age mattered less. | Values for volume not in abstract | Abstract |
| [Mano 2026](https://doi.org/10.1007/s00774-026-01750-y) | 1,504 | M1, M2 | Older and heavier men lost more muscle over 10 years. | Values not in abstract | Abstract |
| [Wu 2025](https://doi.org/10.1186/s13018-025-05737-9) | 4,120 | M1, M2 | Sex and BMI mattered most. Age mattered less. | Back muscles: sex β -0.39, BMI 0.44, age -0.20. Psoas: -0.60, 0.37, -0.09. Within one sex, BMI r only 0.25-0.37 | Full |
| [Krkoska 2024](https://doi.org/10.21037/qims-23-1796) | 90 | M1, M2 | Age, sex and weight explain most erector spinae volume but much less multifidus. Age had no effect except in psoas. | R² 0.77 erector spinae, 0.69 psoas, 0.37 multifidus. Height alone 0.55, 0.40, 0.37 | Full |
| [Druckmann 2024](https://doi.org/10.1038/s41598-024-76188-1) | 384 | M1, M2 | Sex mattered most, then BMI, then age. | β -0.32 sex, 0.17 BMI, -0.12 age; adjusted R² only 0.18 | Full |
| [Derstine 2024](https://doi.org/10.1038/s41598-024-71613-x) | 2,367 | M1, M2 | Muscle area rose with height to a power of about 1 at every level from T10 to L5, in both sexes. So dividing by height² over-corrects everywhere, not only at L3. Weight and BMI tracked muscle much better than height. | Height power 0.8-1.3 at all 16 slices. Within each sex, under 40: weight r 0.43-0.80, BMI 0.32-0.78, height 0.19-0.37. After ÷ height², r with height still -0.20 to -0.33 | Full |
| [Han 2024](https://doi.org/10.1177/21925682221103507) | 181 | M1, M2 | Height and weight tracked muscle area better than age did. | Erector spinae: height r 0.54, weight 0.54, age -0.18. Multifidus: 0.41, 0.40, -0.30 | Full |
| [Lawlor 2022](https://doi.org/10.22540/JFSF-07-038) | 193 | M1, M2 | Psoas was larger in men and rose with BMI in each sex, even after dividing by height². | ÷ height²: 7.5 men vs 5.5 women. BMI r 0.48 men, 0.45 women. Age r -0.34 men, -0.11 women (not significant) | Full |
| [Yang 2022](https://doi.org/10.1259/bjr.20210371) | 605 | M1, M2 | Within each sex, weight tracked muscle area best, height only weakly, and age not at all. | Back muscles, women / men: weight r 0.55 / 0.59, height 0.31 / 0.29, age 0.03 / -0.03. Psoas: weight 0.32 / 0.35, height 0.20 / 0.15 | Full |
| [Derstine 2021](https://doi.org/10.1038/s41598-020-79471-z) | 1,849 | M1, M2 | Within each sex, muscle area rose with weight and height. Dividing by height² over-corrected, so taller people looked under-muscled. Dividing by height alone fit best. | Under 40, women / men: r with weight 0.61 / 0.62, height 0.38 / 0.31. After ÷ height², r with height -0.21 / -0.30 | Summary |
| [Murata 2021](https://doi.org/10.1038/s41598-021-96448-8) | 1,849 | M1, M2 | The same people were scanned 10 years apart. Both muscles shrank at every age from 30 up. Higher BMI went with more back muscle loss. | Men lost 4-6% per decade at 30-59 and about 8% in their 60s. BMI 25 or more: odds 1.32 for large back muscle loss | Full |
| [Peng 2020](https://doi.org/10.21037/QIMS-19-835) | 516 | M1, M2 | Area fell only slightly with age and rose with BMI. | Age r -0.265; BMI r 0.247; 17% lower from 20s to 70s after height and weight | Summary |
| [Khil 2020](https://doi.org/10.1186/s12891-020-03432-w) | 29 | M1, M2 | Sex and BMI explained most of paraspinal area. Age was not kept. | Adjusted R² 0.77-0.78. BMI β 0.56-0.61, sex β -0.42 to -0.46 | Full |
| [Endo 2018](https://doi.org/10.1589/rika.33.733) | 48 | M2 | Height and weight tracked multifidus size at every lumbar level. | Values not in abstract | Abstract |
| [Akhavanfar 2018](https://doi.org/10.1016/j.jbiomech.2017.08.009) | 10 | M2 | At the same age and height, obese men had larger erector spinae, multifidus, quadratus lumborum and external oblique. Psoas, rectus abdominis and internal oblique were not significantly different. Disc area was under 10% larger, not significant. | 5 obese (105 kg) vs 5 normal-weight (70 kg), p < 0.05 | Full |
| [Hwang 2016](https://doi.org/10.1016/j.clinbiomech.2016.06.001) | 30 | M1, M2 | Sex, body mass and height were the best predictors. Age did not enter any muscle size equation (narrow age range). | Adjusted R² 0.84 erector spinae; 0.45-0.63 other muscles | Full |
| [Valentin 2015](https://doi.org/10.1016/j.math.2014.07.007) | 24 | M1, M2 | Height mattered for the volume of every muscle. BMI mattered only for multifidus and erector spinae, and age only for multifidus. | Variance explained: multifidus 82-85% (age, height, BMI), erector spinae 82-83% (height, BMI) | Full |
| [Nuzzo 2013](https://doi.org/10.1016/j.math.2012.10.011) | 62 | M2 | Dividing muscle size by weight over-corrects: heavier men then look under-muscled. Dividing by weight to a power of about 0.5 removed the link with weight. | Multifidus area vs weight: r 0.49 at L4, 0.43 at L5. After dividing by weight: r -0.42, -0.44. Best powers 0.51 and 0.48 | Full |
| [Teyhen 2012](https://doi.org/10.7863/jum.2012.31.7.1099) | 340 | M1, M2 | Men had thicker multifidus, and still did after adjusting for height and weight. Left and right sides normally differed by about 6%. | Multifidus 3.11 cm men vs 2.67 women (p < 0.001 with height and weight). Side difference 6.1% (SD 6) | Full |
| [Jorgensen 2003](https://doi.org/10.1016/S0268-0033%2803%2900027-5) | 24 | M1, M2 | Sex explained most of back muscle area from L1/L2 to L4/L5, and body mass or height × mass added a little. At L5/S1, height × mass mattered most. Curve was part of the models, but it changed mainly because people were scanned bending forward. | Adjusted R² 0.88, 0.87, 0.86, 0.85, 0.73 from L1/L2 down to L5/S1. Sex was 78-93% of what the models explained above L5/S1. Curve was 1-7%, and 20% at L5/S1 | Full |
| [Seo 2003](https://doi.org/10.1539/joh.45.197) | 250 | M1, M2 | Within each sex, weight was the only useful predictor of erector spinae area. | Multiple r 0.58 men, 0.47 women (about 33% and 22% of variance) | Abstract |
| [Marras 2001](https://doi.org/10.1016/S0268-0033%2800%2900046-2) | 30 | M1, M2 | Weight, or weight with height, predicted erector spinae. Psoas was not predictable in women. | Erector spinae and weight: R² 0.66 women, 0.54 men. Psoas 0.49 in men only | Summary |
| [Gibbons 1998](https://doi.org/10.1093/ptj/78.6.602) | 130 | M1, M2 | Identical twins had very similar muscle. Weight was the strongest body measure for back muscle and psoas. Height was linked with all three muscles, but was not kept once weight was in the model. | Being a twin pair explained 66-73% of variance beyond age. Weight then added 11% for back muscle and 3% for psoas. Per 10 kg: +3.9 cm² back muscle, +2.0 cm² psoas | Full |
| [Wood 1996](https://doi.org/10.1016/0268-0033%2895%2900018-6) | 26 | M2 | No body measure predicted back muscle or psoas area. Psoas was the same size in lean, middle and obese men. Three published psoas equations explained none of the differences between these new men. | Psoas 17.7, 17.6, 17.5 cm² (BMI under 25, 25-30, 30 and over). Back muscle 26.5, 34.0, 29.2. Published psoas equations: R² 0, average error +16%, -53%, -42% | Full |
| [Hattori 1993](https://doi.org/10.7600/jspfsm1949.42.485) | 10 | M2 | Erector spinae volume rose with weight the same way in athletes and untrained women. | Values not in abstract | Abstract |
| [Hides 1992](https://doi.org/10.3109/09593989209108076) | 48 | M1, M2 | Links with height and weight differed between men and women. | Values not in abstract | Abstract |
| [Chaffin 1990](https://doi.org/10.1016/0268-0033%2890%2990026-3) | 96 | M2 | Within one sex, height and weight explained only a small part of muscle area. The other trunk muscles had no significant equation. | Height + weight: r² 0.26 erector spinae, 0.18 psoas. Torso area alone: 0.12 and 0.23 | Full |
| [Kikuchi 1988](https://doi.org/10.14930/jsma1939.48.617) | 62 | M1, M2 | Muscle fell with age while L4 bone area rose. Heavier-built men had more of both. | 20s to 70s, men: muscle 144 to 125 cm², vertebra 22.5 to 27.7 cm². Women: 101 to 94 and 20.7 to 23.3 | Full |
| [Reid 1987](https://doi.org/10.1097/00007632-198704000-00015) | 20 | M2 | Weight was the clearest simple link with psoas and erector spinae area. Height was weaker. The final equations used 4 to 7 body measures each. | r with weight 0.69 psoas, 0.64 erector spinae; with height 0.44 and 0.12. Equations: R² 0.83 psoas, 0.77 erector spinae, 0.60 rectus abdominis | Full |

## Healthy adults: age and sex only (Model 1)

| Study | People | Model | What it found | Key number | Read |
|---|---|---|---|---|---|
| [Bahat 2026](https://doi.org/10.1016/j.nut.2026.113253) | 482 | M1 | Cutoffs after dividing by BMI or weight still differed between men and women. | Psoas ÷ weight: 0.32 men vs 0.22 women. All muscle ÷ weight: 2.09 vs 1.68 | Full |
| [Lee 2026](https://doi.org/10.1016/j.jfma.2026.12.015) | 629 | M1 | Total muscle at L3 was stable up to age 58, even though BMI rose. Psoas was smaller in men from 46 and women from 36. | Total ÷ height²: 52.4 men, 39.7 women. Psoas ÷ height²: 7.8 and 5.1. Drop in psoas p 0.020 men, 0.003 women | Full |
| [Wotschel 2026](https://doi.org/10.1007/s00330-026-12396-9) | 350 | M1 | Reference values by sex. | Low cutoff 44.0 men vs 33.2 women cm²/m² | Full |
| [Wang L 2026](https://doi.org/10.21037/qims-2026-0751) | 4,016 | M1 | Muscle fell slowly with age. | -0.55% a year men, -0.41% women (L3) | Full |
| Reschke 2026 | 25,092 | M1 | Largest set with muscle volumes. Men had larger muscles. | Back muscles 978 vs 676 mL; iliopsoas 669 vs 412 mL | Conf. abstract |
| [Luo 2025](https://doi.org/10.1007/s00586-025-08968-w) | 156 | M1 | Psoas area fell with age at the lowest levels. | Moderate negative link at L4/L5 and L5/S1. Value not in abstract | Abstract |
| [Kokosova 2025](https://doi.org/10.21037/qims-2024-2633) | 90 | M1 | Psoas shrank slowly with age. Back muscle did not change clearly. | Psoas -7% per decade, back muscles -2% (not significant). Age explained 5.6% and 0.6% | Full |
| [Wu 2024](https://doi.org/10.1016/j.acra.2024.02.005) | 4,120 | M1 | Area fell slowly with age, faster in men. Men lost faster at 35-55 and 60-75, women at 45-75. | L3, ages 25 to 75: paraspinal -0.53% a year men, -0.23% women; psoas -0.47% and -0.19% | Full |
| [Wang 2024](https://doi.org/10.7507/1002-1892.202402060) | 82 | M1 | Muscle area fell with age. Relative psoas area was smaller in women. | Values not in abstract | Abstract |
| [Chen 2024](https://doi.org/10.1007/s00330-023-09954-w) | 105 | M1 | In men most back muscle sizes fell with age. In women only fat-free erector spinae did. | Age r -0.30 to -0.58 men, -0.42 women (fat-free erector spinae) | Abstract |
| [Liu 2024](https://doi.org/10.1186/s12891-024-07842-y) | 94 | M1 | Psoas and multifidus held steady until about 60, then were smaller. Quadratus lumborum was already smaller at 40-59. | Psoas ÷ disc area at L3/L4 (× 100): 64.6 at 20-39, 57.6 at 40-59, 44.7 at 60 and over | Full |
| [Farsi 2022](https://doi.org/10.1109/ICBME57741.2022.10052881) | 48 | M1 | Men had larger muscles at most levels. 3D vertebrae were built but never linked to muscle. | Not related to bone | Summary |
| [Kong 2022](https://doi.org/10.3389/fnut.2022.1033831) | 1,787 | M1 | Psoas index fell steadily with age. | Low cutoff in men 5.41 (20s) to 3.68 (over 60) cm²/m² | Full |
| [De Marco 2022](https://doi.org/10.1007/s12603-022-1746-3) | 390 | M1 | Muscle fell with age, mostly after 60, and was smaller in women. | p < 0.001 | Full |
| [Choudhary 2022](https://doi.org/10.1007/s12664-021-01207-2) | 2,002 | M1 | Men had larger muscles, and dividing by height² only shrank the gap. | Erector spinae 45.7 vs 35.4 cm²; ÷ height² 16.5 vs 14.6 | Abstract |
| [Huang 2022](https://doi.org/10.1186/s12891-022-05692-0) | 327 | M1 | In men all three muscles were smaller after 60. In women only psoas was. | Under 40 vs 60 and over: men psoas 33.4 vs 26.0 cm², erector spinae 34.1 vs 28.6, multifidus 20.3 vs 18.7. Women psoas 19.9 vs 16.0 | Full |
| [Engelke 2022](https://doi.org/10.1007/s40520-022-02149-1) | 44 | M1 | Total muscle volume did not fall in a straight line with age. Fat-free erector spinae did. | Fat-free erector spinae -0.5% a year, R² 0.25. Psoas: no straight-line change | Full |
| [Kim 2021](https://doi.org/10.1016/j.clnu.2021.04.017) | 20,664 | M1 | Men had larger muscle. Good-quality muscle area fell with age in both sexes, while fatty muscle rose. | Muscle area at L3: 163.9 cm² men, 107.2 women. Good-quality part: 142.6 at 20-44 vs 131.4 overall in men, 88.7 vs 81.4 in women | Full |
| [Kapoor 2021](https://doi.org/10.1007/s12262-020-02378-6) | - | M1 | Reference values by sex. | Low cutoff 221 men vs 150 women mm²/m² | Abstract |
| [Derstine 2018](https://doi.org/10.1007/s12603-017-0983-3) | 604 | M1 | Reference values by sex in kidney donors. | L4 psoas low cutoff 23.5 vs 14.3 cm² | Full |
| [Dahlqvist 2017](https://doi.org/10.1249/MSS.0000000000001119) | 53 | M1 | Muscle area, adjusted for height, did not change with age. Fat rose clearly. | Area vs age: no correlation (value not given). Fat vs age r 0.75 | Full |
| [Kim 2017](https://doi.org/10.1159/000480407) | 1,422 | M1 | Psoas was larger in men, and the normal range fell with age. | ÷ height²: 897 men vs 571 women mm²/m² | Abstract |
| [Crawford 2016](https://doi.org/10.3174/ajnr.A4596) | 80 | M1 | Men had larger muscles. Volume did not change with age. | 812 cm³ men vs 565 cm³ women | Summary |
| [Hamaguchi 2016](https://doi.org/10.1016/j.nut.2016.04.003) | 541 | M1 | Psoas was larger in men and fell with age within each sex, most clearly from 50. | ÷ height²: 8.85 men vs 5.77 women cm²/m². Age r -0.42 men, -0.40 women. Under 50 was 1.2 times 50 and over | Full |
| [Watson 2008](https://doi.org/10.1179/jmt.2008.16.4.93E) | 25 | M1 | Men had larger multifidus, also after adjusting for body fat. | 7.58 vs 6.01 cm² | Summary |
| [Tanaka 2007](https://doi.org/10.2114/jpa2.26.527) | 81 | M1 | Total muscle was similar in young and middle-aged men, but back muscle was a smaller share in middle age. | No difference in total | Abstract |

## Patients

Kept because vertebral size or shape was compared with muscle or measured beside it, or because they are often cited as prediction equations.

| Study | People | Model | What it found | Key number | Read |
|---|---|---|---|---|---|
| [Aksoy 2026](https://doi.org/10.1007/s00586-026-10535-w) | 97 | M5 (one 2D measure) | L1 wedging was not associated with any muscle measure. | 0 of 12 after age, sex and BMI | Abstract |
| [Hemanth 2026](https://doi.org/10.1007/s00586-025-09655-6) | 351 | M1, M5 (left-right facet difference) | Uneven facet joints and older age both went with less back muscle. | Age p < 0.01. Facet values not in abstract | Abstract |
| [Pravdyuk 2025](https://doi.org/10.1101/2025.02.11.25321878) | 90 | M3 | Thicker vertebral bodies went with larger muscle. Height was not compared. | r 0.58 | Summary |
| [Kumar 2025](https://doi.org/10.1007/s43390-025-01133-9) | 117 | M5 (left-right facet difference) | The more uneven the facet joints, the smaller the multifidus on the inside of the curve. | R² 0.64, p 0.020 | Abstract |
| [Kutaiba 2024](https://doi.org/10.22540/JFSF-09-016) | 48 | M1, M2, M3 | Vertebral area did no better than height. Upper spine length did slightly better than sex. Adding vertebral area to sex and height² gained almost nothing. | R² 0.30 T1-T9 length, 0.28 sex, 0.23 vertebra, 0.23 height²; sex + height² 0.34, plus vertebra 0.35 | Full |
| [Balling 2024](https://doi.org/10.3390/jcm13154496) | 80 | M1 | Vertebra and muscles were both larger in men. | Psoas 1421 vs 932 mm²; vertebra 1004 vs 801 mm² | Full |
| [Mandelli 2021](https://doi.org/10.3389/fneur.2021.656487) | 18 | M2, M3 | Height tracked muscle better than vertebral area did. | Height r 0.70-0.74; vertebral area r 0.45 | Full |
| [Yu 2021](https://doi.org/10.1177/23094990211012846) | 122 | M5 (one angle) | A larger L5 lamina angle went with smaller multifidus, also after adjusting for age. The L4 lamina angle did not. The abstract reports only the L4 result. | L5, left / right: r -0.38 / -0.35; age-adjusted -0.28 / -0.25. L4 age-adjusted: 0.03 / -0.02 | Full |
| [Takayama 2016](https://doi.org/10.1097/BRS.0000000000001154) | 160 | M1 | Paraspinal area fell with age, clearly only after 60 compared with under 20. It rose with BMI. Men tended to have more. | Exact areas only in graphs | Full |
| [Xu 2016](https://doi.org/10.3233/BMR-160661) | 95 | M5 (one 2D angle) | Compared the two sides of each person's own spine. On the side where the facet joint faced more to the front, multifidus was smaller and erector spinae and psoas were larger. The more uneven the joints, the more uneven the multifidus. | Multifidus -10%, erector spinae +6%, psoas +5%, all p < 0.001. Average gap between sides 7° | Full |
| [Gungor 2015](https://doi.org/10.1115/1.4029984) | 112 | M1, M2 | Sex, height and weight explained about half of muscle area at L3/L4 but little at L5/S1. Age dropped out. | R² 0.54 L3/L4, 0.40 L4/L5, 0.21 L5/S1 | Summary |
| [Gungor 2015 (companion)](https://doi.org/10.1016/j.ergon.2015.02.001) | 163 | M1 | Men had larger areas, but the gap closed at L5-S1. | L3/L4 30.0 vs 23.5 cm²; L5/S1 24.6 vs 24.3 cm² | Summary |
| [Leifke 1998](https://doi.org/10.1530/eje.0.1380051) | 32 | M2, M3 | Muscle grew on testosterone while vertebral area did not change. | Muscle vs weight r 0.58 | Abstract |
| [Cooper 1992](https://doi.org/10.1016/0268-0033%2892%2990025-Y) | 92 | M1, M2, M3 | Muscle and L4 body area both rose with weight in each sex. Men stayed larger at the same weight, most of all for psoas. The paper never correlates muscle with L4 area directly. | r with weight, women / men: paraspinal 0.68 / 0.61, psoas 0.46 / 0.49, L4 area 0.66 / 0.53. Muscle ÷ L4 area: paraspinal 1.24 vs 1.31 (no sex difference), psoas 0.56 vs 0.85 | Full |
| [Tracy 1989](https://doi.org/10.1097/00007632-198902000-00007) | 26 | M2 | Weight predicted psoas area at two levels only. No body measure is reported as predicting erector spinae area. The authors concluded that the average is the best guess for most muscles. | Psoas from weight: adjusted R² 0.29 at L3/L4, 0.36 at L4/L5, not significant at L2/L3 or L5/S1 | Full |

## Mostly over 60

| Study | People | Model | What it found | Key number | Read |
|---|---|---|---|---|---|
| [Sibson 2026](https://doi.org/10.64898/2026.09.25.754176) | 741 | M1, M2 | Two populations still differed after adjusting for height and weight. | Tsimane women: extensors 14% larger, psoas 26% smaller. Tsimane men: psoas 21% smaller, extensors similar | Summary |
| [Kim DH 2026](https://doi.org/10.1016/j.jamda.2026.106382) | 66 | M1 | Paraspinal muscle shrank slightly over 4 years, by a similar amount in men and women, while fat signal rose much more. | Volume 523 to 504 cm³ (-3.6%): men -4.5%, women -3.1%. Area -4.1%. Signal +39% | Full |
| [Kaptan 2026](https://doi.org/10.64898/2026.06.19.26356062) | 9,704 | M1, M2 | Healthy reference models from age, sex, height and weight. No bone measure. | Roughly 52-78% of variance (worked out here from reported error) | Summary |
| [Oh 2025](https://doi.org/10.4093/dmj.2024.0057) | 278 | M1 | Muscle area fell with age, more in men. | r -0.36 | Full |
| [Alharthi 2025](https://doi.org/10.1055/a-2487-6175) | 150 | M1, M2 | Age, height and mass all tracked muscle, but grip strength was best. | Grip r 0.61; mass 0.53; height 0.52; age -0.23 | Full |
| [Thanaj 2024](https://doi.org/10.3389/fphys.2024.1288657) | 44,520 | M1, M2 | Men had larger iliopsoas even after dividing by height². | 0.78 vs 0.51 L; ÷ height² 0.25 vs 0.19 | Full |
| [Wesselink 2024](https://doi.org/10.1016/j.spinee.2024.02.013) | 9,564 | M1, M2 | Older age went with smaller erector spinae and psoas but not multifidus. Higher BMI went with larger muscle. | Age partial r up to -0.24 erector spinae, -0.35 psoas, about 0 multifidus; BMI up to 0.52 erector spinae | Full |
| [Allaire 2023](https://doi.org/10.1016/j.jbiomech.2023.111710) | 507 | M1, M2 | Muscle fell with age and rose with weight. Height added little and in mixed directions. | -0.8% per year; +0.8% per kg; -0.05% per cm | Summary |
| [Kim 2022](https://doi.org/10.1007/s40520-022-02156-2) | 18 | M1 | Back muscle volume did not change significantly in one year. | Not significant | Abstract |
| [Lorbergs 2019](https://doi.org/10.1093/gerona/gly056) | 1,087 | M4 | Smaller thoracic muscle went with a more rounded upper back. Lumbar muscle did not. | 2.5-3.7° per SD | Summary |
| [Johannesdottir 2018](https://doi.org/10.1007/s00198-018-4490-0) | 250 | M1, M2 | Muscle size fell at a similar rate in men and women after adjusting for height and weight. | About -8% per decade | Summary |
| [Sasaki 2017](https://doi.org/10.1371/journal.pone.0187765) | 796 | M1 | Men had larger muscles. Area tended to fall with age. | Values not in abstract | Full |
| [Katzman 2014](https://doi.org/10.1186/1471-2474-15-19) | 475 | M4 | Men with more lumbar back muscle tended to have a slightly straighter upper back, but the link was clear only in men who were not obese. | Upper back curve, least to most muscle: 38.8, 37.3, 36.3° (p 0.08). BMI under 30: 40.0, 37.6, 36.3° (p 0.02) | Summary |
| [Anderson 2012](https://doi.org/10.1016/j.jbiomech.2011.10.004) | 100 | M1, M2 | Sex, age, height and weight explained psoas best and the lower back extensors worst. | R² 0.04 to 0.73. At L4: psoas 0.73, erector spinae 0.30, multifidus group 0.24 | Summary |
| [Katzman 2012](https://doi.org/10.1093/gerona/glr160) | 1,172 | M4 | Back muscle area was not clearly linked with a rounded upper back. If anything, more muscle went with a slightly higher chance of it. Muscle density was linked. | Area: odds 1.17 per SD (0.99-1.39, p 0.06). Density: odds 0.71 per SD | Full |
| Marshall 2011 | 510 | M3 | After age, BMI and height, vertebral area was not related to muscle volume. | No association | Conf. abstract |

## Same idea, other body regions or methods

| Study | People | Model | What it found | Key number | Read |
|---|---|---|---|---|---|
| [Alharthi 2022](https://doi.org/10.1259/bjro.20210051) | 20 | M4 (method) | Changing the curve by moving people in the scanner barely changed measured muscle volume. | 17° change in curve moved volume by 29 of about 1,200 cm³, about 2% | Full |
| [Sella-Tunis 2018](https://doi.org/10.1038/s41598-018-24293-3) | - | M5 (jaw) | Jaw shape tracked muscle size after bone size was removed. | r 0.73 men, 0.70 women | Full |
| [Handsfield 2014](https://doi.org/10.1016/j.jbiomech.2013.12.002) | 24 | M2, M3 | Height × mass explained the most leg muscle volume, but not significantly more than mass alone. Bone volume explained less. | R² 0.92 height × mass, 0.85 mass (p = 0.28), 0.64 height, 0.75 bone volume | Full |
| [Maden-Wilkinson 2013](https://doi.org/10.1007/s11357-013-9571-6) | - | M2, M3 | Femur volume tracked thigh muscle better than height. | R² 0.76 vs 0.49 | Summary |
| [Preininger 2011](https://doi.org/10.1016/j.math.2011.02.003) | 102 | M5 (hip, two distances only) | Weight, sex and two hip distances together predicted a hip muscle. How much the hip distances added on their own was not reported. | R² 0.68 for the whole model. Muscle vs weight r 0.71, height 0.67, half the distance between hip centers 0.44, femoral offset 0.21, age -0.04 | Full |

## X-ray to 3D vertebrae (Study 3)

| Study | People | What it found | Key number | Read |
|---|---|---|---|---|
| [Yu 2026](https://doi.org/10.1002/mp.70570) | 64 | Two calibrated views rebuild L1-L5 closely. Uncalibrated views need alignment first. Vertebral volume and shape scores were not tested. | 0.85 mm overall; 1.32 mm in patients; 1.28 mm uncalibrated after alignment | Summary |
| [Neeraja 2026](https://doi.org/10.1007/978-3-032-09513-8_4) | - | A single simulated X-ray rebuilt a vertebra. | Overlap 80%; largest-gap error 2.06 mm | Abstract |
| [Lai 2026](https://doi.org/10.21037/qims-2025-aw-2176) | - | A neural network rebuilt normal and scoliotic spines from two views. | Overlap 0.92 | Full |
| [Aubert 2025](https://doi.org/10.1007/978-3-031-75291-9_3) | - | A shape model fitted to two views was close to 3D, but L5 was worse than L1-L4. | 1.05 mm L1-L4; 1.6 mm L5 | Abstract |
| [Li 2024](https://doi.org/10.1016/j.medengphy.2023.104088) | 42 | A neural network rebuilt the spine almost perfectly from simulated X-rays. On real X-rays it recovered only part of the bone outline. | Simulated only: overlap 0.97, average error 0.20 mm, largest-gap error 1.85 mm. No error given for real X-rays | Full |
| [Saravi 2023](https://doi.org/10.3390/jpm13121642) | - | A neural network lost fine bone detail and exact vertebral shape. | Similarity score 0.47 (1 is perfect) | Full |
| [Su 2022](https://doi.org/10.1088/2057-1976/ac338c) | - | Two views from a mobile X-ray machine rebuilt lumbar vertebrae. Best at L3, worst at L5 and at the spinous process. | 1.27 mm normal shapes, 1.50 mm deformed ones. L3 1.28, L5 1.76. Body 1.42, pedicles 1.15, spinous process 2.10 | Full |
| [Bennani 2022](https://doi.org/10.1016/j.compmedimag.2021.102011) | 30 | Ordinary uncalibrated X-rays were used to rebuild living lumbar spines, less accurately than calibrated systems. | 1.8 mm average (1.7-2.0 by level); 95% of errors within about 4.4 mm; largest gap per vertebra averaged 10.3 mm | Full |
| [Fang 2020](https://doi.org/10.1109/JAS.2019.1911528) | - | Two views plus one template CT rebuilt lumbar vertebrae. | 1.1 mm simulated; 1.2 mm clinical | Abstract |
| [Bayat 2020](https://doi.org/10.1007/978-3-030-59725-2_75) | - | A neural network rebuilt vertebrae from two simulated views. | Overlap 95.5% | Summary |
| [Kumar 2019](https://doi.org/10.1080/23311916.2019.1623854) | - | Two experts got similar models from the same X-rays. The patients' models were not checked against CT. | 1.3 mm between experts; 1.2 mm against CT on one cadaver spine (both largest-gap) | Full |
| [Whitmarsh 2013](https://doi.org/10.1016/j.media.2013.02.002) | 30 | Front and side DXA scans rebuilt L2-L4 shape and bone density. Shape error was about 1 mm, but vertebral body area matched CT only moderately. | 1.00 mm L2, 0.93 mm L3, 1.34 mm L4. Body area against CT: r 0.70, 0.69, 0.53 | Full |
| [Glaser 2012](https://doi.org/10.1097/BRS.0b013e3182518a15) | - | EOS two-view models matched CT closely, but were less accurate in the lumbar spine than the thoracic spine. Turning the spine up to 10° made no difference. | 1.05 mm average; 1.2 to 1.6 mm by region (RMS); largest errors about 4.7 mm | Full |
| [Zheng 2011](https://doi.org/10.1007/s11548-010-0515-7) | - | One side view plus a shape model could rebuild a scaled lumbar vertebra. | 0.7 to 1.6 mm; 4 cadaver spines | Abstract |
| [Kunkel 2011](https://doi.org/10.1111/j.1469-7580.2010.01323.x) | - | Vertebral body height alone, measurable on a side X-ray, predicted facet joint size. | Average error under 13%, except T12-L1 | Summary |
| [Zhang 2010](https://doi.org/10.1007/978-3-642-14515-5_321) | - | A geometry-based method was tested on two vertebrae only. | Under 2 mm | Abstract |
| [Humbert 2009](https://doi.org/10.1016/j.medengphy.2009.01.003) | 11 | Two calibrated views rebuilt vertebrae closely, a little better for the body than for the back of the vertebra. | 1.0 mm overall (95% within 2.7); body and pedicles 0.9, back of the vertebra 1.2. Quick version: 1.3 mm | Full |
| [Kolta 2008](https://doi.org/10.1007/s00198-007-0447-4) | 20 | Two DXA views gave vertebral size as well as shape. The only abstract here that reports vertebral body volume. | Body volume differed by 3.2%; area by 2.9% | Abstract |
| [Le Bras 2003](https://doi.org/10.1007/s00590-003-0074-5) | - | Detailed models from low-dose X-rays were close to CT. | 0.9 mm mean and 1.2 mm RMS, lumbar | Abstract |
| [Mitulescu 2002](https://doi.org/10.1007/s00586-002-0432-8) | 14 | The vertebral body was rebuilt well, the back part of the vertebra poorly. | 1.5 mm overall; 1.2 mm body and pedicles; 3.3 mm posterior arch | Full |

## Muscle size from X-ray (Study 3)

| Study | People | What it found | Key number | Read |
|---|---|---|---|---|
| [Suehara 2026](https://doi.org/10.1007/978-3-032-05141-7_17) | 77 | The same approach worked on low-dose EOS X-rays with little training data. | Volume r 0.75 to 0.84; iliacus 0.84 | Summary |
| [Kita 2026](https://doi.org/10.1186/s12967-026-08079-0) | 1,524 | Chest X-rays combined with health records estimated arm and leg lean mass. | r 0.93 (X-ray plus records) | Full |
| [Lee L 2026](https://doi.org/10.1007/s41999-026-01465-3) | 1,267 | A hip X-ray combined with age, sex, height, weight and BMI estimated arm and leg muscle mass. | R² 0.63 (X-ray plus clinical data) | Abstract |
| [Alipour 2025](https://doi.org/10.1093/radadv/umaf035) | 1,118 | Adding a chest X-ray to age, sex, height and weight did not improve the muscle estimate. | r 0.58 with or without the X-ray; X-ray alone 0.45 | Full |
| [Park 2025](https://doi.org/10.3390/healthcare13192488) | 157 | Muscle outlined on long leg X-rays tracked DXA muscle mass. | r 0.72 | Full |
| [Gu 2023](https://doi.org/10.1007/978-3-031-43990-2_47) | 539 | One hip X-ray gave the volume of each hip muscle closely. The AI reads the muscles in the image, not the bone shape. | Volume r 0.85 to 0.90; iliacus 0.87 | Summary |
| [Hwang D 2022](https://doi.org/10.3390/jcm11133612) | 403 | Muscle outlined on full-leg X-rays was the strongest input for spotting sarcopenia. | AUC 0.988 (whole model) | Full |
