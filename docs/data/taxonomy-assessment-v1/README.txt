Taxonomy assessment evidence
Version 1.0 — November 30, 2026

Purpose and scope

This package supports Section 5.5 and Table 3 of “Classical and LLM-Driven
Web Application Security: A Review with a Unified Attack Taxonomy and
Hands-On Experiments.” Five evaluators assessed the same 24 written cases,
producing 120 evaluator–case records. The case set contains 16 descriptions
adapted from the manuscript and eight constructed illustrations. It is an
author-selected classification exercise, not a separately sampled corpus
of external incidents. This release contains taxonomy-assessment evidence
only.

Files

* questionnaire.docx and questionnaire.pdf: the original evaluator brief,
  category definitions, classification instructions, and 24 unclassified
  case descriptions. The original wording, date, and footer are retained;
  the release date above describes this evidence package. The PDF provides
  a convenient reading copy.
* responses.csv: all 120 submitted rating records, identified as R1–R5 and
  E01–E24. It includes the submitted status, primary category, first violated
  boundary, downstream stages, alternatives, confidence, rationale, and
  missing-information entry.
* cases.csv: the exact case narratives, with descriptive inventory titles
  and their manuscript-derived or constructed origin. The inventory titles
  are additional navigation labels, not headings supplied in the original
  unclassified questionnaire.
* reference_classifications.csv: the authors’ manuscript reference category
  for each case and its supporting table or section location. These labels
  are separate from the evaluator observations.
* feedback.csv: the final-feedback prompts and recorded responses for all
  five evaluators, including blank responses, plus the recorded case-specific
  clarification question. There are 31 records.
* taxonomy-assessment.xlsx: a readable workbook presenting the submitted
  records, reference comparison, and pairwise calculations. The CSV files
  provide the machine-readable inputs for independent reproduction.
* analyze_taxonomy.py: the calculation script, using Python’s standard
  library only.
* reference_agreement.csv, pairwise_agreement.csv, and summary.json: the
  distributed calculation results, including the per-evaluator comparison
  and all ten evaluator pairs.
* field_dictionary.json: field definitions, category codes, source-versus-
  analysis distinctions, and the counting conventions.
* README.txt: this guide.

The companion download taxonomy-assessment-data-v1.zip bundles these evidence
files. It does not contain a recursive copy of the ZIP itself.

Reproducing the results

Extract the download and open a terminal in the folder containing the CSV
files and analyze_taxonomy.py. Run:

    python3 analyze_taxonomy.py --output-dir reproduced

On systems where Python 3 is invoked as “python,” use that command name
instead. No package installation is required. The script reads responses.csv,
reference_classifications.csv, and cases.csv from its own directory. The
optional --data-dir argument selects a different input directory. It writes
reference_agreement.csv, pairwise_agreement.csv, and summary.json into the
separate output directory and does not modify the source records. Those
outputs can be compared directly with the distributed result files.

The reproduced totals are 66 matching and 28 different definite assignments,
23 ambiguous responses, two no-fit judgments, and one assigned response
without a primary category. Thus 94 assignments are definite, and 66/94
equals 70.2% agreement with the authors’ references. The ten pairwise
comparisons use 6–24 jointly definite cases and yield 50.0%–89.5% observed
agreement. Percentages are displayed to one decimal place.

Interpretation and inclusion rules

PD denotes Parser-Driven Injections; ID, Interpreter-Driven Injections; AR,
Access & Resource Control; and RF, Request & Interaction Forgery. A definite
classification requires ASSIGNED status and a primary-category value in
these four codes. An AMBIGUOUS response remains ambiguous even when a code
was entered in its primary-category cell. An ASSIGNED response with no
primary category is counted separately as missing category.

For analysis, surrounding status whitespace is removed, letters are made
uppercase, and NO-FIT is counted as NO_FIT. Submitted status text remains
unchanged. No category is imputed or relabeled. Pairwise agreement includes
only cases definite for both evaluators in that pair; its denominator can
therefore differ between pairs. Agreement with the authors’ references and
agreement among evaluators answer different questions. Neither is presented
as a chance-corrected or generally applicable reliability estimate.

The reference-classification file was assembled for this release from the
manuscript’s adopted classifications and the existing working comparison.
It identifies the authors’ interpretation, not an independently established
ground truth or a preregistered answer key. The questionnaire omitted those
reference classifications when asking evaluators to assess the cases.

Preservation and privacy

Public records use R1–R5 consistently. Evaluator identities, student
identifiers, profile fields, private identity mappings, and identifying
source filenames are excluded. The response and feedback text is preserved
as submitted, including Portuguese passages, original spelling, and blank
fields. Blank cells mean that no value was supplied; they are not zeroes or
inferred answers. CSV files are UTF-8 and contain quoted multiline fields,
so they should be read with a CSV-aware application.

The records are pseudonymized. Qualitative statements are the evaluators’
own observations, not corrections or security guidance supplied by the
authors. The original instruction requested independent assessment; the
retained feedback also records any reported prior familiarity or outside
assistance. No post-submission adjudication or re-evaluation is represented.
