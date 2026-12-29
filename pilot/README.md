# Pilot

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sidharthsreedar/BackBone/blob/main/pilot/backbone_pilot.ipynb)

`backbone_pilot.ipynb` measures L1 to L5 and four trunk muscles (multifidus, erector spinae, psoas, quadratus lumborum) from public CT scans. It reads one scan at a time from the web and deletes it after measuring, so it needs very little storage.

**Purpose:** check that the outlines and measurements work. It does not test whether vertebral shape predicts muscle size. That study will be registered first.

## Scans

| Dataset | People | Notes |
|---|---|---|
| [Multimodal-HC](https://huggingface.co/datasets/DEPICT-RH/Multimodal-HC) | 100 healthy volunteers | 2 mm slices, CC BY 4.0. Used by the notebook. |
| [QUADRA_HC](https://zenodo.org/records/16364694) | 48 healthy adults aged 19 to 59 | 2 mm slices, CC BY 4.0. Not added yet. |

New Mexico (NMDID) scans must not be used with this notebook, because their rules limit which cloud services can touch the images.

## Tools

Vertebrae: [TotalSegmentator](https://github.com/wasserth/TotalSegmentator). Muscles: [MuscleMap](https://github.com/MuscleMap/MuscleMap).

## Status

The measuring code was tested on TotalSegmentator's sample CT, with stand-in muscle outlines. The full notebook has not been run in Colab yet.
