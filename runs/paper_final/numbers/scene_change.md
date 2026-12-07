# Scene change between sets, from geometry and tracker poses (tools/paper/scene_change.py)

Scan of A rendered into every 15th sweep frame of B on a 160 x 90 grid; pixels with depth 0.1-2 m, off depth edges, where the scan has a surface. Changed: no scan point within 20 / 50 mm of the sweep point. Floor: the same share for B's own scan and sweeps (A = B). Overlap: share of B's scan points within 20 mm of A's, where both scans saw the room (and the reverse).

| Scan A | Sweeps B | Frames | Seen (%) | Changed >20 mm (%) | per sweep | Changed >50 mm (%) | Floor of B (%) | Median dist. (mm) | Overlap B in A / A in B (%) |
|---|---|---|---|---|---|---|---|---|---|
| P-ref | P-ref | 955 | 99 | 0.3 | 0.0-0.7 | 0.2 | 0.3 | 2.4 | - |
| P-rearr1 | P-rearr1 | 951 | 99 | 0.2 | 0.1-0.3 | 0.0 | 0.2 | 2.4 | - |
| P-rearr2 | P-rearr2 | 951 | 99 | 0.1 | 0.0-0.2 | 0.0 | 0.1 | 2.4 | - |
| P-empty | P-empty | 449 | 97 | 0.4 | 0.2-0.7 | 0.1 | 0.4 | 2.4 | - |
| P-ref | P-rearr1 | 951 | 97 | 11.7 | 4.5-15.9 | 9.4 | 0.2 | 2.6 | 97.2 / 89.1 |
| P-ref | P-rearr2 | 951 | 82 | 44.5 | 40.0-48.9 | 32.8 | 0.1 | 10.5 | 72.1 / 71.1 |
| P-rearr1 | P-rearr2 | 951 | 86 | 45.7 | 40.7-49.2 | 33.0 | 0.1 | 12.7 | 66.4 / 76.4 |
| P-rearr2 | P-people | 477 | 97 | 2.3 | 1.8-2.8 | 2.0 | - | 2.5 | - |
| P-rearr2 | P-empty | 449 | 98 | 8.3 | 7.2-10.2 | 4.6 | 0.4 | 2.6 | 88.2 / 93.6 |
| P-ref | P-empty | 449 | 87 | 11.6 | 8.6-16.8 | 8.5 | 0.4 | 2.6 | 87.7 / 89.1 |
| F2-new | F2-new | 691 | 100 | 0.5 | 0.1-1.9 | 0.1 | 0.5 | 2.5 | - |
| F2-small | F2-small | 308 | 99 | 0.5 | 0.3-0.7 | 0.1 | 0.5 | 2.5 | - |
| F2-large | F2-large | 308 | 100 | 0.6 | 0.4-0.8 | 0.1 | 0.6 | 2.5 | - |
| F2-new | F2-small | 308 | 100 | 16.5 | 14.5-19.3 | 11.9 | 0.5 | 2.8 | 96.6 / 87.5 |
| F2-new | F2-large | 308 | 100 | 23.4 | 22.1-24.2 | 10.0 | 0.6 | 3.3 | 90.1 / 85.0 |
| F2-small | F2-large | 308 | 99 | 29.9 | 28.8-30.8 | 18.8 | 0.6 | 4.3 | 85.2 / 88.5 |
| F2-large | F2-subj2 | 463 | 99 | 1.9 | 1.3-2.8 | 0.6 | - | 2.6 | - |
| F2-large | F2-arm | 307 | 99 | 1.6 | 0.8-2.9 | 0.6 | - | 2.7 | - |

Run time 10.9 min. P-people, F2-subj2 and F2-arm have no own scan (they use P-rearr2's / F2-large's map), so they have no floor of their own.
