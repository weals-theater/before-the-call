# Before the Call

**Can the way other zebra finches turn their heads help predict which bird will call next?**

Imagine a silent clip that ends 200 milliseconds before a single bird calls. We know a call is about to occur. The challenge is to rank the visible birds using only observations available before the cutoff. The comparison that matters is how much the neighbours add beyond each candidate's own movements, position and past calling rate.

**Status** · Feasibility study. The timing checker runs on a synthetic example. No real recordings have passed this project's audit yet. There is no trained model or empirical finding here.

## Try the timing check

Run from the repository root with Python 3.9 or newer. The example and tests use only the standard library.

```sh
python audit_timing.py examples/synthetic.csv
python -m unittest discover -s tests
```

The synthetic event returns 24 usable frame pairs and a pass. The checker reads a [timestamp manifest](docs/protocol.md#manifest-format). A pass means the supplied video and pose times cover the chosen half-second window within the specified tolerances. The tool cannot verify what a bird did, whether the audio was silent, or whether the timestamps were derived correctly.

## Why audit before training?

The [V33DA++ release](SOURCES.md) describes two seconds of context on each side of a vocalization. A separate video metadata field lists one padding frame. Those fields may describe different steps. A few synchronized clips will tell us whether we can actually use the pre-call pose history.

The release covers ten birds in three groups. In one group, a single bird accounts for **3,633 of 5,829** single-caller events. A model that learns identities or preferred perches could look convincing without using any social cues. The full-group count is a warning about imbalance and must never become a predictor.

## First three tasks

1. **Verify 20 events.** Sample across all three groups in the padded release. Trace the onset, pose indices and actual video frames to a common clock. Submit a timing summary, source revision, exclusions and a reproducible conversion method.
2. **Try to break the cutoff.** Check for smoothing that uses later frames, identity hints and overlapping windows. Reconstruct a small subset with all future frames withheld. Record any change.
3. **Lock a comparison.** Once timing and leakage checks pass, define a baseline, a neighbour model and a time-shuffled control. Reserve whole groups for evaluation. Commit the plan before scoring any held-out group.

Each task can produce a useful negative result. See the [research protocol](docs/protocol.md) for stop conditions and the [source ledger](SOURCES.md) for attribution and access. Share concise audit results and code. Keep raw recordings outside this repository.

## Join the research

Read the [contributor guide](CONTRIBUTING.md) or give your research assistant this prompt.

> Read AGENTS.md, the protocol, SOURCES.md and LOG.md. Check ongoing work and take one unclaimed starter task. Record the comparison and its failure condition before testing. Reproduce the example, challenge the result and report the limits. Prepare a reviewable change with tests and source references.

[Research log](LOG.md) · [Study form](docs/study-template.md) · [Agent instructions](AGENTS.md)
