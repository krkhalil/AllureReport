#!/usr/bin/env python3
"""
Generate a simple PDF named 'protfolio.pdf' containing the name 'khalil'.

This script writes to a temporary file first, compares contents (if an existing file exists),
and only overwrites the target file if the content changed. This helps avoid infinite
GitHub Actions loops when the workflow commits back to the repository.

Requires: reportlab
Install in CI using: pip install reportlab
"""
import hashlib
import os
import sys
from tempfile import NamedTemporaryFile

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

TARGET_FILENAME = "protfolio.pdf"
NAME_TEXT = "khalil"


def make_pdf(path: str, text: str = NAME_TEXT) -> None:
    c = canvas.Canvas(path, pagesize=letter)
    width, height = letter
    c.setFont("Helvetica", 48)
    c.drawCentredString(width / 2, height / 2, text)
    c.showPage()
    c.save()


def file_hash(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            chunk = f.read(8192)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def main():
    # create temp pdf
    with NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp_path = tmp.name
    try:
        make_pdf(tmp_path, NAME_TEXT)
        # if target exists, compare
        if os.path.exists(TARGET_FILENAME):
            if file_hash(TARGET_FILENAME) == file_hash(tmp_path):
                print("No changes to PDF, not overwriting.")
                os.remove(tmp_path)
                return 0
        # replace target
        os.replace(tmp_path, TARGET_FILENAME)
        print(f"Wrote {TARGET_FILENAME}")
        return 0
    except Exception as e:
        print("Error generating PDF:", e)
        try:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
        except Exception:
            pass
        return 2


if __name__ == "__main__":
    sys.exit(main())
