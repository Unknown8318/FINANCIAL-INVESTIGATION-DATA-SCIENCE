# Starter release validation

Repository inspection confirmed that all 12 new module directories contain a README, lesson, example, exercises, assessment and learner submission README. Existing Week 1 practical scripts, terminology file and datasets were preserved byte-for-byte. The shared sample contains 1,200 unique transfer identifiers and 60 accounts; all transfer account references and positive amounts were checked. Chronological train/validation/test sets contain 727/233/240 rows and 54/19/19 positive synthetic labels, respectively.

## Local verification still required

Run from the repository root in an activated environment:

```powershell
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python tests/run_examples.py
```

The examples, generator and tests are authored but have not been execution-tested by the instructor. The smoke runner uses a temporary working directory so generated plots do not pollute the repository. If a dependency installation or example fails, record the version and traceback before making changes. Mermaid rendering and every external documentation link have not been exhaustively checked.

## Scope of this release

This is the first learner-facing version of all 13 core modules, not a comprehensive textbook or production application. The data are modest, reproducible training fixtures with a scalable generator. The Paper Trail case includes text, CSV, JSON and email records. PDF and scanned-document OCR labs, full dashboard applications, larger document corpora, deep accounting instruction and additional specialization tracks remain extensions. No personal grades or capstone answer key are published in the current curriculum.