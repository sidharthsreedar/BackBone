# How the 3D pictures are made

The average spine on the [front page](../../README.md) and the [100 people](../PEOPLE.md) come from these scripts.

**The average vertebrae (96 people).** Every vertebra was split into [seven parts](../../plan/vertebral-parts.md). The parts give matching points on each bone: the tips of the processes, the centers of the joints, the edges of the body. Everyone is lined up by those points, then each bone is bent onto the average and the bending is averaged out. This is repeated until it settles.

**The average muscles (91 people).** Each person's muscle outlines are bent along with their spine onto the average spine, then averaged. Where two averages touch, bone wins over muscle.

**What to keep in mind**

- These are pictures, not measurements. Every number in the [findings](../RESULTS.md) comes from each person's own scan.
- Averaging smooths off small details. The average vertebrae add up to 293 cm³, against a mean of 313 cm³ in the 96 people. The average muscles are 3-8% smaller than the mean.
- The average is women and men together.

**To run them:** put the outlines from the notebooks in `work/`, then run `marks.py`, `vertebrae.py` (once per level), `muscles.py`, `part_votes.py`, `animate.py` and `export.py` from the top folder. They need numpy, scipy, nibabel, SimpleITK, scikit-image, vtk, pillow and imageio-ffmpeg.
