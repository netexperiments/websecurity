# Taxonomy assessment

<!-- %RV 30/11/2026 -->

This page provides the questionnaire, evaluator responses, reference classifications, and calculations supporting Section 5.5 and Table 3 of **Classical and LLM-Driven Web Application Security: A Review with a Unified Attack Taxonomy and Hands-On Experiments**.

**Evidence package:** version 1.0, 30 November 2026.

Five evaluators classified 24 written attack scenarios, producing 120 evaluator–scenario records. The assessment examines how the proposed category definitions and classification rule were applied, including disagreements, ambiguity, and cases for which no category was supplied.

[Download the complete taxonomy evidence package](data/taxonomy-assessment-v1/taxonomy-assessment-data-v1.zip){ .md-button .md-button--primary }

## Materials and downloads

The questionnaire supplies the original instructions and scenario descriptions. The workbook provides a readable view of the responses and results; CSV files and a Python script support independent inspection and recalculation.

| Material | Download | Contents |
|---|---|---|
| Questionnaire and cases | [PDF](data/taxonomy-assessment-v1/questionnaire.pdf) · [Word](data/taxonomy-assessment-v1/questionnaire.docx) | Category definitions, classification instructions, uncertainty options, and all 24 case descriptions. |
| Assessment workbook | [XLSX](data/taxonomy-assessment-v1/taxonomy-assessment.xlsx) | Responses identified as R1–R5, reference comparison, and pairwise results. |
| Submitted responses | [CSV](data/taxonomy-assessment-v1/responses.csv) | One record per evaluator and scenario, retaining submitted statuses, categories, explanations, uncertainty, and blank fields. |
| Case descriptions | [CSV](data/taxonomy-assessment-v1/cases.csv) | The 24 scenario descriptions, identified as E01–E24. |
| Qualitative feedback | [CSV](data/taxonomy-assessment-v1/feedback.csv) | Recorded clarification questions and assessment feedback, with personal identifiers removed. |
| Authors’ reference classifications | [CSV](data/taxonomy-assessment-v1/reference_classifications.csv) | The reference category for each scenario, stated separately from the submitted responses. |
| Calculated results | [Reference agreement](data/taxonomy-assessment-v1/reference_agreement.csv) · [Pairwise agreement](data/taxonomy-assessment-v1/pairwise_agreement.csv) · [Summary](data/taxonomy-assessment-v1/summary.json) | Counts underlying Table 3 and all ten evaluator-pair comparisons. |
| Analysis and documentation | [Python script](data/taxonomy-assessment-v1/analyze_taxonomy.py) · [README](data/taxonomy-assessment-v1/README.txt) · [Field dictionary](data/taxonomy-assessment-v1/field_dictionary.json) | Recalculation procedure, file descriptions, and field definitions. |

## Assessment design

The scenario set contains 16 descriptions adapted from the manuscript’s worked attack examples and eight constructed illustrations covering additional attacks in the taxonomy. Together, the scenarios represent all 20 attack entries in the manuscript’s taxonomy table, with separate cases for selected variants. They were selected by the authors; they are not a sample of independently collected vulnerability incidents.

The questionnaire supplied four category definitions and a rule for selecting a primary category according to the first processing mechanism or trust boundary subverted in the described attack. Subsequent interpretation, execution, access, and interaction stages were to be recorded as downstream stages. The brief omitted the authors’ attack assignments and asked evaluators to work independently.

### Category codes

| Code | Category | Defining mechanism supplied in the questionnaire |
|---|---|---|
| PD | Parser-Driven Injections | Attacker-controlled data alters the syntactic or structural interpretation of a formal representation processed by a parser. |
| ID | Interpreter-Driven Injections | Attacker-controlled information is executed, followed, or otherwise treated as behavior-changing instructions by an execution or instruction-following component. |
| AR | Access & Resource Control | Attacker-controlled identifiers, parameters, or privileges cause resources to be selected or exposed outside an intended authorization, confidentiality, or resource boundary. |
| RF | Request & Interaction Forgery | An attacker induces a user, browser, backend component, or other trusted principal to initiate an unintended request or interaction using that principal’s authority or execution context. |

### Recorded judgments

For each case, evaluators were asked to record a status, primary category where possible, first violated boundary, ordered downstream stages, alternatives, confidence, rationale, and any missing information or assumptions. The available statuses were:

| Status | Meaning |
|---|---|
| `ASSIGNED` | A preferred primary category can be selected. |
| `AMBIGUOUS` | Multiple primary categories fit without a justified preference. |
| `INSUFFICIENT` | The description lacks information needed for classification. |
| `OUT_OF_SCOPE` | The case falls outside the stated web-application scope. |
| `NO_FIT` | An in-scope, sufficiently described case does not fit any category. |

The released responses preserve the original entries. For analysis, a **definite classification** requires both `ASSIGNED` status and a valid primary category (`PD`, `ID`, `AR`, or `RF`). An entered category on an `AMBIGUOUS` response remains visible but is not counted as definite. The spelling variants `NO-FIT` and `NO_FIT` are counted together without changing the submitted text. An `ASSIGNED` response with an empty primary-category field is reported as a missing category.

## Agreement with the authors’ reference classifications

The following counts reproduce Table 3 of the manuscript.

| Evaluator | Same category | Different category | Ambiguous | No fit | Missing category |
|---|---:|---:|---:|---:|---:|
| R1 | 18 | 6 | 0 | 0 | 0 |
| R2 | 5 | 5 | 12 | 1 | 1 |
| R3 | 16 | 8 | 0 | 0 | 0 |
| R4 | 16 | 3 | 4 | 1 | 0 |
| R5 | 11 | 6 | 7 | 0 | 0 |
| **Total** | **66** | **28** | **23** | **2** | **1** |

Of the 94 definite classifications, 66 match the authors’ reference category: **66/94 = 70.2%**. The 23 ambiguous responses, two no-fit judgments, and one missing category are excluded from this denominator and retained in the released data.

This percentage measures agreement with the authors’ reference classifications. It does not measure agreement among evaluators, and the reference classifications are the authors’ application of the taxonomy rather than an independently established ground truth.

## Agreement among evaluators

For each pair, the denominator includes only scenarios with a definite classification from both evaluators. The numerator counts identical primary categories within that subset.

| Evaluator pair | Matching categories | Jointly definite cases | Agreement |
|---|---:|---:|---:|
| R1–R2 | 5 | 10 | 50.0% |
| R1–R3 | 20 | 24 | 83.3% |
| R1–R4 | 17 | 19 | 89.5% |
| R1–R5 | 14 | 17 | 82.4% |
| R2–R3 | 6 | 10 | 60.0% |
| R2–R4 | 6 | 7 | 85.7% |
| R2–R5 | 3 | 6 | 50.0% |
| R3–R4 | 15 | 19 | 78.9% |
| R3–R5 | 11 | 17 | 64.7% |
| R4–R5 | 13 | 15 | 86.7% |

The percentages range from **50.0% to 89.5%**, with **6–24 jointly definite cases** per pair. These are observed, conditional agreement percentages, without adjustment for chance agreement. Because the eligible scenario subsets differ, the values should be read alongside their denominators and do not provide a ranking of evaluators.

### Interpreting disagreement

The stored-XSS scenario, E14, illustrates the distinction between the two comparisons. All five evaluators selected `PD`, while the authors’ reference category is `ID`. The evaluators therefore agree with one another on this case while disagreeing with the reference classification. Some explanations emphasize HTML parsing; the manuscript’s convention emphasizes the promotion of attacker-controlled content into browser-executable instructions.

Other disagreements concern the initiating mechanism in LLM-mediated SQL injection and the relationship between XML parsing and resource exhaustion. These observations identify difficulties in applying the definitions when several mechanisms coexist in the same attack path. The original judgments have been retained rather than revised to increase agreement.

## Reproduce the results

Download and extract the complete package, open a terminal in the extracted data directory, and run:

```bash
python3 analyze_taxonomy.py --output-dir reproduced
```

On systems where Python 3 is invoked as `python`, use that command instead. The script requires only the Python standard library. It reads the distributed response and reference files and writes the reference-agreement table, all ten pairwise comparisons, and a summary into `reproduced/`. The README describes the inputs and output fields.

## Scope and data preparation

The assessment concerns five evaluators and an author-selected set of 24 written scenarios. It documents application of the definitions to those descriptions; it does not establish exhaustive coverage, superiority over alternative taxonomies, or general inter-rater reliability across other attack populations. The agreement calculations condition on definite assignments, while uncertain and unassigned responses remain available for inspection.

Evaluators are identified as R1–R5. Direct personal identifiers are removed from public files, and the identity mapping is not included. Submitted classification values, substantive explanations, uncertainty, and missing entries are preserved. The public data and calculations use the same evaluator ordering and scenario identifiers as the manuscript assessment.

The questionnaire records the assessment instructions. The separate reference-classification file documents the manuscript categories used for the author-reference comparison. This separation allows readers to distinguish the evaluation instrument, the submitted judgments, and the subsequent calculations.

