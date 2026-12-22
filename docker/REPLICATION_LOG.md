---
venue: IROS
year: 2026
repo: tohoku-nlp__grace
url: https://github.com/tohoku-nlp/grace
commit: 53ce7ba
paper: "GRACE: A Tunable Metric Unifying Accuracy and Efficiency for Robotics Evaluation"
languages: Python
ros: none
upstream_docker: none
replication_files: Dockerfile, docker/run_demo.sh, docker/reproduce_tables.py, docker/paper_data.py
base_image: python:3.12-slim-bookworm
gpu_required: "no"
data: published benchmark numbers copied from the three source papers (SemNav, GravMAD, MoDE)
demo: unit tests, headless notebook, then Tables I-III, the Kendall correlations and Figs. 1-3 recomputed with the authors' library and compared with the paper
run_command: docker build -t osrr/tohoku-nlp__grace:demo . && docker run --rm osrr/tohoku-nlp__grace:demo
result: success
result_detail: "All paper values reproduced from the source papers' inputs: Table I 12/12 scores, Table II 199/199 numbers and 75/75 rank marks, Table III 16/16 cells, Kendall tau 5/5; pytest 17 passed; rescoring script is ours because upstream's is not released"
fixes: "pyproject.toml is invalid TOML (classifiers list never closed), closed inside the image; missing benchmark scripts rewritten on top of the authors' library"
image_size: 390 MB
build_minutes: 1
work_minutes: 10
date: "2026-12-22"
---

## Summary

GRACE scores a robot method by a weighted harmonic mean of its success rate and a time-efficiency term. The repository
holds the metric library, unit tests and an interactive notebook, but not the benchmark reproduction scripts its README
mentions. We wrote that script, using the authors' unmodified functions and inputs copied from the three papers that
GRACE rescores. Every number in Tables I to III and every rank correlation in the text agrees with the paper at the
printed two decimals.

## Repository

- `src/grace_metric/`: `core.py` (`t_star`, `grace`, `weights_to_params`), `baselines.py`, `regimes.py`.
- `tests/test_grace.py`: 17 tests of properties and formulas. None checks a number from the paper.
- `notebooks/parameter_explorer.ipynb`: slider-based parameter explorer.
- No open or closed issues or pull requests; one commit.
- The paper is closed access at IEEE, but the author hosts the PDF:
  <https://keisuke-sakaguchi.github.io/assets/pdf/2026_iros_grace.pdf>.

## Steps

1. Read the paper's tables from the page images and from the extracted text; both agree.
2. Took the inputs from the source papers: SemNav (arXiv 2506.03516) Table 1, SR and SPL; GravMAD (arXiv 2409.20154),
   average success on the 8 novel tasks and Table 6 task completion time; MoDE (arXiv 2412.12953) Table 8, average
   length and inference time. The medians computed from them are 73.245 s and 14.40 ms (paper: 73.25 s and 14.4 ms).
3. Wrote the pass criterion before the first build (2026-12-22 18:22). All of these must hold: every unit test passes;
   every printed number of Tables I and II is within 0.0051 (two-decimal rounding); every rank mark of Tables I and II,
   all 16 cells of Table III and the stable winners on Habitat and CALVIN match; the 5 Kendall values and the
   calibration examples of Sec. III-C match within 0.0051. Figures and notebook are informational.
   The criterion was not changed.
4. First build failed: `tomllib.TOMLDecodeError: Invalid value (at line 29, column 1)`. The `classifiers` list in
   `pyproject.toml` has no closing `]`, so the README's `pip install -e .` cannot work at this commit. The Dockerfile adds the
   bracket inside the image, only if the file does not parse. Upstream files are unchanged.
5. The second build worked. The first run passed, and so did two more.
6. Extra checks: rounding our values to two decimals gives exactly the printed value in all 199 cells of Table II and
   all 12 of Table I. With one deliberately wrong input (MoDE latency 65 ms) the script reports 76 mismatches and
   fails, so the comparison can detect errors. The README quickstart gives 0.444, as stated.

All containers ran on the CPU, limited to 3 cores. Nothing is compiled in the build.

## Result

| Item | Paper | Ours |
| --- | --- | --- |
| Table I scores / rankings | 12 / 4 domains | 12/12, 4/4 agree |
| Table II numbers (19 methods) | 199 | 199/199 agree |
| Table II 1st/2nd/3rd marks | 75 | 75/75 agree |
| Table III, RLBench rank 1 | 16 cells | 16/16 agree |
| Rank 1 on Habitat (SemNav) and CALVIN (MoDE) | stable in 16 cells each | 16/16, 16/16 |
| Kendall, SR vs moderate GRACE (Habitat, RLBench, CALVIN) | +0.33, +0.33, +0.33 | +0.333, +0.333, +0.333 |
| Kendall, SPL vs permissive / strict GRACE (Habitat) | 0.83 / 0.44 | 0.833 / 0.444 |
| tau for half credit at 20% overtime | 3.47 | 3.466 |
| Strict multiplier at 20% overtime | 0.32 | 0.322 |

Sample of Table II (GRACE permissive / moderate / strict):

| Method | Paper | Ours |
| --- | --- | --- |
| SemNav (Habitat) | 0.64 / 0.64 / 0.72 | 0.645 / 0.645 / 0.720 |
| MFNP (Habitat) | 0.49 / 0.46 / 0.17 | 0.486 / 0.464 / 0.173 |
| GravMAD (RLBench) | 0.46 / 0.42 / 0.07 | 0.460 / 0.420 / 0.070 |
| 3D Diffuser Actor (RLBench) | 0.41 / 0.41 / 0.54 | 0.412 / 0.412 / 0.542 |
| MoDE (CALVIN) | 0.67 / 0.67 / 0.62 | 0.675 / 0.675 / 0.616 |

Output of the first run (excerpt):

```
17 passed in 0.02s
[demo] notebook: executed without error
[check] Table I scores: 12/12 agree
[check] Table I rankings: 4/4 agree
[check] Table II numbers: 199/199 agree
[check] Table II 1st/2nd/3rd marks: 75/75 agree
[check] rank-1 sweep RLBench: 16/16 agree
[check] rank-1 sweep Habitat: 16/16 agree
[check] rank-1 sweep CALVIN: 16/16 agree
[check] Kendall tau: 5/5 agree
[check] calibration examples (Sec. III-C): 3/3 agree
[demo] mismatches with the paper: 0
[demo] RESULT: PASS
```

Figures 1 to 3 were redrawn with the library. By eye, the curves, heatmaps and method positions match the paper.

## How to reproduce

```bash
git clone -b osrr-replication https://github.com/OpenSourceRoboticsRepos/tohoku-nlp__grace.git
cd tohoku-nlp__grace
docker build -t osrr/tohoku-nlp__grace:demo .
docker run --rm osrr/tohoku-nlp__grace:demo
```

To keep the figures and the scores as CSV:

```bash
mkdir -p out && chmod a+w out
docker run --rm -e OUTPUT_DIR=/out -v "$PWD/out:/out" osrr/tohoku-nlp__grace:demo
```

## Limitations / notes

- The rescoring script is ours. The README mentions benchmark reproduction scripts and `.gitignore` a `benchmarks/` folder;
  neither is in the repository, and the `benchmarks` extra named in the README is not defined in `pyproject.toml`.
- `pip install grace_metric` (README) finds no such package on PyPI on 2026-12-22.
- `NOTICE` is linked from the README and listed in `pyproject.toml`, but the file is missing. The build tolerates this.
- The library rejects an infinite `tau`, so the Medical regime (`tau` to infinity) was run with `tau = 1e6`.
- `REGIMES` calls its presets the calibrated ones "from the paper (Table I)". Table I's Household regime uses
  `beta = 0.5`, while the `permissive` preset has `beta = 1`; the presets are those of Table II.
- The SPL column of Table II is the published SPL. The library's `spl()` is a different, runtime-based formula, and
  the paper's SPL column does not use it.
- The benchmarks themselves (Habitat, RLBench, CALVIN) were not run, here or in the paper: both rescore published averages.
- In all runs but one the notebook step printed `KeyboardInterrupt caught in kernel`; the notebook still finished
  with exit status 0. Is this only the kernel shutting down? Not confirmed.

## Reviewer note (2026-12-22)

- Recomputed without the library: the formula of the paper, applied to the inputs of the three source papers, gives the five columns A, r and GRACE permissive, moderate and strict of Table II for all 19 methods (95 of 95 values within rounding, compared with the text extracted from the paper), and all 16 cells of Table III. Inputs were spot-checked in the source papers (SemNav, GravMAD, MoDE).
- `success` is confirmed: all quantitative tables of the paper are reproduced with the authors' library and the original published inputs, against a criterion written before the first build. The rescoring script is ours, but the metric is theirs and the values were not tuned to the table.
- What this does not say: whether the metric is a good one, or whether the published success rates and times of the source papers are right. No robot benchmark was run, here or in the paper.
- `pip install -e .` fails at this commit because of the unclosed list in `pyproject.toml`, and PyPI has no `grace_metric` (HTTP 404, checked today).
