# Michigan statistics

Models 1 and 2, and the numbers behind them, from a public dataset of healthy kidney donor candidates.

**Source:** [Michigan reference dataset](https://doi.org/10.7302/ccds-9q38), described in [Derstine 2024](https://doi.org/10.1038/s41598-024-71613-x). License CC BY-NC 4.0. The file has 2,367 people. These results use ages 20-60 with an L3 slice. The outcome is total trunk muscle area on one CT slice, in cm².

## Who they are

| | Women | Men |
|---|---|---|
| People | 1,350 | 821 |
| Age, years | 41.2 (SD 10.4) | 39.0 (10.3) |
| Height, m | 1.64 (0.07) | 1.79 (0.07) |
| Weight, kg | 73.3 (14.6) | 89.7 (15.3) |
| BMI | 27.2 (5.0) | 28.0 (4.1) |
| L3 trunk muscle area, cm² | 122.7 (17.1) | 189.4 (24.6) |

## How much each model explains

Percent of the difference in L3 muscle area explained, in people the model had not seen (95% confidence interval).

| Model | Everyone | Women | Men |
|---|---|---|---|
| 1: age, sex | 73 (71-74) | 5 (3-8) | 1 (0-3) |
| 1 + height | 75 (74-77) | 15 (11-18) | 11 (6-15) |
| 1 + weight | 82 (81-84) | 39 (35-43) | 38 (32-43) |
| 2: height, weight | 82.5 (81-84) | 40 (36-44) | 38 (32-43) |
| 2: height², weight | 82.5 (81-84) | 40 (36-44) | 38 (32-43) |
| 2: height × mass | 82.5 (81-84) | 40 (36-44) | 37 (31-42) |

Sex is left out of the women-only and men-only models. A value near or below zero means the model does no better than guessing the average.

## What one step in age, height or weight goes with

Each number holds the other two fixed.

| | Women, cm² | Men, cm² |
|---|---|---|
| 10 years older | -3.6 (-4.2 to -2.9) | -3.4 (-4.7 to -2.1) |
| 10 cm taller | +3.1 (1.9 to 4.2) | +0.5 (-1.6 to 2.7) |
| 10 kg heavier | +6.3 (5.8 to 6.8) | +9.6 (8.6 to 10.6) |

## How muscle area scales with height

On its own, area rose with height to a power of 1.14 (0.96-1.31) in women and 1.05 (0.84-1.26) in men. So dividing area by height² over-corrects. This is for area. Volume may scale differently.

## By spine level

Percent explained by Model 2 in unseen people.

| Level | People | Everyone | Women | Men |
|---|---|---|---|---|
| T10 | 920 | 80 | 46 | 39 |
| T11 | 1,790 | 82 | 58 | 52 |
| T12 | 2,119 | 83 | 56 | 57 |
| L1 | 2,159 | 82 | 46 | 45 |
| L2 | 2,170 | 82 | 42 | 44 |
| L3 | 2,171 | 82 | 40 | 38 |
| L4 | 2,141 | 76 | 37 | 31 |
| L5 | 1,702 | 78 | 33 | 38 |

Body size explains less in the lower lumbar spine, which leaves more room for shape there.

## Does Model 2 fit every group?

Measured minus predicted area at L3. A plus means the model guessed too low.

| Group, as labelled in the dataset | People | Difference, cm² |
|---|---|---|
| Caucasian | 1,700 | -0.3 (-1.0 to 0.5) |
| African American | 227 | +5.2 (2.8 to 7.6) |
| Other | 45 | -5.4 (-10.1 to -0.6) |
| Asian | 24 | -9.3 (-15.7 to -2.9) |

These are gaps in the model, not normal values for any group, and the smaller groups are too small to rely on. They show why Study 2 is needed.

## How many people the shape study needs

For 90% power, with ten shape scores and twelve other predictors:

| Shape explains this much of what is left over | People needed |
|---|---|
| 5% | 400 |
| 7.5% | 263 |
| 10% | 195 |
| 15% | 127 |

## Limits

- All trunk muscle on one slice, not back muscle volume.
- No bone measurements, so Models 3 to 5 can't be tested here.
- Donor candidates are healthier than average, and most were White.

## Files

- [`models_1_2.py`](models_1_2.py): Models 1 and 2. Ten-fold cross-validation repeated 20 times. Intervals from resampling people 4,000 times.
- [`michigan_statistics.py`](michigan_statistics.py): every other table on this page.
- [`results/`](results/): the same numbers as CSV files, plus the figure.
