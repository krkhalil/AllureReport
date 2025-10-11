# AllureReport

## Auto-generate protfolio.pdf

This repository includes a GitHub Actions workflow and a small Python script that automatically generates a PDF named `protfolio.pdf` containing the name `khalil` and commits it back to the same branch.

Files added:
- `scripts/generate_pdf.py` — Python script that creates `protfolio.pdf` using ReportLab. It only overwrites the file if the content changes to avoid infinite CI loops.
- `.github/workflows/generate-protfolio.yml` — Workflow that runs on every push and manual dispatch, installs dependencies, runs the script, and pushes the updated file back to the same branch.

How it works:

1. The workflow checks out the repository (full history) and sets up Python.
2. It installs `reportlab` and runs `python scripts/generate_pdf.py`.
3. If `protfolio.pdf` is new or changed, the workflow commits the file and pushes it back to the same branch.
4. The workflow intentionally exits early if the actor is `github-actions[bot]` to avoid triggering itself.

Manual test (locally):

1. Create a virtualenv and install ReportLab:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install reportlab
```

2. Run the generator script:

```bash
python scripts/generate_pdf.py
```

You should get a file named `protfolio.pdf` in the repository root. If the file already exists with the same contents, the script will print "No changes to PDF, not overwriting." and exit without modifying anything.

Notes:
- The workflow commits with message `chore: update protfolio.pdf [skip ci]` so that CI won't re-run on that commit.
- To change the displayed name or filename, edit `scripts/generate_pdf.py`.