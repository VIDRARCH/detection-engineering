# Authentication event review

**VIDRARCH / Security Systems Engineer** · [Engineering portfolio](https://vidrarch.github.io/lab.html)

Identify three or more failed sign-ins for one account in a fixed five-minute UTC bucket. Compare the Python reference with SPL and KQL.

## Run locally

Use Python 3.11 or newer from this folder. No packages, network access or credentials are required.

```sh
python -m unittest -v
python review.py sample.json
```

Open `report.html` locally. Rename the previous report before rerunning. The program refuses to overwrite a file. Compare the ordered sample outcomes with **Review, Clear, Clear**.

## Data and interpretation

Use Unix seconds and exact lowercase outcomes. A burst spanning a bucket boundary may be missed. Replayed records inflate counts. An alert alone does not establish compromise. [SPL](rule.spl) expects a synthetic lab index and [KQL](rule.kql) expects a LabSignins table with the sample schema. Both return only Review rows. The sample should produce lab-a at epoch 0 with three failures. Validate field mapping and event deduplication before adapting to any SIEM.

Use [sample.json](sample.json) as the input contract. Keep the same field names and types. A malformed record can stop the batch. Keep real inputs outside this checkout. Reports can contain input labels.

```mermaid
flowchart LR
  A[Local JSON] --> B[Validate records]
  B --> C[Apply review rules]
  C --> D[Escaped HTML report]
  D --> E[Human review]
```

## Verification

[Tests](test_review.py) cover expected outcomes, malformed input, escaped HTML and a rule boundary. See [review.py](review.py) for the complete decision logic. These examples make no changes to security settings.
