# Pilot

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sidharthsreedar/BackBone/blob/main/pilot/backbone_pilot.ipynb)

`backbone_pilot.ipynb` measures L1 to L5 and four trunk muscles (multifidus, erector spinae, psoas, quadratus lumborum) from public CT scans. It reads one scan at a time from the web and deletes it after measuring, so it needs very little storage.

**Purpose:** check that the outlines and measurements work. After that, these 100 people get a first, exploratory look at whether vertebral shape adds anything. The real test is Study 1, which will be registered first and use new people.

## Scans

| Dataset | People | Notes |
|---|---|---|
| [Multimodal-HC](https://huggingface.co/datasets/DEPICT-RH/Multimodal-HC) | 100 healthy volunteers | 2 mm slices, CC BY 4.0. Used by the notebook. |
| [QUADRA_HC](https://zenodo.org/records/16364694) | 48 healthy adults aged 19 to 59 | 2 mm slices, CC BY 4.0. Not added yet. |

New Mexico (NMDID) scans must not be used with this notebook, because their rules limit which cloud services can touch the images.

## Tools

Vertebrae: [TotalSegmentator](https://github.com/wasserth/TotalSegmentator). Muscles: [MuscleMap](https://github.com/MuscleMap/MuscleMap). Parts: [Spine_Subregions](https://github.com/MICN-Lab/Spine_Subregions) ([Da Mutten 2026](https://doi.org/10.1007/s10278-026-02169-7), academic use only). Its released model needs version 1 of nnU-Net, not version 2.

## Status

- 29 December 2026: first full run in Colab worked on one person (sub-000). Outlines of L1 to L5 and all four muscles looked right on the check picture.
- 31 December 2026: all 100 people measured, none failed. [Findings](RESULTS.md).
- 1 January 2027: six mislabeled spines looked at again (step 5b). Two fixed, and four have four or six lumbar vertebrae, so 96 are used.
- 1 January 2027: [lumbar vertebrae counted](results/vertebra_count.csv) in everyone with [`count_vertebrae.ipynb`](count_vertebrae.ipynb). The other 96 all have five.
- 1 January 2027: every vertebra [split into seven parts](RESULTS.md#the-seven-parts-of-the-vertebra) with [`vertebral_parts.ipynb`](vertebral_parts.ipynb), and compared with each muscle.
- Next: full 3D shape.
