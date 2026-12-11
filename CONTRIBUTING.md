# Contributing to Forecast Ledger Audit

Describe the decision your change affects and include a small synthetic input that exercises it. Explain the expected report and how a reviewer can check it independently. Keep identifiers and examples free of personal or confidential details.

Run `python -m unittest discover -s tests -v` and `python benchmarks/run.py` from this checkout. For changes to the JSON interface, install the validation tools listed in the CI workflow and run `python evaluations/check_contracts.py`. Update the affected schema and example together. File feature requests, bugs and release proposals in this repository's issue tracker once it is published.
