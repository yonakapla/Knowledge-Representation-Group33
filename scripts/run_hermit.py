"""Classify the ontology with HermiT with each bar, save the inferred class hierarchy and log the times."""

import re
import tempfile
from pathlib import Path

from owlapy.owl_ontology import SyncOntology
from owlapy.owl_reasoner import SyncReasoner

from timing import RUNS, timed, write_times

ROOT = Path(__file__).parent.parent
ONTOLOGY = ROOT / "collection/urn_webprotege_ontology_ff9165d0-6fa0-49b2-8ad8-c87786769813.owl"
BARS = ROOT / "collection/bars"
# bar-q11.owl builds on bar-q9 and extends it. so we need to add it when we run bar 11
FULL_BARS = {
    "none": [],
    "q9": [BARS / "bar-q9.owl"],
    "q11": [BARS / "bar-q9.owl", BARS / "bar-q11.owl"],
}
INFERRED = ROOT / "results/hermit"
TIMES = INFERRED / "times.csv"


def load_omtology(bar_paths):
    full_bar = SyncOntology(str(ONTOLOGY))
    for bar_path in bar_paths:
        for axiom in bar_axioms(bar_path):
            full_bar.add_axiom(axiom)
    return full_bar


def bar_axioms(bar_path):
    with tempfile.TemporaryDirectory() as folder:
        bar_copy = Path(folder) / bar_path.name
        bar_copy.write_text(re.compile(r'\s*<owl:imports rdf:resource="[^"]*"/>').sub("", bar_path.read_text()))
        return list(SyncOntology(str(bar_copy)).get_axioms())


def classify(full_bar):
    reasoner = SyncReasoner(ontology=full_bar, reasoner="HermiT")
    # runs the whole classification hirerchy
    reasoner.unsatisfiable_classes()
    return reasoner


def main():
    INFERRED.mkdir(exist_ok=True)
    rows = []
    for bar, bar_paths in FULL_BARS.items():
        full_bar = load_omtology(bar_paths)
        for run in range(1, RUNS + 1):
            reasoner, seconds = timed(lambda: classify(full_bar))
            rows.append([bar, run, f"{seconds:.3f}"])
        reasoner.infer_axioms_and_save(str(INFERRED / f"{bar}.owl"), "rdf/xml", ["InferredSubClassAxiomGenerator", "InferredEquivalentClassAxiomGenerator"])
        print(f"{bar}: inferred hierarchy in {INFERRED / f'{bar}.owl'}")
    write_times(TIMES, rows)
    print(f"{len(rows)} runs written to {TIMES}")


if __name__ == "__main__":
    main()
