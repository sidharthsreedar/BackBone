# BackBone study plan: vertebral shape and expected muscle

Sidharth Sreedar · written 26 December 2026, updated 1 January 2027 · working plan. The scoping review is [registered on OSF](https://osf.io/sahf9). The studies below are not registered yet

**Question:** does the 3D shape of the lumbar vertebrae predict trunk muscle size beyond age, sex, height, weight and vertebral size?

**Why it matters:** if it does, a person’s own skeleton can show how much muscle to expect, and how far below that they are.

**What is known:** searches of PubMed, Europe PMC, Scopus, Web of Science and Embase found no study that tests this. The closest, [Ashjaee 2026](https://doi.org/10.1007/s00586-026-09878-1) (1), used the center point of each vertebra, not its shape. Vertebral size on its own has been a weak or inconsistent predictor (7-9), so shape has to add something size does not. In the strongest warning, 510 men aged 65 and over, vertebral body size had no link with psoas or paraspinal muscle volume after adjusting for age, BMI, height and study site (7). In the jaw, shape did track muscle after size was removed (4).

**Single angles have been tested.** A few studies compared one simple angle of the vertebra with muscle area, mostly in patients, and they disagree. In 31 healthy men, facet joint angle was weakly linked with erector spinae at L4/L5 (r 0.40) but not in three other tests ([Sugawara 2016](https://doi.org/10.4184/asj.2016.10.5.886)). In 95 back pain patients, the side of the spine with the more front-facing facet joint had 10% smaller multifidus, 6% larger erector spinae and 5% larger psoas than the other side of the same person ([Xu 2016](https://doi.org/10.3233/BMR-160661)). In 122 surgery patients, a larger L5 lamina angle went with smaller multifidus after adjusting for age (r -0.25 to -0.28), but the L4 angle did not ([Yu 2021](https://doi.org/10.1177/23094990211012846)). Only the side-to-side study rules out body size. So the new part of this study is full 3D shape, in healthy adults, on top of body size.

**One or two parts have been tested, never all of them.** Targeted PubMed and web searches on 29 December 2026 looked for studies that compared the parts of the vertebra with muscle size. The closest is [Stokes 2005](https://doi.org/10.1016/j.math.2004.08.013): spinous process length and lamina width against multifidus area, at L4 and L5, by ultrasound (r 0.36-0.60 within each sex). The authors judged the links too weak to predict one person’s muscle, and did not test them on top of body size in one model. The same issue of that journal has a neck version, where spinous process length was used to predict deep neck muscle area in men ([Rankin 2005](https://doi.org/10.1016/j.math.2004.08.004), abstract only). In spinal stenosis patients, overgrown facet joints went with a smaller deep multifidus ([Chua 2022](https://doi.org/10.1002/ca.23923), abstract only). A second study of 68 stenosis patients agrees, for facet angle as well as overgrowth (r -0.29 to -0.48, [Zhong 2024](https://doi.org/10.3760/cma.j.cn121113-20240523-00310), abstract only), but in worn spines that may reflect wear, not natural shape. A third, in 231 back pain patients, mostly found no link ([Yu 2025](https://doi.org/10.1186/s40001-025-03609-w), abstract only). No study found measured every part of L1-L5 against each trunk muscle. In a [trial search of four databases](../review/search-flowcharts.md) the same day, we found no study that measured every part of the lumbar vertebrae against each trunk muscle. The final scoping review search will confirm or correct it.

## The three studies

1. **Pilot in 3D:** does shape add anything? This decides whether the other two go ahead.
2. **Demographic paper:** does it hold across age, sex, ancestry and body size in living people?
3. **2D to 3D:** how much of the signal can an ordinary X-ray recover?

## Study 1: pilot in 3D

**Scans:** 400 adults from the [New Mexico Decedent Image Database](https://nmdid.unm.edu/), a free research archive of more than 15,000 whole-body CTs with 1 mm slices (45). Take ages 20-60 with recorded height and weight, balanced by sex. Use only people with exactly five lumbar vertebrae. Exclude decomposition, spine trauma, spine surgery and wasting illness.

**Outcome:** total paraspinal muscle volume from L1 to L5. Every other trunk muscle that can be outlined reliably is a secondary outcome.

**Shape:** outline L1-L5 in 3D, line the bones up, remove size, and reduce each spine to about ten shape scores. Run it once with the vertebral bodies only and once with the processes included, because the back muscles attach there. In 120 healthy adults, spinous process length and lamina width tracked multifidus area within each sex (r 0.36-0.60) when height and weight mostly did not ([Stokes 2005](https://doi.org/10.1016/j.math.2004.08.013)). Bone and muscle were measured by the same ultrasound method there, so here outline them separately.

**Simple comparison:** also measure the L4/L5 facet joint angle and the L5 lamina angle, and test them on their own. If the ten shape scores do no better than those two angles, 3D shape is not worth the extra work.

**Part by part (added 29 December 2026, before any part was measured):** whole-shape scores say *how much* shape matters. This says *where*.

- **Parts:** vertebral body, pedicles, lamina, spinous process, transverse processes, superior articular processes and inferior articular processes, at each level from L1 to L5. Left and right are averaged. Side-to-side differences are not part of this project. The [parts page](vertebral-parts.md) defines each one and lists the references behind it.
- **Measures:** volume of every part (main measure). Also spinous process length, transverse process length and lamina width.
- **Muscles:** multifidus, erector spinae, psoas and quadratus lumborum.
- **Main pairs, chosen in advance from where the muscles attach and from Stokes 2005.** Each uses the part’s volume summed over L1-L5:

| Muscle | Parts |
| --- | --- |
| Multifidus | Spinous process, lamina, superior articular process |
| Erector spinae | Spinous process, transverse process |
| Psoas | Vertebral body, transverse process |
| Quadratus lumborum | Transverse process |

- **Weakest pair:** vertebral body and psoas could easily come up empty, because vertebral body size did not track psoas volume in older men (7). The bony processes were not tested there.
- **Test:** does the part add anything after age, sex, height, weight, total vertebral volume and L1-L5 length? Correct the eight main pairs for multiple testing (Holm).
- **Proposed after the pilot, 1 January 2027, not final until Study 1 is registered:** the pilot found a link between [lamina width and multifidus](../pilot/RESULTS.md#the-seven-parts-of-the-vertebra). Study 1 would test it in new people, as the mean width of the lamina over L1-L5:
  1. **Main test:** lamina width with multifidus, the only one of the four muscles that attaches to the lamina.
  2. **Second test:** lamina width with erector spinae, tested with and without multifidus in the model.
  3. **Comparison:** lamina width with psoas. No link is expected. A link here would suggest that lamina width only stands in for overall muscle size.
  4. Quadratus lumborum is reported, but is not a main test.
- **Everything else is exploratory.** Seven parts, five levels and four muscles make 140 volume comparisons, so about 7 would pass p < 0.05 by chance alone. Report all 140 with confidence intervals, whatever they show.
- **Tool:** [Spine_Subregions](https://github.com/MICN-Lab/Spine_Subregions) ([Da Mutten 2026](https://doi.org/10.1007/s10278-026-02169-7)), which splits the thoracic and lumbar vertebrae into these seven parts on CT. It labels parts but not levels, so combine it with the TotalSegmentator L1-L5 outlines. Its license covers academic, non-commercial use. Check it by eye on a few people before using it on everyone.
- **Order:** first in the 100 healthy volunteers as an exploratory look, in a second pass after the current run ends. Then fix the method, register it with Study 1, and test it in the 400 new adults.
- **Limits:** the volunteers’ scans have 2 mm slices, which is coarse for the articular processes and lamina. A bigger attachment site may not mean a bigger muscle: in exercised sheep, attachment sites did not reflect muscle size (50).

**Models, each added to the last and tested on people the model has not seen:**

| Model | Adds | Tests |
| --- | --- | --- |
| 1 | Age, sex | Starting point |
| 2 | Height, weight | Standard body-size baseline (22-33); height² and height × mass run as alternatives (3, 28) |
| 3 | Vertebral volume, L1-L5 length | Whether bone size helps (3, 7-21) |
| 4 | Lumbar curve, vertebral positions | What Ashjaee used (1), plus spine curve (34-36) |
| 5 | **3D shape** | **The new question** |

**Why 400:** if the earlier models explain 60% of muscle volume, 400 people give 90% power to detect shape adding 2 percentage points. This assumes ten shape scores and twelve other predictors, so recheck it after the first 50 scans.

**Go:** model 5 beats model 4 in unseen people, the 95% confidence interval excludes zero, and the gain is larger than the error from outlining the same scan twice.

**Check within each sex:** repeat models 2 to 5 in men alone and in women alone, without sex in the model, and report shape’s gain for each. Otherwise shape could look useful only because it tells the sexes apart. In one MRI study of 24 young adults, sex made up 78-93% of what the models explained above L5/S1 ([Jorgensen 2003](https://doi.org/10.1016/S0268-0033%2803%2900027-5)). Body size also explains less within one sex: height and weight gave r² 0.26 for erector spinae in 96 women ([Chaffin 1990](https://doi.org/10.1016/0268-0033%2890%2990026-3)), and in 605 adults aged 20-59, weight correlated only 0.55-0.59 with back muscle area within each sex ([Yang 2022](https://doi.org/10.1259/bjr.20210371)). About 200 people of each sex therefore gives only about 25-50% power for a 2-point gain, so look for a gain of similar size in both sexes rather than requiring each to pass on its own.

**Area or volume matters for height:** in 2,367 kidney donor candidates, trunk muscle area rose with height to a power of about 1 at every level from T10 to L5 ([Derstine 2024](https://doi.org/10.1038/s41598-024-71613-x)). So height² over-corrects area. Volume also includes the length of the spine, so its power should be closer to 2. That is reasoning, not a published result. Estimate the power from the study scans and report it for both area and volume.

**First result, models 1 and 2 (27 December 2026):** run on the public [Michigan dataset](https://doi.org/10.7302/ccds-9q38), using 2,171 kidney donor candidates aged 20-60 with an L3 slice. The outcome is total trunk muscle area at L3, not paraspinal volume, so these numbers are a guide and not this study’s baseline. In people the model had not seen, age and sex explained 73% and adding height and weight raised it to 82%. Within one sex, model 2 explained 40% in women and 38% in men. Height², or height × mass, did no better than plain height and weight.

**Second result, models 1 to 3 in our pilot (1 January 2027):** L1-L5 muscle volume in 96 healthy volunteers aged 22-88. For all four muscles together, age and sex explained 69% in people the model had not seen, height and weight raised it to 80%, and bone volume and spine length to 84%. With muscle divided by spine length, the last step fell to 1 point (77% to 78%). Exploratory. [Full findings](../pilot/RESULTS.md).

**Number of lumbar vertebrae (added 1 January 2027):** 4 of the 100 pilot volunteers have four or six lumbar vertebrae, and 96 have five. **Rule for the pilot and Study 1: only people with exactly five lumbar vertebrae are included.** They are counted in every scan from the ribs and sacrum, and the number left out is reported. In Study 1 the count is done before any muscle result is looked at, and the rule was set before any New Mexico scan was requested. In the pilot, the rule was set after the first results were seen.

**What it changes:** report shape’s gain as a share of the muscle variation that body size leaves unexplained, as well as in percentage points. A 2-point gain means different things when the baseline is 82%, 60% or 40%. With 400 people the study can detect shape explaining 5% of what is left over, whatever the baseline. With 200 people of one sex it can detect about 10%.

**Stop:** shape adds nothing beyond model 4. Publish that result, and do not build studies 2 and 3 on shape.

**Main limits:** these are deceased people lying flat, so use muscle volume and not density (46). Confirm the result in living people before making any clinical claim.

## Study 2: demographic paper

**Question:** does the locked model from study 1 predict muscle equally well across age, sex, ancestry and body size in living people?

**Scans:** MRI or CT is required, because an ordinary X-ray cannot measure trunk muscle volume. Where the same person also has a lumbar X-ray, save it: those pairs become the data for study 3.

**Where to get them:**

- **MRI from a clinic or hospital**, with ethics approval. This is the best fit, because X-ray pairs are common in spine care. Start with people scanned for reasons other than back pain where possible.
- **[MESA](https://doi.org/10.1002/jbmr.4634), a US cohort with abdominal CT.** One analysis had 1,923 people: 40% White, 26% Hispanic, 21% Black and 13% Chinese. Treat it as a backup: the scans cover only part of the lumbar spine [in 6 mm slices](https://escholarship.org/uc/item/1dh827tf), which is probably too coarse for detailed shape. It could still test the simpler size models.

**Main result:** prediction error in each group, and whether the model runs high or low for any of them. Report differences between groups as differences in model accuracy, not as a normal value for each race.

**Check first:** the model learns from CT, so test it on people who have both CT and MRI before using it on MRI.

## Study 3: 2D to 3D

**Question:** how much of the 3D prediction survives with only an X-ray?

**Step 1, simulated X-rays:** make front and side X-rays from the study 1 CTs. The same person then has the X-ray, the true 3D shape and the true muscle volume.

**Step 2, compare in the same people:** side view only, then front and side views, then full 3D. Two views can already rebuild lumbar vertebrae to within about [0.85 mm](https://doi.org/10.1002/mp.70570) with a calibrated system. Ordinary uncalibrated X-rays did worse, about [1.8 mm](https://doi.org/10.1016/j.compmedimag.2021.102011).

**Step 3, real X-rays:** repeat with the X-ray and MRI pairs saved in study 2.

**Success:** two views keep most of the gain that 3D shape added in study 1. If one side view does nearly as well, this could work on X-rays that clinics already take.

## References

55 sources, grouped by what they do for this project. Numbers in parentheses in the plan point here. How deeply each paper has been read is tracked in [review/studies.csv](../review/studies.csv).

### Closest to the idea

| # | Reference | Why it is here |
| --- | --- | --- |
| 1 | Ashjaee N, Street J, Fels S, et al. [Machine learning outperforms anthropometric scaling in predicting muscle parameters and spinal loading: a subject-specific musculoskeletal modeling study](https://doi.org/10.1007/s00586-026-09878-1). *European Spine Journal*. 2026;35(11):7009-7018. | Main competitor. Predicts trunk muscle force and path from vertebral center points, not shape. |
| 2 | Preininger B, Schmorl K, von Roth P, et al. [A formula to predict patients’ gluteus medius muscle volume from hip joint geometry](https://doi.org/10.1016/j.math.2011.02.003). *Manual Therapy*. 2011;16(5):447-451. | Related idea in one hip muscle: weight, sex and two hip distances predict gluteus medius volume (R² 0.68). It does not report what the bone measures add on their own. |
| 3 | Riem L, Pinette M, DuCharme O, et al. [Big bones mean big muscles: an MRI-based dataset of muscle-bone-body size relationships across 70 human muscles of the upper limb, trunk, and lower limb](https://doi.org/10.1152/japplphysiol.00772.2025). *Journal of Applied Physiology*. 2026;140(1):1-19. | Bone volume beat height × mass in 63 of 70 muscles. Did not analyze bone shape. |
| 4 | Sella-Tunis T, Pokhojaev A, Sarig R, et al. [Human mandibular shape is associated with masticatory muscle force](https://doi.org/10.1038/s41598-018-24293-3). *Scientific Reports*. 2018;8(1):6042. | Bone shape tracked muscle size in the jaw after removing size (r 0.73 in men, 0.70 in women). |
| 5 | Farsi S, Naserkhaki S. [Measurements of the Lumbar Spine Anatomical Parameters for Use in Musculoskeletal Modeling](https://doi.org/10.1109/ICBME57741.2022.10052881). *2022 29th National and 7th International Iranian Conference on Biomedical Engineering (ICBME)*. 2022:145-148. | Built 3D vertebrae and measured trunk muscles in the same 48 people, but never linked them. |
| 6 | Kaptan M, Wang Y, de Boer A, et al. [Patterns of Muscle Health in Single- and Multi-Site Chronic Pain: A UK Biobank Normative Modeling Study](https://doi.org/10.64898/2026.06.19.26356062). *medRxiv*. 2026. | Healthy-based muscle scores from age, sex, height and weight. No bone measure. Preprint. |

### Vertebral size and muscle size

| # | Reference | Why it is here |
| --- | --- | --- |
| 7 | Marshall L, Holton K, Zmuda J, et al. Lumbar vertebral bone density is positively associated with psoas muscle mass among elderly men. *Journal of Bone and Mineral Research*. 2011;26(Suppl 1). Conference abstract. | Strongest warning. In 510 older men, vertebral area was not associated with psoas or paraspinal volume after adjusting for body size. |
| 8 | Kutaiba N, Dobson J, Finnis M, et al. [The identification of an optimal body size parameter to adjust skeletal muscle area on chest CT in COVID-19 patients](https://doi.org/10.22540/JFSF-09-016). *Journal of Frailty, Sarcopenia and Falls*. 2024;9(1):16-24. | Vertebral area and height tied: 23% and 22% of paravertebral muscle area explained, in 48 ICU patients. |
| 9 | Mandelli F, Nüesch C, Zhang Y, et al. [Assessing Fatty Infiltration of Paraspinal Muscles in Patients With Lumbar Spinal Stenosis: Goutallier Classification and Quantitative MRI Measurements](https://doi.org/10.3389/fneur.2021.656487). *Frontiers in Neurology*. 2021;12:656487. | Height tracked paraspinal area better (r about 0.7) than vertebral area did (r about 0.45), in 18 patients. |
| 10 | Cooper R, Holli S, Jayson M. [Gender variation of human spinal and paraspinal structures](https://doi.org/10.1016/0268-0033%2892%2990025-Y). *Clinical Biomechanics*. 1992;7(2):120-124. | L4 area, paraspinal area and psoas area each rose with body weight in 92 back pain patients. |
| 11 | Fouquet B, Soutif D, Cotty P, et al. Computed tomography scan of lumbar muscles (translated title). *Annales de Readaptation et de Medecine Physique*. 1991;34(6):461-466. | In 14 normal patients, every muscle measured correlated with L3 vertebral area. |
| 12 | Pravdyuk N, Novikova A, Shostak N, et al. [Spinal Sarcopenia in Patients with Spinal Osteoarthritis Across Different Age Groups: Clinical and MRI Characteristics](https://doi.org/10.1101/2025.02.11.25321878). *medRxiv*. 2025. | Vertebral body thickness correlated with paraspinal area (r 0.58) in patients. Preprint. |
| 13 | Been E, Shefi S, Kalichman L, et al. [Cross-sectional area of lumbar spinal muscles and vertebral endplates: a secondary analysis of 91 computed tomography images of children aged 2–20](https://doi.org/10.1111/joa.12838). *Journal of Anatomy*. 2018;233(3):358-369. | Compares growth of vertebral endplates and spinal muscles in children. They did not peak at the same age. |
| 14 | Aksoy O, Çırpın R, Sayar Ş, et al. [Subtle anterior wedging of the L1 vertebra on lumbar MRI: association with body mass index but not with paraspinal muscle size or fat signal](https://doi.org/10.1007/s00586-026-10535-w). *European Spine Journal*. 2026. | One simple shape measure, L1 wedging, was not associated with any of 12 muscle measures. |
| 15 | Bekele BM, Moritz I, Ryang YM. [Muscle Quality Over Quantity: Paraspinal and Psoas Muscle Fat Infiltration Distinguishes Patients With Osteoporotic Vertebral Fractures From Matched Controls](https://doi.org/10.1177/21925682261441239). *Global Spine Journal*. 2026;16(7):3492-3502. | Muscle divided by vertebral body size was lower in fracture patients, while raw muscle area was similar. |

### Muscle divided by bone

| # | Reference | Why it is here |
| --- | --- | --- |
| 16 | Tomov M, Alvi MA, Elminawy M, et al. [An Objective and Reliable Method for Identifying Sarcopenia in Lumbar Spine Surgery Patients: Using Morphometric Measurements on Computed Tomography Imaging](https://doi.org/10.31616/asj.2019.0319). *Asian Spine Journal*. 2020;14(6):814-820. | Spine version: paravertebral muscle ÷ vertebral body area, as T-scores against healthy controls. |
| 17 | Bahat G, Ozturk S, Babacan O, et al. Cut-offs for a promising index to evaluate low muscle mass: CT-based measurement of psoas muscle area adjusted for vertebral area. *European Geriatric Medicine*. 2022;13(Suppl 1):S92. Conference abstract. | Healthy cutoffs for psoas ÷ vertebral area from 482 young liver donors. |
| 18 | Lau H, Lam P, Tan S, et al. The spectrum of sarcopenia: establishing normative data for psoas major cross-sectional area and radiodensity in healthy Australian adults. *Journal of Medical Imaging and Radiation Oncology*. 2022;66(Suppl 1):110-111. Conference abstract. | Healthy psoas ÷ vertebral area values from 143 adults. |
| 19 | Wang Y, Zhai W, Zhou Q, et al. [Automated 3D chest CT muscle segmentation–derived model development and explanation in discrimination of normal, preserved ratio impaired spirometry, and COPD: a multicenter study](https://doi.org/10.1186/s13244-026-02384-4). *Insights into Imaging*. 2026;17(1):214. | Uses 3D erector spinae volume relative to vertebral volume on chest CT. |
| 20 | Levin JM, Satir OB, Hurley ET, et al. [Deep learning for automated 3D assessment of rotator cuff muscle atrophy and fat infiltration prior to total shoulder arthroplasty](https://doi.org/10.1016/j.jse.2025.07.025). *Journal of Shoulder and Elbow Surgery*. 2026;35(3):e490-e504. | Shoulder version: muscle ÷ scapula volume as T-scores. |
| 21 | Maden-Wilkinson TM, McPhee JS, Rittweger J, et al. [Thigh muscle volume in relation to age, sex and femur volume](https://doi.org/10.1007/s11357-013-9571-6). *AGE*. 2014;36(1):383-393. | Thigh version: muscle volume followed femur volume (R² 0.76) better than height (R² 0.49). |

### Muscle predicted from body size: the baselines to beat

| # | Reference | Why it is here |
| --- | --- | --- |
| 22 | Reid JG, Costigan PA, Comrie W. [Prediction of Trunk Muscle Areas and Moment Arms by Use of Anthropometric Measures](https://doi.org/10.1097/00007632-198704000-00015). *Spine*. 1987;12(3):273-275. | Early equations for psoas, erector spinae and rectus abdominis area from body measurements. |
| 23 | Wood S, Pearsall D, Ross R, et al. [Trunk muscle parameters determined from MRI for lean to obese males](https://doi.org/10.1016/0268-0033%2895%2900018-6). *Clinical Biomechanics*. 1996;11(3):139-144. | Equations from 26 lean to obese men. |
| 24 | Gibbons LE, Videman T, Battié MC, et al. [Determinants of Paraspinal Muscle Cross-sectional Area in Male Monozygotic Twins](https://doi.org/10.1093/ptj/78.6.602). *Physical Therapy*. 1998;78(6):602-610. | In 65 pairs of identical twins, shared genes and early environment explained 66-73% of paraspinal area beyond age. |
| 25 | Marras W, Jorgensen M, Granata K, et al. [Female and male trunk geometry: size and prediction of the spine loading trunk muscles derived from MRI](https://doi.org/10.1016/S0268-0033%2800%2900046-2). *Clinical Biomechanics*. 2001;16(1):38-46. | Separate equations for women and men, T8 to S1. |
| 26 | Seo A, Lee JH, Kusaka Y. [Estimation of Trunk Muscle Parameters for a Biomechanical Model by Age, Height and Weight](https://doi.org/10.1539/joh.45.197). *Journal of Occupational Health*. 2003;45(4):197-201. | In 250 adults, weight alone gave a multiple correlation of 0.58 (men) and 0.47 (women) for erector spinae area. |
| 27 | Anderson DE, D’Agostino JM, Bruno AG, et al. [Regressions for estimating muscle parameters in the thoracic and lumbar trunk for use in musculoskeletal modeling](https://doi.org/10.1016/j.jbiomech.2011.10.004). *Journal of Biomechanics*. 2012;45(1):66-75. | Equations for trunk muscle area, T6 to L5, from sex, age, height and weight in 100 adults. |
| 28 | Handsfield GG, Meyer CH, Hart JM, et al. [Relationships of 35 lower limb muscles to height and body mass quantified using MRI](https://doi.org/10.1016/j.jbiomech.2013.12.002). *Journal of Biomechanics*. 2014;47(3):631-638. | In the legs of 24 people, height × mass explained 92% of muscle volume, mass alone 85% (not significantly different) and bone volume 75%. |
| 29 | Gungor C, Tang R, Sesek RF, et al. [Prediction Models for the Erector Spinae Muscle Cross-Sectional Area](https://doi.org/10.1115/1.4029984). *Journal of Biomechanical Engineering*. 2015;137(7):071012. | Erector spinae area from sex, height and weight, with expected error under 15%. |
| 30 | Hwang J, Dufour JS, Knapik GG, et al. [Prediction of magnetic resonance imaging-derived trunk muscle geometry with application to spine biomechanical modeling](https://doi.org/10.1016/j.clinbiomech.2016.06.001). *Clinical Biomechanics*. 2016;37:60-64. | Sex, body mass and height were the best predictors of trunk muscle size. |
| 31 | Gungor C, Tang R, Sesek RF, et al. [Regression Models for the Erector Spinae Muscle Mass (ESMM) Cross-Sectional Area: Asymptomatic Populations](https://doi.org/10.1115/1.4043558). *Journal of Biomechanical Engineering*. 2019;141(8):081009. | Lean mass and ankle, wrist and head indexes predicted erector spinae area. Body frame, not vertebrae. |
| 32 | Allaire BT, Mousavi SJ, James JN, et al. [Dependence of trunk muscle size and position on age, height, and weight in a multi-ethnic cohort of middle-aged and older men and women](https://doi.org/10.1016/j.jbiomech.2023.111710). *Journal of Biomechanics*. 2023;157:111710. | Largest baseline: 507 adults, T4 to L4, with a prediction program. |
| 33 | Krkoska P, Kokosova V, Dostal M, et al. [Assessment of lumbar paraspinal muscle morphology using mDixon Quant magnetic resonance imaging (MRI): a cross-sectional study in healthy subjects](https://doi.org/10.21037/qims-23-1796). *Quantitative Imaging in Medicine and Surgery*. 2024;14(8):6015-6035. | In healthy adults, age, sex and weight explained 37% (multifidus) to 77% (erector spinae) of muscle volume. |

### Spine curve and muscle

| # | Reference | Why it is here |
| --- | --- | --- |
| 34 | Meakin JR, Fulford J, Seymour R, et al. [The relationship between sagittal curvature and extensor muscle volume in the lumbar spine](https://doi.org/10.1111/joa.12047). *Journal of Anatomy*. 2013;222(6):608-614. | Age and lower lumbar curve explained nearly half of extensor muscle volume in 37 women. |
| 35 | Menezes-Reis R, Bonugli GP, Salmon CEG, et al. [Relationship of spinal alignment with muscular volume and fat infiltration of lumbar trunk muscles](https://doi.org/10.1371/journal.pone.0200198). *PLOS ONE*. 2018;13(7):e0200198. | Spinal alignment was only weakly related to lumbar muscle volume (r about 0.2-0.3). |
| 36 | Castillo ER, Hsu C, Mair RW, et al. [Testing biomechanical models of human lumbar lordosis variability](https://doi.org/10.1002/ajpa.23189). *American Journal of Physical Anthropology*. 2017;163(1):110-121. | Stronger backs and more motion went with a deeper lumbar curve in 30 adults. |

### Vertebral shape and spine models

| # | Reference | Why it is here |
| --- | --- | --- |
| 37 | Knapik GG, Mendel E, Bourekas E, et al. [Impact of vertebrae shape variation on lumbar spine loading: an image-based computational modeling study](https://doi.org/10.1007/s00586-026-09804-5). *European Spine Journal*. 2026;35(10):6507-6521. | Models natural variation in vertebral shape, but for spinal load, not muscle size. |
| 38 | Knapik GG, Mendel E, Bourekas E, et al. [Sex- and Age-Related Variation in Vertebral Geometry Influences Lumbar Spine Loading: An Image-Based Computational Modeling Study](https://doi.org/10.1007/s10439-026-04248-w). *Annals of Biomedical Engineering*. 2026. | Same approach by sex and age. |
| 39 | Bruno AG, Mokhtarzadeh H, Allaire BT, et al. [Incorporation of CT-based measurements of trunk anatomy into subject-specific musculoskeletal models of the spine influences vertebral loading predictions](https://doi.org/10.1002/jor.23524). *Journal of Orthopaedic Research*. 2017;35(10):2164-2173. | Adding each person’s spine curve and muscle to a model changed vertebral load by -54% to +45%. |
| 40 | Tang R, Gungor C, Sesek RF, et al. [Prediction models for the cross-sectional areas of lower lumbar intervertebral discs and vertebral endplates](https://doi.org/10.1016/j.ergon.2019.03.006). *International Journal of Industrial Ergonomics*. 2019;72:12-34. | The reverse question: predicts endplate and disc area from body measurements. |
| 41 | Farsi S, Naserkhaki S. [Evaluating Spinal Load by Geometrically Subject-Specific Musculoskeletal Modeling](https://doi.org/10.1109/ICBME61513.2023.10488607). *2023 30th National and 8th International Iranian Conference on Biomedical Engineering (ICBME)*. 2023:76-79. | Follow-up in the same 48 people. Muscle size is an input, not a prediction. |

### Healthy reference values

| # | Reference | Why it is here |
| --- | --- | --- |
| 42 | Wachinger C, Renger B, Späth C, et al. [Body Charts from CT Segmentations across the Adult Lifespan: Large-scale Cross-sectional and Longitudinal Analyses](https://doi.org/10.1148/ryai.250506). *Radiology: Artificial Intelligence*. 2026;8(2):e250506. | Age and sex charts for CT structures in a very large sample. Normal values alone are not new. |
| 43 | Druckmann I, Schwartz D, Rotem N, et al. [Skeletal muscle size and quality in healthy kidney donors, normal range and clinical associations](https://doi.org/10.1038/s41598-024-76188-1). *Scientific Reports*. 2024;14(1):25257. | Psoas reference values from 384 healthy kidney donors. |
| 44 | Gurusamy P, Larsen BA, Allen RT, et al. [Density and Fat Fraction of the Psoas, Paraspinal, and Oblique Muscle Groups Are Associated With Lumbar Vertebral Bone Mineral Density in a Multi-Ethnic Community-Living Population: The Multi-Ethnic Study of Atherosclerosis](https://doi.org/10.1002/jbmr.4634). *Journal of Bone and Mineral Research*. 2022;37(8):1537-1544. | Trunk muscle and vertebral bone density in 1,923 MESA participants from four ethnic groups. |

### Scans and methods

| # | Reference | Why it is here |
| --- | --- | --- |
| 45 | Berry SD, Edgar HJ. [Announcement: The New Mexico decedent image database](https://doi.org/10.1016/j.fri.2021.200436). *Forensic Imaging*. 2021;24:200436. | Describes the pilot’s scan source. |
| 46 | Okuma H, Gonoi W, Ishida M, et al. [Comparison of Attenuation of Striated Muscle between Postmortem and Antemortem Computed Tomography: Results of a Longitudinal Study](https://doi.org/10.1371/journal.pone.0111457). *PLoS ONE*. 2014;9(11):e111457. | Muscle density on CT rises after death, which is why the pilot uses volume. |
| 47 | Wasserthal J, Breit HC, Meyer MT, et al. [TotalSegmentator: Robust Segmentation of 104 Anatomic Structures in CT Images](https://doi.org/10.1148/ryai.230024). *Radiology: Artificial Intelligence*. 2023;5(5):e230024. | Free tool that outlines vertebrae and other structures on CT. |
| 48 | Burian E, Rohrmeier A, Schlaeger S, et al. [Lumbar muscle and vertebral bodies segmentation of chemical shift encoding-based water-fat MRI: the reference database MyoSegmenTUM spine](https://doi.org/10.1186/s12891-019-2528-x). *BMC Musculoskeletal Disorders*. 2019;20(1):152. | Open MRI set: 54 healthy adults with vertebral bodies and lumbar muscles outlined. |
| 49 | Yu W, Zhu Z, Wang C, et al. [Accurate automated 3D lumbar spine reconstruction from biplanar X-rays using multi-task deep learning and anatomy-aware optimization](https://doi.org/10.1002/mp.70570). *Medical Physics*. 2026;53(8):e70570. | Rebuilds lumbar vertebrae in 3D from two X-ray views, to within about 0.85 mm. |

### Limits of the idea, function and pain

| # | Reference | Why it is here |
| --- | --- | --- |
| 50 | Zumwalt A. [The effect of endurance exercise on the morphology of muscle attachment sites](https://doi.org/10.1242/jeb.02028). *Journal of Experimental Biology*. 2006;209(3):444-454. | Muscle attachment sites did not reflect muscle size in exercised sheep. |
| 51 | Junno JA, Paananen M, Karppinen J, et al. [Age-related trends in vertebral dimensions](https://doi.org/10.1111/joa.12295). *Journal of Anatomy*. 2015;226(5):434-439. | Checks whether vertebral size changes with age. |
| 52 | Ranger TA, Cicuttini FM, Jensen TS, et al. [Paraspinal muscle cross-sectional area predicts low back disability but not pain intensity](https://doi.org/10.1016/j.spinee.2018.12.004). *The Spine Journal*. 2019;19(5):862-868. | Paraspinal size tracked later disability, not pain intensity. |
| 53 | Fortin M, Gibbons LE, Videman T, et al. [Do variations in paraspinal muscle morphology and composition predict low back pain in men?](https://doi.org/10.1111/sms.12301). *Scandinavian Journal of Medicine & Science in Sports*. 2015;25(6):880-887. | Few paraspinal measures predicted later back pain in men. |
| 54 | Wesselink EO, Pool-Goudzwaard A, De Leener B, et al. [Investigating the associations between lumbar paraspinal muscle health and age, BMI, sex, physical activity, and back pain using an automated computer-vision model: a UK Biobank study](https://doi.org/10.1016/j.spinee.2024.02.013). *The Spine Journal*. 2024;24(7):1253-1266. | Large UK Biobank study of paraspinal muscle and chronic back pain. Differences were small. |
| 55 | Kalli I, Niglas M, Naeini MK, et al. [Paraspinal muscle quality in chronic low back pain: a systematic review and meta-analysis of muscle atrophy and fat infiltration](https://doi.org/10.1007/s00586-025-09454-z). *European Spine Journal*. 2026;35(5):2693-2711. | Pooled studies: muscle loss and fat in chronic back pain. |
