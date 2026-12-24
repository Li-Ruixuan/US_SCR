# Camera correction, step 2 (tools/paper/refit_step2.py)

## A. Is the robust alignment justified?

New correction (room-503), robust alignment (soft L1, 5 mm, camera centre and view points; `refit_correction.robust_A`). Camera error = camera position after the alignment against the tracker. Weight = soft-L1 weight 1/sqrt(1 + (r/5 mm)^2), mean over the residual components of an image.

| Map | images | camera error median (mm) | > 10 mm | > 20 mm | > 50 mm | > 100 mm | longest run > 20 mm (images, % of scan) | runs > 20 mm | weight of images > 20 mm (median) | robust vs Kabsch shift at the US centre, median / max (mm) | start dependence: max difference at the US centre among the starts that reach the lowest cost (mm) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `repro/map-3XX` | 3356 | 2.11 | 0.4 % | 0.0 % | 0.0 % | 0.0 % | 0 (0.0 %) | 0 | – | 1.98 / 2.12 | 2.1e-06 (10 of 11 reach the minimum; Kabsch start is at it; the others end 1537+ mm away at 333.9x the cost) |
| `map-3XX-room301` | 1569 | 2.72 | 1.5 % | 0.0 % | 0.0 % | 0.0 % | 0 (0.0 %) | 0 | – | 1.54 / 1.66 | 2.2e-06 (11 of 11 reach the minimum; Kabsch start is at it) |
| `repro/map-3XX-noloops` | 3356 | 5.53 | 6.0 % | 0.0 % | 0.0 % | 0.0 % | 0 (0.0 %) | 0 | – | 1.78 / 1.94 | 5e-06 (11 of 11 reach the minimum; Kabsch start is at it) |
| `map-4XXA` | 3893 | 2.56 | 1.5 % | 0.7 % | 0.2 % | 0.0 % | 20 (0.5 %) | 4 | 0.415 | 2.07 / 2.48 | 7.8e-07 (11 of 11 reach the minimum; Kabsch start is at it) |
| `map-4XXB` | 2381 | 1.78 | 0.0 % | 0.0 % | 0.0 % | 0.0 % | 0 (0.0 %) | 0 | – | 1.34 / 1.53 | 7.1e-07 (11 of 11 reach the minimum; Kabsch start is at it) |
| `map-4XXC` | 2397 | 1.88 | 1.8 % | 0.4 % | 0.0 % | 0.0 % | 5 (0.2 %) | 4 | 0.740 | 1.44 / 1.69 | 3.6e-07 (11 of 11 reach the minimum; Kabsch start is at it) |
| `map-5XXA-exam` | 2694 | 2.42 | 5.1 % | 0.0 % | 0.0 % | 0.0 % | 0 (0.0 %) | 0 | – | 0.77 / 0.85 | 8.3e-07 (8 of 11 reach the minimum; Kabsch start is at it; the others end 2204+ mm away at 526.5x the cost) |
| `map-5XXA-generic` | 2697 | 3.92 | 11.1 % | 4.7 % | 2.2 % | 0.6 % | 73 (2.7 %) | 7 | 0.538 | 3.35 / 3.82 | 7.4e-07 (9 of 11 reach the minimum; Kabsch start is at it; the others end 2306+ mm away at 221.9x the cost) |
| `map-5XXA-both` | 5391 | 3.35 | 8.9 % | 2.1 % | 0.6 % | 0.0 % | 67 (1.2 %) | 14 | 0.511 | 2.59 / 2.98 | 2.6e-07 (9 of 11 reach the minimum; Kabsch start is at it; the others end 2326+ mm away at 318.8x the cost) |
| `map-5XXA-after` | 1763 | 1.62 | 0.0 % | 0.0 % | 0.0 % | 0.0 % | 0 (0.0 %) | 0 | – | 0.41 / 0.44 | 4.3e-07 (9 of 11 reach the minimum; Kabsch start is at it; the others end 2209+ mm away at 1016.3x the cost) |
| `map-5XXB-exam` | 1798 | 2.56 | 0.0 % | 0.0 % | 0.0 % | 0.0 % | 0 (0.0 %) | 0 | – | 0.24 / 0.26 | 6.3e-07 (10 of 11 reach the minimum; Kabsch start is at it; the others end 2109+ mm away at 559.8x the cost) |
| `map-5XXB-generic` | 2562 | 1.94 | 0.2 % | 0.2 % | 0.1 % | 0.1 % | 4 (0.2 %) | 1 | 0.267 | 0.37 / 0.41 | 7.9e-07 (10 of 11 reach the minimum; Kabsch start is at it; the others end 2168+ mm away at 509.6x the cost) |
| `map-5XXC-exam` | 2649 | 1.88 | 4.6 % | 0.0 % | 0.0 % | 0.0 % | 0 (0.0 %) | 0 | – | 0.71 / 0.78 | 7.8e-07 (8 of 11 reach the minimum; Kabsch start is at it; the others end 2131+ mm away at 642.2x the cost) |
| `map-5XXC-generic` | 2630 | 1.47 | 3.3 % | 2.7 % | 1.8 % | 0.8 % | 61 (2.3 %) | 2 | 0.278 | 3.15 / 3.53 | 1.3e-06 (9 of 11 reach the minimum; Kabsch start is at it; the others end 2170+ mm away at 196.1x the cost) |
| `map-5XXE-exam` | 1795 | 4.12 | 0.1 % | 0.1 % | 0.1 % | 0.0 % | 2 (0.1 %) | 1 | 0.479 | 1.51 / 1.58 | 1.5e-06 (10 of 11 reach the minimum; Kabsch start is at it; the others end 2062+ mm away at 406.4x the cost) |
| `map-5XXE-generic` | 2624 | 3.56 | 4.8 % | 2.5 % | 1.9 % | 1.2 % | 66 (2.5 %) | 1 | 0.348 | 9.81 / 10.49 | 8.2e-07 (10 of 11 reach the minimum; Kabsch start is at it; the others end 2171+ mm away at 195.3x the cost) |

Stop rule: more than 20 % of the images of a map above 20 mm. Not triggered for any map.
