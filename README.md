# ESILV MarketPulse

<p align="center">
  <img
    src="https://www.itii-pdl.com/wp-content/uploads/2024/11/logo_esilv_couleur.jpg?ver=1733410620"
    alt="ESILV - De Vinci Higher Education"
    width="100"
  />
</p>

[![Course: MESIFI472326](https://img.shields.io/badge/course-MESIFI472326-1f6feb.svg)](docs/06_TD_SEQUENCE_AND_LEARNING_PATH.md)
[![ESILV A4](https://img.shields.io/badge/ESILV-A4-111827.svg)](docs/00_MARKETPULSE_FUNCTIONAL_CONTRACT.md)
[![Python](https://img.shields.io/badge/Python-3.x-3776AB.svg)](https://www.python.org/)
[![Labs](https://img.shields.io/badge/labs-12-2ea44f.svg)](docs/labs/README.md)
[![TD](https://img.shields.io/badge/TD-18h-orange.svg)](docs/06_TD_SEQUENCE_AND_LEARNING_PATH.md)
[![Status](https://img.shields.io/badge/status-baseline%20ready-success.svg)](docs/16_TEACHING_BASELINE_RELEASE.md)

**MarketPulse** is the progressive teaching project for the **ESILV A4 - Python, Git, Linux** module.

> Acquire market data from several provider stages, normalize it to one canonical contract, compare one instrument with its benchmark, then expose the same application result through the terminal and a Dash dashboard.

### ⚡ Languages and Tools

<p align="center">
  <a href="https://www.python.org/" target="_blank" rel="noreferrer" title="Python">
    <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/python/python-original.svg" alt="python" width="40" height="40"/>
  </a>
  <a href="https://git-scm.com/" target="_blank" rel="noreferrer" title="Git">
    <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/git/git-original.svg" alt="git" width="40" height="40"/>
  </a>
  <a href="https://github.com/" target="_blank" rel="noreferrer" title="GitHub">
    <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/github/github-original.svg" alt="github" width="40" height="40"/>
  </a>
  <a href="https://www.kernel.org/" target="_blank" rel="noreferrer" title="Linux">
    <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/linux/linux-original.svg" alt="linux" width="40" height="40"/>
  </a>
  <a href="https://www.gnu.org/software/bash/" target="_blank" rel="noreferrer" title="Bash">
    <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/bash/bash-original.svg" alt="bash" width="40" height="40"/>
  </a>
  <a href="https://finance.yahoo.com/" target="_blank" rel="noreferrer" title="Yahoo Finance / yfinance">
    <img src="https://logos-world.net/wp-content/uploads/2020/10/Yahoo-Emblem.png" alt="yahoo" width="40" height="40"/>
  </a>
  <a href="https://dash.plotly.com/" target="_blank" rel="noreferrer" title="Dash">
    <img src="https://img.shields.io/badge/Dash-008DE5?logo=plotly&amp;logoColor=white" alt="dash" height="40"/>
  </a>
  <a href="https://plotly.com/python/" target="_blank" rel="noreferrer" title="Plotly">
    <img src="https://cdn.simpleicons.org/plotly/3F4F75" alt="plotly" width="40" height="40"/>
  </a>
  <a href="https://www.bloomberg.com/professional/" target="_blank" rel="noreferrer" title="Bloomberg">
    <img src="https://img.shields.io/badge/Bloomberg-000000?logo=bloomberg&amp;logoColor=white" alt="bloomberg" height="40"/>
  </a>
</p>

## Team release (G07 - T07)

This repository is the team fork `paulevesque/esilv-marketpulse-g07-turo`. State of the final release (TD12):

| Question | Answer |
|---|---|
| What is MarketPulse? | A small Python application that compares one instrument with its benchmark over the same period and shows the result in the terminal and in a Dash dashboard. |
| Instrument | AAPL - Apple Inc. |
| Benchmark | SP500 - S&P 500 |
| Lookback / interval | 1 month / Daily |
| Final provider and mode | **Bloomberg stage - APPROVED_SAMPLE**: rows read from the instructor fallback sample `data/sample/bloomberg_reference_sample.json`. Live Bloomberg connectivity was not demonstrated. |
| Other provider stages | `yahoo` (Yahoo Finance via `yfinance`, live, needs internet access) and `csv` (local sample). |
| Install | `python -m pip install -r requirements.txt` |
| Terminal | `python src/main.py` |
| Dashboard | `python src/dashboard.py` |
| Environment constraint | Python 3, commands run from the repository root. The default run needs no network and no credential. No Bloomberg terminal is required, because none is used. |
| Evidence | `evidence/checkpoint-a/`, `evidence/checkpoint-b/` and `evidence/checkpoint-c/`, one folder per GitHub username. |
| Team | See [TEAM.md](TEAM.md). |

Details are in [How to run](#how-to-run).

The sections below that are not specific to the team come from the instructor starter. The numbered documents they link to (`docs/00_...` to `docs/16_...`) belong to the instructor repository and are not part of this fork; the only document under `docs/` here is [the Bloomberg field mapping](docs/BLOOMBERG_FIELD_MAPPING.md).

## What students build

MarketPulse starts deliberately small and evolves across 12 practical labs.

The common business model is:

```text
1 Instrument
+
1 Benchmark
+
1 Provider
+
1 Historical Window
+
1 Interval
+
Performance Comparison
```

CORE defaults:

```text
Instrument : AAPL - Apple Inc.
Benchmark  : S&P 500
Lookback   : 1 month
Interval   : Daily
```

The provider progression is:

```text
CSV / JSON
    |
    v
Yahoo Finance
    |
    v
Bloomberg stage
    |
    v
Canonical Market Data
    |
    v
Shared Analytics
    |
    v
Application Snapshot
    |
    +----------------+
    |                |
    v                v
Terminal            Dash
```

## Core analytical contract

The required financial concepts stay intentionally small:

```text
period return
+
base-100 normalization
+
relative performance
```

Daily returns, volume analysis and richer quantitative indicators are optional extensions.

The central business question is:

> Is the selected instrument outperforming or underperforming its benchmark over the same period and frequency?

See [the functional contract](docs/00_MARKETPULSE_FUNCTIONAL_CONTRACT.md).

## Application architecture

The frozen 18-hour CORE Python structure is:

```text
src/
├── main.py
├── analytics.py
├── dashboard.py
└── providers/
    ├── __init__.py
    ├── yahoo_provider.py
    └── bloomberg_provider.py
```

Responsibilities:

```text
providers/
=
provider-specific acquisition
+
normalization to canonical rows

analytics.py
=
alignment
+
period return
+
base 100
+
relative performance

main.py
=
application orchestration
+
build_market_snapshot(...)
+
terminal presentation

dashboard.py
=
Dash presentation
+
snapshot consumption
```

The application result shared by terminal and Dash is defined in [the snapshot contract](docs/12_MARKETPULSE_APPLICATION_SNAPSHOT_CONTRACT.md).

The design principle is:

```text
Acquire once
normalize once
calculate once
present many times
```

## How to run

### Prerequisites

- Python 3 (check with `python --version` or `python3 --version`);
- Git;
- access to the team repository;
- internet access only for the Yahoo Finance provider (`python src/main.py yahoo`).

MarketPulse has three direct dependencies, recorded in `requirements.txt`: `yfinance` (Yahoo provider, since TD08), `dash` and `plotly` (dashboard, since TD11).

### Steps

1. Clone the team repository and enter it:

```bash
git clone https://github.com/paulevesque/esilv-marketpulse-g07-turo.git
cd esilv-marketpulse-g07-turo
```

2. Optional: create and activate a virtual environment, to keep the dependencies out of the system Python:

```bash
python -m venv .venv
source .venv/bin/activate        # Windows PowerShell: .venv\Scripts\Activate.ps1
```

Then install the dependencies:

```bash
python -m pip install -r requirements.txt
```

3. Run MarketPulse **from the repository root**:

```bash
python src/main.py
```

On macOS or Linux, if `python` is not found, use `python3 src/main.py`.

By default the data comes from the Bloomberg stage in `APPROVED_SAMPLE` mode: the rows are read from the instructor fallback sample `data/sample/bloomberg_reference_sample.json` and normalized by `src/providers/bloomberg_provider.py`. No Bloomberg terminal is queried, so this is not live Bloomberg data.

The two earlier provider stages are still available:

```bash
python src/main.py yahoo   # Yahoo Finance via yfinance, needs internet access
python src/main.py csv     # local CSV sample data
```

### Expected output

The terminal shows the market configuration, the period return of the instrument and of the benchmark, the relative performance and the base-100 start and end values:

```text
=== MarketPulse ===

Market configuration
Provider : Bloomberg stage - APPROVED_SAMPLE
Access mode : APPROVED_SAMPLE (fallback sample, not live Bloomberg)
Period   : 1 month
Interval : Daily
Common dates : 21 (2026-09-01 -> 2026-09-30)

Instrument
AAPL - Apple Inc.
Period return : 6.48%

Benchmark
SP500 - S&P 500
Period return : 2.15%

Relative performance
AAPL vs SP500 : +4.33 percentage points

Base 100
AAPL  : 100.00 -> 106.48
SP500 : 100.00 -> 102.15
```

The approved sample reuses the teaching values of `data/sample/prices.csv`, so the default run and `python src/main.py csv` always give 6.48%, 2.15% and +4.33 percentage points. With `python src/main.py yahoo` the values depend on the retrieval date.

### Dashboard

The same result is available in a browser:

```bash
python src/dashboard.py
```

Open the local URL printed by Dash (`http://127.0.0.1:8050/` by default) and stop the server with `Ctrl+C`.

The page shows the provider, the instrument, the benchmark, the lookback, the interval, the instrument return, the benchmark return, the relative performance and one base-100 chart with both series. `src/dashboard.py` only displays the snapshot returned by `build_market_snapshot()` in `src/main.py`, so the terminal and the dashboard show the same values for the same data. With `yahoo`, each launch retrieves the prices again, so two launches at different times can differ.

As in the terminal, `python src/dashboard.py yahoo` and `python src/dashboard.py csv` select another provider stage.

### Common problems

| Symptom | Cause | Fix |
|---|---|---|
| `FileNotFoundError: ... 'data/sample/instruments.json'` | The command was run from another folder, for example `src/`. Data paths are relative to the repository root. | `cd` back to the repository root, then run `python src/main.py`. |
| `command not found: python` | Only `python3` is installed. | Use `python3 src/main.py`. |
| `can't open file '.../src/main.py'` | The current folder is not the repository. | Run `pwd`, then `cd` into the cloned repository. |
| `Yahoo Finance via yfinance retrieval failed: No module named 'yfinance'` | The dependency is not installed. | Run `python -m pip install -r requirements.txt`. |
| `ModuleNotFoundError: No module named 'dash'` (or `'plotly'`) | The dashboard dependencies are not installed. | Run `python -m pip install -r requirements.txt`. |
| `ModuleNotFoundError: No module named 'main'` | The dashboard was not started as `python src/dashboard.py`. | Run `python src/dashboard.py` from the repository root. |
| `Yahoo Finance via yfinance retrieval failed: No Yahoo Finance data returned for ...` | No internet access, or Yahoo Finance is temporarily unavailable. | Check the connection and retry once. `python src/main.py csv` still works on the local sample data. |

## Canonical runtime

Terminal:

```bash
python src/main.py
```

Dashboard, introduced in TD11:

```bash
python src/dashboard.py
```

These are the two canonical CORE runtime commands.

The instructor starter repository does not necessarily contain every later-stage student file on day one. Files appear progressively during the lab sequence.

## Installation

The starter TD01-TD02 path uses only the Python standard library.

Later labs add direct dependencies as required.

When `requirements.txt` contains the dependencies for the current stage:

```bash
python -m pip install -r requirements.txt
```

Typical later-stage dependencies include:

```text
yfinance
dash
plotly
```

The complete dependency model, including standard-library modules, transitive dependencies, Bloomberg environment rules and explicit CORE exclusions, is documented in:

[MarketPulse libraries and dependencies](docs/13_MARKETPULSE_LIBRARIES_AND_DEPENDENCIES.md)

Do not add packages that are not actually required by the implementation.

## Bloomberg teaching modes

The Bloomberg stage supports two authorized classroom modes:

```text
LIVE
or
APPROVED_SAMPLE
```

`LIVE` means the instructor-approved Bloomberg environment successfully returned data.

`APPROVED_SAMPLE` means the instructor fallback assets were used for mapping and normalization work.

This team used `APPROVED_SAMPLE` for TD09 to TD12. The mode is defined once, as `ACCESS_MODE` in `src/providers/bloomberg_provider.py`, and is displayed by both the terminal and the dashboard.

Important:

```text
APPROVED_SAMPLE
!=
LIVE Bloomberg evidence
```

Instructor reference:

```text
docs/10_BLOOMBERG_INSTRUCTOR_REFERENCE.md
```

## Student Git workflow

The collaboration model is:

```text
one team
=
one shared fork
```

Team repository naming:

```text
<owner>/esilv-marketpulse-gXX-tYY
```

Typical contribution flow:

```text
feature branch
      |
      v
commit
      |
      v
push
      |
      v
Pull Request
      |
      v
review
      |
      v
merge
```

Start with:

- [Student onboarding](docs/01_STUDENT_ONBOARDING.md)
- [Git team workflow](docs/03_GITHUB_TEAM_WORKFLOW.md)
- [Contributing guide](CONTRIBUTING.md)

Canonical instructor repository:

```text
tawounfouet/esilv-marketpulse
```

## 18-hour learning path

The 12 TDs are organized into four pedagogical waves:

```text
WAVE 1 - Foundations - 3h
TD01 Bootstrap + Linux
TD02 Python + CSV / JSON

WAVE 2 - Git and Collaboration - 6h
TD03 Git Local Workflow
TD04 Branches + Merge
TD05 Remote Branch + Pull Request
TD06 Code Review

WAVE 3 - Comparison + Yahoo Finance - 3h
TD07 Data Normalization + Comparison
TD08 Yahoo Finance

WAVE 4 - Professional Integration - 6h
TD09 Bloomberg Introduction
TD10 Bloomberg Provider
TD11 Dash Dashboard
TD12 Integration + Release
```


## Assessment checkpoints

The checkpoint phases are different from the four pedagogical waves:

```text
Checkpoint A
TD01-TD04
Foundations
25% of the TD grade

Checkpoint B
TD05-TD08
Collaboration and Data
30% of the TD grade

Checkpoint C
TD09-TD12
Integration and Release
45% of the TD grade
```

The canonical evidence specification is:

[Checkpoint and evidence contract](docs/04_CHECKPOINTS_AND_EVIDENCE.md)

Screenshots complement Git history, execution and explanation. They do not replace them.

## Starter data

The repository includes illustrative educational sample data for:

```text
AAPL
SP500
```

The values are teaching data.

They are not certified historical market observations.

This keeps the first labs deterministic and inspectable before remote providers are introduced.

## Repository evolution

The repository intentionally does not expose the complete final architecture on day one.

```text
TD01-TD06
src/main.py

TD07
+ src/analytics.py

TD08
+ src/providers/yahoo_provider.py

TD09
+ docs/BLOOMBERG_FIELD_MAPPING.md

TD10
+ src/providers/bloomberg_provider.py

TD11
+ src/dashboard.py

TD12
release validation only
```

Target structure:

[Target repository structure](docs/05_TARGET_REPOSITORY_STRUCTURE.md)



## Security

Never commit:

```text
passwords
API keys
access tokens
SSH private keys
Bloomberg credentials
cloud credentials
billing information
session secrets
```

Do not copy another student's credentials.

Do not fabricate provider evidence when an external service is unavailable.


The common CORE still does not require:

```text
tests/
Dockerfile
GitHub Actions
Kubernetes
complex packaging
advanced CI/CD
advanced quantitative finance
```

Current active ADVANCED work is indexed from:

```text
docs/advanced/README.md
```

The lab-to-advanced availability map is maintained in:

```text
docs/labs/README.md
```

Instructor deep dives are indexed from:

```text
docs/instructor/deep-dives/README.md
```

Some advanced supports may exist with status:

```text
PENDING_EXTERNAL
```

Such supports are not activated as student exercises until their real delivery gate passes.

This README intentionally does not display CI, security, release or license badges because those contracts are not present in the CORE repository.


---

**Course:** MESIFI472326 - Python, Git, Linux  
**School:** ESILV - A4  
**Use case:** MarketPulse - Multi-Source Financial Market Data Dashboard

## Continuous integration

Two GitHub Actions workflows protect the project:

- `.github/workflows/ci.yml` runs on every pull request and branch push:
  `lint` (ruff check + ruff format --check), then `test` (pytest), only if lint is green.
- `.github/workflows/release.yml` runs on every merge into `main`: it reruns the CI,
  then `scripts/next_version.sh` computes the next SemVer tag from the Conventional Commits
  since the last tag (`feat:` → MINOR, `fix:` → PATCH, `!` or `BREAKING CHANGE` → MAJOR,
  anything else → no tag) and pushes an annotated tag.

Run the same checks locally before pushing:

```bash
pip install -r requirements.txt
ruff check . && ruff format --check .
pytest -q
```
