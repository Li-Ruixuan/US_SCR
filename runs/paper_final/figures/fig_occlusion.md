# fig_occlusion (tools/paper/fig_occlusion.py)

CHECK FAILED: none

```
  [ok] occluder of the proposed run is 30 %, 3 s every 10 s: (0.3, 3.0, 10.0)
  [ok] same sweeps in both runs: 8 sweeps

Per-sweep medians (mm): recomputed from the stored poses vs. stored
sweep 1 (run-509): proposed 4.6655, ORB-SLAM3 1.4532, ORB-SLAM3 frames with a pose 99.9 % (first 1 frames before its first pose, 0 lost after)
  [ok] sweep 1 proposed median = scr_track.json: got 4.67, expected 4.67
  [ok] sweep 1 ORB-SLAM3 median = slam_eval.json: got 1.45, expected 1.45
sweep 2 (run-510): proposed 5.4601, ORB-SLAM3 1.7336, ORB-SLAM3 frames with a pose 99.9 % (first 1 frames before its first pose, 0 lost after)
  [ok] sweep 2 proposed median = scr_track.json: got 5.46, expected 5.46
  [ok] sweep 2 ORB-SLAM3 median = slam_eval.json: got 1.73, expected 1.73
sweep 3 (run-511): proposed 3.6540, ORB-SLAM3 1.5847, ORB-SLAM3 frames with a pose 99.9 % (first 1 frames before its first pose, 0 lost after)
  [ok] sweep 3 proposed median = scr_track.json: got 3.65, expected 3.65
  [ok] sweep 3 ORB-SLAM3 median = slam_eval.json: got 1.58, expected 1.58
sweep 4 (run-512): proposed 7.4584, ORB-SLAM3 131.9187, ORB-SLAM3 frames with a pose 99.8 % (first 4 frames before its first pose, 0 lost after)
  [ok] sweep 4 proposed median = scr_track.json: got 7.46, expected 7.46
  [ok] sweep 4 ORB-SLAM3 median = slam_eval.json: got 131.92, expected 131.92
sweep 5 (run-513): proposed 4.1721, ORB-SLAM3 1.3300, ORB-SLAM3 frames with a pose 99.9 % (first 1 frames before its first pose, 0 lost after)
  [ok] sweep 5 proposed median = scr_track.json: got 4.17, expected 4.17
  [ok] sweep 5 ORB-SLAM3 median = slam_eval.json: got 1.33, expected 1.33
sweep 6 (run-514): proposed 5.2053, ORB-SLAM3 1.4966, ORB-SLAM3 frames with a pose 99.9 % (first 1 frames before its first pose, 0 lost after)
  [ok] sweep 6 proposed median = scr_track.json: got 5.21, expected 5.21
  [ok] sweep 6 ORB-SLAM3 median = slam_eval.json: got 1.50, expected 1.50
sweep 7 (run-515): proposed 5.5851, ORB-SLAM3 1.7909, ORB-SLAM3 frames with a pose 99.9 % (first 1 frames before its first pose, 0 lost after)
  [ok] sweep 7 proposed median = scr_track.json: got 5.59, expected 5.59
  [ok] sweep 7 ORB-SLAM3 median = slam_eval.json: got 1.79, expected 1.79
sweep 8 (run-516): proposed 4.9703, ORB-SLAM3 1.7660, ORB-SLAM3 frames with a pose 99.9 % (first 1 frames before its first pose, 0 lost after)
  [ok] sweep 8 proposed median = scr_track.json: got 4.97, expected 4.97
  [ok] sweep 8 ORB-SLAM3 median = slam_eval.json: got 1.77, expected 1.77

worst ORB-SLAM3 sweep: sweep 4 (run-512); median sweep (lower middle of 8): sweep 3 (run-511), 1.58 mm; upper middle run-510 1.73 mm
  [ok] worst ORB-SLAM3 sweep: got 131.92, expected 131.92
  [ok] proposed on that sweep: got 7.46, expected 7.46
  [ok] proposed on that sweep <= worst proposed sweep (7.46)
  [ok] ORB-SLAM3 reports a pose for every frame after its first one, occluded or not (all sweeps): 0 frames lost after the first pose; before it: 1, 1, 1, 4, 1, 1, 1, 1 frames; overall min 99.8 %

(a) thumbnails: sweep 4 (run-512), rgb/000193.png, t = 6.51 s
  [ok] (a) occluder on at t = 6.51 s (30%)
  [ok] (a) 30% band: 384 of 1280 px: window 0.00-0.30 of the width, 30.0 % drawn
  [ok] (a) occluder on at t = 6.51 s (60%)
  [ok] (a) 60% band: 768 of 1280 px: window 0.00-0.60 of the width, 60.0 % drawn
(b) y range 0.27-141.40 mm (log axis)
```
