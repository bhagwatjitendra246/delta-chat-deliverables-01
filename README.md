# Delta Chat Deliverables.

#### Overview
This project implements a document comparison (Delta Engine) and grounded chat solution for engineering documents (P&ID PDFs). It ingests supported documents, extracts a canonical representation, compares attributes, generates a delta report, and answers questions with citations.

#### Features
- Native PDF ingestion using PyMuPDF
- Canonical document model
- Attribute-based delta comparison
- Markdown and JSON delta reports
- Grounded chat with citations
- Evaluation harness
- Unit tests
- Docker support

#### Project Structure
```text
main.py
src/
  ingest/
  canonical/
  delta/
  chat/
  observability/
eval/
tests/
outputs/
```

#### Requirements
- Python 3.11+
- Windows, Linux or macOS

Install dependencies:

```bash
pip install -r requirements.txt
```

#### Running (Windows)

```powershell
Add API Key in .env file.
```

Run application:


```powershell
python main.py
```

Chat mode:

```powershell
python main.py --chat
```

Evaluation:

```powershell
python -m eval.run_eval
```

Tests:

```powershell
python -m pytest -q
```


#### Docker

```bash
docker build -t delta-chat .
docker run delta-chat
```

#### Outputs
- outputs/delta_report.md
- outputs/delta_report.json
- traces/
- evaluation results

#### Known Limitations
- DWG adapter is a placeholder.
- OCR adapter requires implementation for scanned PDFs.
- Current comparison focuses on extracted attributes rather than full geometric CAD comparison.

#### Note : In case of any import related error, try after creating new environment.
```
cd "Directory"
conda create -n delta-chat python=3.11 -y
conda activate delta-chat
python -m pip install --upgrade pip setuptools wheel
python -m pip install --no-cache-dir -r requirements.txt
python main.py
```

- Refer "Running (Windows)" for running the application locally.