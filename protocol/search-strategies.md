# Search strategies

These are the exact strings used in the first pass, 24-27 December 2026. No language, date or species limits were set. The final search will rerun every string on one date (see [the protocol](scoping-review-protocol.md)).

| Search | Database | Found | First-pass date |
|---|---|---|---|
| A. Vertebra, body size and trunk muscle | PubMed | 534 (three strings joined) | 24-26 Dec 2026 |
| A | Web of Science Core Collection | 367 | 26 Dec 2026 |
| A | Scopus | 657 | 26 Dec 2026 |
| A | Embase | 514 | 26 Dec 2026 |
| B. X-ray to 3D | PubMed | 346 | 27 Dec 2026 |
| B | Scopus | 347 | 27 Dec 2026 |
| C. Healthy muscle size | PubMed | 654 | 27 Dec 2026 |
| D. Bone shape and muscle size | PubMed | 48 | 27 Dec 2026 |

A second PubMed version of search A, trimmed to match the Scopus string, found 322. The two PubMed versions together gave 641 different papers. Earlier, narrower strings in Scopus (29) and Web of Science (26) missed known papers and were replaced.

About 160 Embase records, mostly conference abstracts, were screened by title but are not in the screening files, because Embase was exported as PDF pages.

## Gaps to close in the final search

- B was not run in Web of Science or Embase.
- C and D were run in PubMed only.
- No string targets spine curve. A web check found at least one study the searches missed.

## A. Vertebra, body size and trunk muscle

### PubMed, three strings joined with OR

```text
(paraspinal[tiab] OR "paravertebral muscle"[tiab] OR "paravertebral muscles"[tiab] OR multifidus[tiab] OR psoas[tiab] OR "erector spinae"[tiab] OR "quadratus lumborum"[tiab] OR "trunk muscle"[tiab] OR "trunk muscles"[tiab] OR "back muscle"[tiab] OR "back muscles"[tiab] OR "lumbar muscle"[tiab] OR "lumbar muscles"[tiab] OR "spinal muscle"[tiab] OR "spinal muscles"[tiab] OR "spine muscles"[tiab] OR (muscle*[tiab] AND "musculoskeletal model*"[tiab] AND (spine[tiab] OR spinal[tiab]))) AND ("vertebral area"[tiab] OR "vertebral body area"[tiab] OR "vertebral size"[tiab] OR "vertebral body size"[tiab] OR "vertebral volume"[tiab] OR "vertebral body volume"[tiab] OR "vertebral shape"[tiab] OR "vertebral body shape"[tiab] OR "vertebral morphology"[tiab] OR "vertebral morphometry"[tiab] OR "vertebral geometry"[tiab] OR "vertebral dimensions"[tiab] OR "vertebral body dimensions"[tiab] OR "vertebral body cross-sectional area"[tiab] OR "vertebral cross-sectional area"[tiab] OR "vertebral centroid"[tiab] OR "vertebral centroids"[tiab] OR "vertebral wedging"[tiab] OR "anterior wedging"[tiab] OR "vertebral bodies"[tiab] OR "spinal structures"[tiab] OR "spine shape"[tiab] OR "statistical shape"[tiab] OR "shape model"[tiab] OR "geometric morphometric"[tiab] OR "geometric morphometrics"[tiab] OR "bone volume"[tiab] OR "bone size"[tiab] OR muscle-to-bone[tiab] OR "muscle to bone"[tiab] OR muscle/bone[tiab] OR "muscle-bone ratio"[tiab] OR "transverse process"[tiab] OR "spinous process"[tiab] OR "endplate area"[tiab] OR "vertebral body ratio"[tiab] OR "vertebral ratio"[tiab] OR "vertebra ratio"[tiab]) AND ("muscle size"[tiab] OR "muscle volume"[tiab] OR "muscle volumes"[tiab] OR "muscle area"[tiab] OR "muscle mass"[tiab] OR "muscle parameters"[tiab] OR "muscle geometry"[tiab] OR "muscle morphology"[tiab] OR "cross-sectional area"[tiab] OR "cross-sectional areas"[tiab] OR "muscle index"[tiab] OR sarcopenia[tiab])
```

```text
(paraspinal[tiab] OR "paravertebral muscle"[tiab] OR "paravertebral muscles"[tiab] OR multifidus[tiab] OR psoas[tiab] OR "erector spinae"[tiab] OR "quadratus lumborum"[tiab] OR "trunk muscle"[tiab] OR "trunk muscles"[tiab] OR "back muscle"[tiab] OR "back muscles"[tiab] OR "lumbar muscle"[tiab] OR "lumbar muscles"[tiab] OR "spinal muscle"[tiab] OR "spinal muscles"[tiab] OR "spine muscles"[tiab] OR (muscle*[tiab] AND "musculoskeletal model*"[tiab] AND (spine[tiab] OR spinal[tiab]))) AND (anthropometr*[tiab] OR "body height"[tiab] OR normative[tiab] OR "reference values"[tiab] OR "subject-specific"[tiab] OR scaling[tiab] OR normalized[tiab] OR normalised[tiab]) AND ("muscle size"[tiab] OR "muscle volume"[tiab] OR "muscle volumes"[tiab] OR "muscle area"[tiab] OR "muscle mass"[tiab] OR "muscle parameters"[tiab] OR "muscle geometry"[tiab] OR "muscle morphology"[tiab] OR "cross-sectional area"[tiab] OR "cross-sectional areas"[tiab] OR "muscle index"[tiab] OR sarcopenia[tiab])
```

```text
(paraspinal[tiab] OR "paravertebral muscle"[tiab] OR "paravertebral muscles"[tiab] OR multifidus[tiab] OR psoas[tiab] OR "erector spinae"[tiab] OR "quadratus lumborum"[tiab] OR "trunk muscle"[tiab] OR "trunk muscles"[tiab] OR "back muscle"[tiab] OR "back muscles"[tiab] OR "lumbar muscle"[tiab] OR "lumbar muscles"[tiab] OR "spinal muscle"[tiab] OR "spinal muscles"[tiab] OR "spine muscles"[tiab] OR (muscle*[tiab] AND "musculoskeletal model*"[tiab] AND (spine[tiab] OR spinal[tiab]))) AND ("muscle size"[tiab] OR "muscle volume"[tiab] OR "muscle volumes"[tiab] OR "muscle area"[tiab] OR "muscle mass"[tiab] OR "muscle parameters"[tiab] OR "muscle geometry"[tiab] OR "muscle morphology"[tiab] OR "cross-sectional area"[tiab] OR "cross-sectional areas"[tiab] OR "muscle index"[tiab] OR sarcopenia[tiab]) AND height[tiab] AND weight[tiab] AND (predict*[tiab] OR regress*[tiab] OR estimat*[tiab])
```

### Scopus, advanced search

```text
TITLE-ABS-KEY((paraspinal OR paravertebral OR multifidus OR psoas OR "erector spinae" OR "trunk muscle" OR "trunk muscles" OR "trunk musculature" OR "back muscle" OR "back muscles" OR "lumbar muscle" OR "lumbar muscles" OR "spinal loading" OR "spinal loads") AND ("muscle size" OR "muscle volume" OR "muscle volumes" OR "muscle area" OR "muscle areas" OR "muscle parameters" OR "muscle geometry" OR "muscle morphology" OR "muscle segmentation" OR "cross-sectional area" OR "cross-sectional areas") AND (("vertebral area" OR "vertebral body area" OR "VB area" OR "vertebral size" OR "vertebral body size" OR "vertebral volume" OR "vertebral body volume" OR "vertebral shape" OR "vertebral morphology" OR "vertebral geometry" OR "vertebral dimensions" OR "vertebral centroid" OR "vertebral centroids" OR "vertebral wedging" OR "anterior wedging" OR "vertebral bodies" OR "statistical shape" OR "shape model" OR "geometric morphometrics" OR "bone volume" OR "bone size" OR "spinous process" OR "transverse process" OR "spinal structures" OR anthropometr* OR anthropometry OR "subject-specific" OR "subject characteristics" OR individualized OR "regression equations" OR "regression models" OR "prediction equations") OR (height AND weight AND (predict* OR estimat* OR regress* OR correlat*))))
```

### Web of Science Core Collection, advanced search

```text
TS=((paraspinal OR paravertebral OR multifidus OR psoas OR "erector spinae" OR "trunk muscle" OR "trunk muscles" OR "trunk musculature" OR "back muscle" OR "back muscles" OR "lumbar muscle" OR "lumbar muscles" OR "spinal loading" OR "spinal loads") AND ("muscle size" OR "muscle volume" OR "muscle volumes" OR "muscle area" OR "muscle areas" OR "muscle parameters" OR "muscle geometry" OR "muscle morphology" OR "muscle segmentation" OR "cross-sectional area" OR "cross-sectional areas") AND (("vertebral area" OR "vertebral body area" OR "VB area" OR "vertebral size" OR "vertebral body size" OR "vertebral volume" OR "vertebral body volume" OR "vertebral shape" OR "vertebral morphology" OR "vertebral geometry" OR "vertebral dimensions" OR "vertebral centroid" OR "vertebral centroids" OR "vertebral wedging" OR "anterior wedging" OR "vertebral bodies" OR "statistical shape" OR "shape model" OR "geometric morphometrics" OR "bone volume" OR "bone size" OR "spinous process" OR "transverse process" OR "spinal structures" OR anthropometr* OR anthropometry OR "subject-specific" OR "subject characteristics" OR individualized OR "regression equations" OR "regression models" OR "prediction equations") OR (height AND weight AND (predict* OR estimat* OR regress* OR correlat*))))
```

### Embase, advanced search

```text
(paraspinal OR paravertebral OR multifidus OR psoas OR 'erector spinae' OR 'trunk muscle*' OR 'trunk musculature' OR 'back muscle*' OR 'lumbar muscle*' OR 'spinal load*'):ti,ab,kw AND ('muscle size' OR 'muscle volume*' OR 'muscle area*' OR 'muscle parameters' OR 'muscle geometry' OR 'muscle morphology' OR 'muscle segmentation' OR 'cross-sectional area*'):ti,ab,kw AND (('vertebral area' OR 'vertebral body area' OR 'vb area' OR 'vertebral size' OR 'vertebral body size' OR 'vertebral volume' OR 'vertebral body volume' OR 'vertebral shape' OR 'vertebral morphology' OR 'vertebral geometry' OR 'vertebral dimensions' OR 'vertebral centroid*' OR 'vertebral wedging' OR 'anterior wedging' OR 'vertebral bodies' OR 'statistical shape' OR 'shape model' OR 'geometric morphometrics' OR 'bone volume' OR 'bone size' OR 'spinous process' OR 'transverse process' OR 'spinal structures' OR anthropometr* OR 'subject-specific' OR 'subject characteristics' OR individualized OR 'regression equations' OR 'regression models' OR 'prediction equations'):ti,ab,kw OR (height:ti,ab,kw AND weight:ti,ab,kw AND (predict* OR estimat* OR regress* OR correlat*):ti,ab,kw))
```

## B. X-ray to 3D

### PubMed, two strings joined with OR

```text
(vertebra*[tiab] OR "lumbar spine"[tiab]) AND (radiograph*[tiab] OR "x-ray*"[tiab] OR xray*[tiab] OR biplan*[tiab] OR "bi-planar"[tiab] OR fluoroscop*[tiab] OR "EOS imaging"[tiab] OR "dual-energy"[tiab]) AND ("2D/3D"[tiab] OR "2D-3D"[tiab] OR "2D to 3D"[tiab] OR "3D/2D"[tiab] OR "3D reconstruct*"[tiab] OR "three-dimensional reconstruct*"[tiab] OR "3D model*"[tiab] OR "shape model*"[tiab] OR "3D shape"[tiab] OR "three-dimensional shape"[tiab] OR "synthetic CT"[tiab] OR "2-D/3-D"[tiab] OR reconstruct*[ti] OR "statistical model*"[tiab] OR "patient-specific model*"[tiab]) AND (shape*[tiab] OR surface*[tiab] OR geometr*[tiab] OR morpholog*[tiab] OR morphometr*[tiab] OR volume*[tiab])
```

```text
(radiograph*[tiab] OR "x-ray*"[tiab] OR biplan*[tiab]) AND ("muscle volume*"[tiab] OR "muscle mass"[tiab] OR "muscle size"[tiab] OR "muscle area*"[tiab] OR "muscle quantity"[tiab]) AND ("deep learning"[tiab] OR "machine learning"[tiab] OR "neural network*"[tiab] OR "artificial intelligence"[tiab] OR "shape model*"[tiab]) AND (predict*[tiab] OR estimat*[tiab])
```

### Scopus

```text
(TITLE-ABS(vertebra* OR "lumbar spine") AND TITLE-ABS(radiograph* OR "x-ray*" OR xray* OR biplan* OR "bi-planar" OR fluoroscop* OR "EOS imaging" OR "dual-energy") AND (TITLE-ABS("2D/3D" OR "2D-3D" OR "2D to 3D" OR "3D/2D" OR "3D reconstruct*" OR "three-dimensional reconstruct*" OR "3D model*" OR "shape model*" OR "3D shape" OR "three-dimensional shape" OR "synthetic CT" OR "statistical model*" OR "patient-specific model*") OR TITLE(reconstruct*)) AND TITLE-ABS(shape* OR surface* OR geometr* OR morpholog* OR morphometr* OR volume*)) OR (TITLE-ABS(radiograph* OR "x-ray*" OR biplan*) AND TITLE-ABS("muscle volume*" OR "muscle mass" OR "muscle size" OR "muscle area*" OR "muscle quantity") AND TITLE-ABS("deep learning" OR "machine learning" OR "neural network*" OR "artificial intelligence" OR "shape model*") AND TITLE-ABS(predict* OR estimat*))
```

## C. Healthy muscle size (PubMed)

```text
("skeletal muscle ind*"[tiab] OR "skeletal muscle area*"[tiab] OR "skeletal muscle mass"[tiab] OR "muscle cross-sectional area*"[tiab] OR "cross-sectional muscle area*"[tiab] OR "muscle area*"[tiab] OR "muscle volume*"[tiab] OR "muscle size"[tiab] OR "psoas muscle ind*"[tiab] OR "psoas muscle"[tiab] OR "muscle indices"[tiab] OR "abdominal muscle*"[tiab] OR "paraspinal muscle*"[tiab] OR "trunk muscle*"[tiab] OR sarcopenia[ti]) AND ("L3"[tiab] OR "third lumbar"[tiab] OR lumbar[tiab] OR "abdominal CT"[tiab] OR "abdominal computed"[tiab] OR trunk[tiab] OR psoas[tiab] OR paraspinal[tiab] OR "erector spinae"[tiab] OR multifidus[tiab]) AND ("computed tomograph*"[tiab] OR CT[tiab] OR "magnetic resonance"[tiab] OR MRI[tiab]) AND (healthy[tiab] OR donor*[tiab] OR normative[tiab] OR "reference value*"[tiab] OR "reference range*"[tiab] OR "reference data"[tiab] OR "reference interval*"[tiab] OR "general population"[tiab] OR "health check*"[tiab] OR "health screening"[tiab] OR "community-dwelling"[tiab] OR asymptomatic[tiab])
```

## D. Bone shape and muscle size (PubMed)

```text
("facet orientation"[tiab] OR "facet joint orientation"[tiab] OR "facet angle"[tiab] OR "facet joint angle"[tiab] OR "facet tropism"[tiab] OR "facet joint tropism"[tiab] OR "spinous process"[ti] OR "spinous processes"[ti] OR "transverse process"[ti] OR "transverse processes"[ti] OR "vertebral morphology"[tiab] OR "vertebral shape"[tiab] OR "vertebral body shape"[tiab] OR "vertebral geometry"[tiab] OR "vertebral wedging"[tiab] OR "vertebral cross-sectional area"[tiab] OR "vertebral body size"[tiab] OR "vertebral size"[tiab] OR "pedicle morphology"[tiab] OR "laminar"[ti]) AND ("paraspinal muscle*"[tiab] OR "paravertebral muscle*"[tiab] OR multifidus[tiab] OR "erector spinae"[tiab] OR psoas[tiab] OR "trunk muscle*"[tiab] OR "back muscle*"[tiab]) AND ("cross-sectional area"[tiab] OR "muscle size"[tiab] OR "muscle volume"[tiab] OR "muscle area"[tiab] OR "muscle thickness"[tiab] OR morphometr*[tiab] OR asymmetry[tiab] OR atrophy[tiab] OR "muscle mass"[tiab] OR CSA[tiab])
```
