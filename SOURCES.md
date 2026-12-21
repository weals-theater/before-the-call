# Source ledger

## Primary data

- [V33DA++ dataset card](https://huggingface.co/datasets/songbirdini/v33da_pp/blob/main/README.md) · The authors report 33,625 single-caller events in the `padded` configuration, separate overlapping events and five 3D landmarks per visible bird. The primary release lists CC BY 4.0. Follow its attribution and citation instructions, record the revision and describe transformations.
- [Padded metadata](https://huggingface.co/datasets/songbirdini/v33da_pp/blob/main/padded/metadata.json) · The reviewed version lists `context_pad_sec = 2.0`, `frames.frame_rate_hz = 47.6837158203125` and `frames.pad_frames = 1`. Verify the meaning of each field against media and arrays before inferring coverage.
- [Padded files](https://huggingface.co/datasets/songbirdini/v33da_pp/tree/main/padded) · The card identifies Parquet shards as canonical and notes that separate media mirrors can be incomplete. Read only the necessary columns and row groups when possible. Loading raw media may require additional tools.

## Methods and interpretation

- [Basha and colleagues, Who Called?](https://arxiv.org/abs/2610.38109) and [V33DA code and samples](https://github.com/marisbasha/v33da) describe attribution during a detected event. The smaller original benchmark and the longer companion release draw from the same recordings. A benchmark sample alone cannot establish pre-call coverage.
- [Visual and acoustic cues in zebra finch flock coordination](https://pmc.ncbi.nlm.nih.gov/articles/PMC9349042/) provides context on head orientation and lateral vision. A beak vector is a geometric measurement. Calling it eye gaze would require additional evidence.

The example manifest was generated with integer timestamps at 20,972 microsecond intervals and a 500 microsecond pose offset. It contains no recordings, labels or timestamps extracted from either release. Record actual source revisions when working with live data because the links above follow the maintainers' current branches.
