# synthdata

Synthetic data lab: synthesis methods, evaluation methods, and a research framework.

## Directory Structure

```
synthdata/
├── README.md
├── pyproject.toml
├── .gitignore
│
├── methods/                   # Independent implementations of various methods
│   ├── synthesis/             # Data synthesis methods
│   └── evaluation/            # Data evaluation methods
│
├── framework/                 # In-house synthetic data framework
│   ├── agent/                 # Agent main loop
│   ├── pipeline/              # Pipeline orchestration
│   ├── config/                # Configuration management
│   └── schemas/               # Structure definitions for data & evaluation results
│
├── experiments/               # Experiments & experiment scripts
│   ├── synthesis/             # Data synthesis experiments
│   │   ├── configs/           # Experiment configs
│   │   ├── run.py             # Experiment entry point
│   │   └── data/
│   │       ├── sourceData/    # Source data used by experiments
│   │       └── outputData/    # Data produced by experiments
│   └── evaluation/            # Data evaluation experiments
│       ├── configs/           # Experiment configs
│       ├── run.py             # Experiment entry point
│       └── data/
│           ├── sourceData/    # Source data used by experiments
│           └── outputData/    # Data produced by experiments
│
├── tests/                     # Module-level test scripts used during development
│   ├── methods/
│   └── framework/
│
└── data/                      # Real data that may be used in future development
```

## Getting Started

```bash
pip install -e .
python experiments/synthesis/run.py --help
python experiments/evaluation/run.py --help
```
