#!/usr/bin/env python3
"""Reproduce the taxonomy assessment summaries using Python's standard library.

Inputs default to this script's directory. Outputs default to a separate
``reproduced`` directory. No input file is modified.

Example:
    python3 analyze_taxonomy.py --output-dir reproduced
"""

import argparse
import csv
import itertools
import json
from collections import Counter
from pathlib import Path


CATEGORIES = {"PD", "ID", "AR", "RF"}
STATUSES = {"ASSIGNED", "AMBIGUOUS", "INSUFFICIENT", "OUT_OF_SCOPE", "NO_FIT"}
RESPONSE_FIELDS = {
    "evaluator_id", "case_id", "status_original", "primary_category_original",
    "first_violated_boundary", "downstream_stages", "alternative_categories",
    "confidence", "rationale", "missing_information",
}


def read_csv(path, required_fields):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        missing = required_fields - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"{path.name}: missing columns: {', '.join(sorted(missing))}")
        rows = list(reader)
    if any(None in row or any(value is None for value in row.values()) for row in rows):
        raise ValueError(f"{path.name}: malformed CSV row")
    return rows


def normalized_status(row):
    return row["status_original"].strip().upper().replace("-", "_")


def is_definite(row):
    return normalized_status(row) == "ASSIGNED" and row["primary_category_original"] in CATEGORIES


def percentage(numerator, denominator):
    return round(100.0 * numerator / denominator, 1) if denominator else None


def write_csv(path, fieldnames, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def analyze(data_dir):
    responses = read_csv(data_dir / "responses.csv", RESPONSE_FIELDS)
    references = read_csv(data_dir / "reference_classifications.csv", {"case_id", "reference_category"})
    cases = read_csv(data_dir / "cases.csv", {"case_id", "description"})
    reference_by_case = {row["case_id"]: row["reference_category"] for row in references}
    case_ids = [row["case_id"] for row in cases]
    if len(reference_by_case) != len(references) or len(set(case_ids)) != len(cases):
        raise ValueError("Duplicate case identifiers in cases or reference classifications")
    if set(reference_by_case) != set(case_ids):
        raise ValueError("Case identifiers differ between cases and reference classifications")
    if any(category not in CATEGORIES for category in reference_by_case.values()):
        raise ValueError("Invalid author-reference category")

    by_evaluator = {}
    for row in responses:
        evaluator = row["evaluator_id"]
        case = row["case_id"]
        if not evaluator or case not in reference_by_case:
            raise ValueError("Missing evaluator identifier or unknown case identifier")
        if normalized_status(row) not in STATUSES:
            raise ValueError(f"{evaluator}/{case}: unrecognized assessment status")
        if normalized_status(row) == "ASSIGNED" and row["primary_category_original"] not in CATEGORIES | {""}:
            raise ValueError(f"{evaluator}/{case}: invalid assigned primary-category code")
        records = by_evaluator.setdefault(evaluator, {})
        if case in records:
            raise ValueError(f"Duplicate evaluator/case record: {evaluator}/{case}")
        records[case] = row
    if any(set(records) != set(case_ids) for records in by_evaluator.values()):
        raise ValueError("Every evaluator must have one record for every supplied case")

    evaluators = sorted(by_evaluator)
    reference_rows = []
    count_fields = ["cases", "definite", "same", "different", "ambiguous", "no_fit", "missing_category", "insufficient", "out_of_scope"]
    totals = Counter({field: 0 for field in count_fields})
    for evaluator in evaluators:
        row = {"evaluator_id": evaluator, **{field: 0 for field in count_fields}}
        for case in case_ids:
            response = by_evaluator[evaluator][case]
            status = normalized_status(response)
            row["cases"] += 1
            if is_definite(response):
                row["definite"] += 1
                row["same" if response["primary_category_original"] == reference_by_case[case] else "different"] += 1
            elif status == "ASSIGNED":
                row["missing_category"] += 1
            else:
                row[{"AMBIGUOUS": "ambiguous", "NO_FIT": "no_fit", "INSUFFICIENT": "insufficient", "OUT_OF_SCOPE": "out_of_scope"}[status]] += 1
        row["reference_agreement_percent"] = percentage(row["same"], row["definite"])
        reference_rows.append(row)
        totals.update({field: row[field] for field in count_fields})
    reference_rows.append({"evaluator_id": "Total", **dict(totals),
                           "reference_agreement_percent": percentage(totals["same"], totals["definite"])})

    pairwise_rows = []
    for evaluator_a, evaluator_b in itertools.combinations(evaluators, 2):
        comparable = matching = 0
        for case in case_ids:
            first = by_evaluator[evaluator_a][case]
            second = by_evaluator[evaluator_b][case]
            if is_definite(first) and is_definite(second):
                comparable += 1
                matching += first["primary_category_original"] == second["primary_category_original"]
        pairwise_rows.append({
            "evaluator_a": evaluator_a,
            "evaluator_b": evaluator_b,
            "cases": len(case_ids),
            "matching": matching,
            "comparable": comparable,
            "different": comparable - matching,
            "excluded": len(case_ids) - comparable,
            "agreement_percent": percentage(matching, comparable),
        })

    eligible_pairs = [row for row in pairwise_rows if row["comparable"]]
    summary = {
        "evaluator_count": len(evaluators),
        "case_count": len(case_ids),
        "response_count": len(responses),
        "reference_comparison": {
            **dict(totals),
            "reference_agreement_percent": percentage(totals["same"], totals["definite"]),
            "denominator": "Definite assignments (ASSIGNED with a valid primary category)",
        },
        "pairwise_comparison": {
            "pair_count": len(pairwise_rows),
            "minimum_comparable": min((row["comparable"] for row in pairwise_rows), default=0),
            "maximum_comparable": max((row["comparable"] for row in pairwise_rows), default=0),
            "minimum_agreement_percent": min((row["agreement_percent"] for row in eligible_pairs), default=None),
            "maximum_agreement_percent": max((row["agreement_percent"] for row in eligible_pairs), default=None),
            "denominator": "Cases with definite assignments from both evaluators in the pair",
        },
        "analysis_notes": [
            "Reference agreement and pairwise evaluator agreement are separate descriptive quantities.",
            "Author-reference categories are manuscript classifications, not an independently established ground truth.",
            "Ambiguous, no-fit, and missing-category responses are preserved but excluded from definite-assignment denominators.",
            "No adjudication, imputation, or adjustment for chance agreement is performed.",
        ],
    }
    return reference_rows, pairwise_rows, summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=Path(__file__).resolve().parent,
                        help="Directory containing the three input CSV files (default: beside this script)")
    parser.add_argument("--output-dir", type=Path, default=None,
                        help="Separate directory for reproduced summaries (default: DATA_DIR/reproduced)")
    args = parser.parse_args()
    data_dir = args.data_dir.resolve()
    output_dir = (args.output_dir if args.output_dir is not None else data_dir / "reproduced").resolve()
    if output_dir == data_dir:
        parser.error("Choose a separate output directory to keep the distributed evidence unchanged")
    try:
        reference_rows, pairwise_rows, summary = analyze(data_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        write_csv(output_dir / "reference_agreement.csv", list(reference_rows[0]), reference_rows)
        write_csv(output_dir / "pairwise_agreement.csv", list(pairwise_rows[0]), pairwise_rows)
        (output_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Error: {exc}\n")
    print(f"Read {summary['response_count']} responses: {summary['evaluator_count']} evaluators, {summary['case_count']} cases.")
    print(f"Author-reference agreement: {summary['reference_comparison']['same']}/{summary['reference_comparison']['definite']} ({summary['reference_comparison']['reference_agreement_percent']:.1f}%).")
    print(f"Wrote all {summary['pairwise_comparison']['pair_count']} evaluator pairs and reference summaries to {output_dir}")


if __name__ == "__main__":
    main()
