"""This script calculates datalog nemo inferences and logs the time it takes. Needs nemo cli installed on you device.
see their github page, the main website lacks information https://github.com/knowsys/nemo"""

import re
import subprocess
from pathlib import Path

from timing import RUNS, write_times

ROOT = Path(__file__).parent.parent
ANSWERS = ROOT / "results/datalog"
TIMES = ANSWERS / "times.csv"
BARS = ROOT / "datalog/bars"

def bar_name(full_bar):
    """parse file names and output a cleaner one, maybe we need to change the filenames,
    but I like how the separation between bar and full bar with rules"""
    if full_bar.stem == "no_bar":
        return "none"
    return full_bar.stem.removesuffix("_full")


def run_nemo(full_bar, answers_folder):
    """run nemo reasoner once and return the seconds nemo reports for reasoning alone, overwrite results
    to prevent write error when file is written on the first go"""
    command = ["nmo", str(full_bar), "--export-dir", str(answers_folder), "--overwrite-results", "--report", "short"]
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"nemo failed on {full_bar}:\n{result.stderr}")
    # found out that nemo returns the whole time including data import and export. so now we searcg
    # only for the reasoning time in the result
    return int(re.compile(r"Reasoning:\s+(\d+)ms").search(result.stdout).group(1)) / 1000


def full_bars():
    return [BARS / "no_bar.rls"] + sorted(BARS.glob("*_full.rls"))


def add_results_prefix(answers_folder):
    for answer in answers_folder.glob("*.csv"):
        if not answer.name.startswith("results-"):
            answer.replace(answer.with_name(f"results-{answer.name}"))


def main():
    rows = []
    for full_bar in full_bars():
        bar = bar_name(full_bar)
        for run in range(1, RUNS + 1):
            seconds = run_nemo(full_bar, ANSWERS / bar)
            rows.append([bar, run, f"{seconds:.3f}"])
        add_results_prefix(ANSWERS / bar)
        print(f"{bar}: answers in {ANSWERS / bar}")
    write_times(TIMES, rows)
    print(f"{len(rows)} runs written to {TIMES}")


if __name__ == "__main__":
    main()
