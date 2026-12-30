"""Entry point for data evaluation experiments."""

import argparse
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent / "data"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run data evaluation experiments.")
    parser.add_argument(
        "--config",
        type=Path,
        default=Path(__file__).resolve().parent / "configs",
        help="Path to the experiment config.",
    )
    parser.add_argument(
        "--source-data",
        type=Path,
        default=DATA_DIR / "sourceData",
        help="Directory containing source data.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DATA_DIR / "outputData",
        help="Directory for produced data.",
    )
    return parser


def main() -> None:
    args = build_parser().parse_args()
    raise SystemExit(
        f"Not implemented yet. config={args.config} "
        f"source_data={args.source_data} output_dir={args.output_dir}"
    )


if __name__ == "__main__":
    main()
