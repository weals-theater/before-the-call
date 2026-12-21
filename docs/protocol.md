# Pilot protocol

This is a proposed comparison. Log changes and all data already examined before recording any confirmatory prediction.

## Gate 1 — establish timing

Use the `padded` configuration of V33DA++. Select 20 events across BP01, BP02 and BP05, spreading them across sessions. Save a deterministic sampling rule, the exact revision and a ledger of every selected event, including rows without usable media. This pilot is for checking alignment. Exclude all inspected clips and intersecting source intervals from later held-out tests.

For each event compare the audio onset with `event_onset_sec` and `event_onset_frame`. Determine what part of the source recording the clip covers. Check frame counts and `keypoints_3d` against independently decoded video and inspect a few corresponding poses. Document timestamp origins, any frame offsets, clock calibration, uncertainty, missing tracks and possible drift. Never manufacture timestamps by assuming the desired two seconds of history. If timestamps must be reconstructed from frame numbers, document the verified frame rate and first frame for each stream. Mark fields derived from the same clock assumption as dependent.

### Manifest format

Use UTF-8 CSV with one row per matched video and pose frame in original chronological order within each event. An example with no real birds is in [synthetic.csv](../examples/synthetic.csv).

| Field | Meaning |
| --- | --- |
| `event_id` | Unique opaque clip key, repeated for all its frame pairs |
| `onset_us` | Single fixed call onset for this event, in integer microseconds |
| `video_us` | Video frame time in integer microseconds |
| `pose_us` | Time of the corresponding pose sample in integer microseconds |

Use a common synchronized clock for all three time columns within an event. Include all matched pairs. Record unmatched frames separately. An event with zero pairs cannot appear in this manifest, so reconcile the output against the original selection ledger before reporting coverage.

```sh
python audit_timing.py local/manifest.csv > local/timing.csv
```

Only pairs with **both** times in the interval from 700 ms before onset, inclusive, to 200 ms before onset, exclusive, qualify. A discrepancy over 5 ms between paired timestamps triggers review and excludes the pair. The remaining sequences must increase strictly, with no gap over 30 ms including the window edges. These are pilot choices for a roughly 21 ms cadence. They are not published guarantees about instrument precision. Report separately how many frames are absent, invalid or dropped.

Exit code 0 means every supplied event passed the timing check, 1 means at least one needs review, and 2 indicates malformed input or a file error. Recheck failed rows against the original streams. Stop if the source mapping remains ambiguous or the apparent history is too short. Never use the audit output itself as a predictive feature.

## Gate 2 — test for hidden information

- Verify a minimum 1.5 seconds without preceding vocal activity using audio and independent labels where available. Record the silence criterion before screening. This selection uses information beyond the feature cutoff. It defines a conditional analysis of selected clips.
- Hold labels and accelerometers apart from model inputs. Exclude audio, identifiers, filenames, arbitrary track order, padding patterns and future-dependent quality flags. Reject clips with uncertain identities. Report losses per group.
- Derive head turns from synchronized positions before the cutoff only. Check whether smoothing, tracking or interpolation uses future frames. Compare a subset against estimates recomputed without post-cutoff frames. Pause if future information cannot be excluded.
- Keep overlapping source intervals together. Remove duplicates across exports. Check for caller-dependent inclusion in the release. A clean time axis alone cannot rule out selection bias.

## Gate 3 — evaluate a predeclared forecast

Rank every visible candidate with the same function. Use a past-only calling rate when independently available, plus the candidate's motion, perch position and pairwise distances. Define a common fallback for missing history. Add only neighbours' head orientations and changes relative to each candidate in the expanded model. Do not select or remove birds based on the true caller.

Use three rotations with one entire group held out each time. Fit transforms and model choices inside training groups. Report the change in mean negative log probability of the correct bird for each group, averaging sessions equally within group. A positive baseline loss minus expanded loss favours neighbour information. Report coverage and per-bird errors alongside this score.

Shuffle neighbour windows within sessions matched for spatial arrangement, keeping the candidate and outcome fixed. If shuffled windows perform similarly or the gain comes from just one group, record that limitation. Three groups from a shared setup provide limited evidence for transfer. Predicting the identity of a caller conditional on the event cannot by itself establish call timing, intention, causal influence or gaze.
