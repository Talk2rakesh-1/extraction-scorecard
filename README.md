# Extraction Scorecard

A dependency-free local evaluator that helps AI engineers catch regressions in structured extraction. It compares each top-level field against a labeled reference and reports missing, unexpected, and mismatched fields without printing their values.

```mermaid
flowchart LR
  A[Reference and prediction JSON] --> B[Bounded validation]
  B --> C[Field comparison]
  C --> D[JSON report and exit status]
```

Run `python3 scorecard.py reference.json prediction.json` with Python 3.9 or newer. For example, compare a reference containing `{"quantity":2,"unit":"box"}` with a prediction containing `{"quantity":3}`. The report lists `unit` as missing and `quantity` as mismatched. Exit 0 indicates exact match, 1 indicates differences, and 2 indicates invalid input. Test with `python3 -B -m unittest -v`.

Both inputs must be JSON objects no larger than 1 MiB. Duplicate keys are rejected. Field names appear in reports, so use non-sensitive names. Arrays are order-sensitive and nested object key order is ignored. This measures strict agreement with a supplied reference. It neither scores semantic equivalence nor establishes model accuracy on representative data.

See [RFC 8259](https://www.rfc-editor.org/rfc/rfc8259) for JSON background. Original examples and code are MIT licensed. This project bundles no datasets, model weights, or external assets.
