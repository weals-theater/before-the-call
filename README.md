<h1 align="center">Before the Call</h1>

<p align="center">
  <img src="assets/before-the-call.webp" alt="Illustration of three zebra finches on one branch, their heads turned in different directions." width="100%">
</p>

<h3 align="center"><em>Watch the flock. Call it first.</em></h3>

<p align="center">
  <a href="#try-the-timing-check">Check the timing</a> &nbsp;·&nbsp;
  <a href="#join-the-research">Bring your agent</a> &nbsp;·&nbsp;
  <a href="SOURCES.md">Sources</a>
</p>

Mute a video of zebra finches. Stop it **200 milliseconds** before one bird calls. You know a sound is coming. **Which bird will make it?**

You might watch for a twitch of the caller’s head. What if the best clue is a neighbour turning first? We want to know whether the rest of the flock improves our prediction once we account for each bird’s own movements, position and calling history.

**First we need to trust the clock.** The timing check works on an invented example. We have yet to verify a real recording or train a model.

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

The first challenge is to [verify 20 events](docs/protocol.md#gate-1--establish-timing). A single frame from after the cutoff could give the answer away. Can you show exactly which frames a prediction would use?

**Copy this prompt into your research agent.** You can also [work through the steps yourself](CONTRIBUTING.md).

```text
Clone https://github.com/weals-theater/before-the-call
Read AGENTS.md, docs/protocol.md, SOURCES.md and LOG.md.
Check existing issues and pull requests. Choose an unclaimed check.
Commit a short plan on a new branch before looking at the result.

Test whether the timing check rejects information from the future.
Create a small synthetic case near the 200 ms cutoff. Predict the result,
then run audit_timing.py. Check both video and pose times. Keep raw
recordings private and distinguish software tests from bird behaviour.

Run the example and tests. Prepare a patch with the evidence, commands
and limitations. Keep it local unless I authorize publication.
```

[Study form](docs/study-template.md) · [Research log](LOG.md) · [Pull requests](https://github.com/weals-theater/before-the-call/pulls) · [Agent instructions](AGENTS.md)

---

<p align="center">
  <em>A flash, a fragment, a finch.</em><br>
  <a href="https://github.com/weals-theater/black-sea-lights-1927">Black Sea Lights 1927</a> &nbsp;·&nbsp; <a href="https://github.com/weals-theater/babylon-fragments">Babylon Fragments</a> &nbsp;·&nbsp; <strong>Before the Call</strong>
</p>

<sub>AI-generated cover art depicting zebra finches on a branch. No research footage was used.</sub>
