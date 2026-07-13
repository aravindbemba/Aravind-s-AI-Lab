#!/usr/bin/env python3
"""
Build a populated PRD Intake Form (.docx) from a JSON answers file.

Usage:
    python3 build_intake_form.py <answers.json> <output.docx> [template.docx]

- If template is omitted, uses ../assets/PRD_Intake-Form_template.docx (already
  has the Example column removed). If a template that still HAS an "Example"
  column is supplied, the script strips it so the output never shows examples.
- Sections A–E and H–L are single blocks. F (features) and G (transactions) are
  repeatable: the template carries one block each; the script clones the block
  once per item in the answers arrays, preserving document order.
- Tables are matched by the field codes in their first column (P1, A1, F1, G1…),
  not by position, so the script is resilient to template tweaks.
- The answer is always written to the LAST column of each row.

JSON schema (all keys optional; missing answers are left blank):
{
  "pointers": {"P1": "...", "P2": "...", "P3": "...", "P4": "..."},
  "A": {"A1": "...", "A2": "...", "A3": "...", "A4": "...", "A5": "..."},
  "B": {"B1": "...", "B2": "...", "B3": "..."},
  "C": {"C1": "...", "C2": "..."},
  "D": {"D1": "...", "D2": "...", "D3": "..."},
  "E": {"E1": "...", "E2": "...", "E3": "..."},
  "features": [
     {"name": "...", "description": "...", "priority": "Must|Should|Could",
      "screens": "...", "acceptance": "1. ...\n2. ..."}
  ],
  "transactions": [
     {"name": "...", "trigger": "...", "information": "...",
      "happens": "...", "sees": "..."}
  ],
  "H": {"H1": "...", "H2": "..."},
  "I": {"I1": "..."},
  "J": {"J1": "...", "J2": "...", "J3": "...", "J4": "..."},
  "K": {"K1": "..."},
  "L": {"L1": "...", "L2": "...", "L3": "...", "L4": "..."}
}
"""
import sys, os, json, copy
from docx import Document
from docx.table import Table
from docx.oxml.ns import qn

FEATURE_FIELDS = ["name", "description", "priority", "screens", "acceptance"]   # F1..F5
TXN_FIELDS     = ["trigger", "information", "happens", "sees"]                  # G2..G5 (G1 = name)


def strip_example_column(doc):
    for tbl in doc.tables:
        hdr = [c.text.strip().lower() for c in tbl.rows[0].cells]
        if "example" in hdr:
            idx = hdr.index("example")
            grid = tbl._tbl.tblGrid
            cols = grid.findall(qn("w:gridCol"))
            if idx < len(cols):
                grid.remove(cols[idx])
            for row in tbl.rows:
                tcs = row._tr.findall(qn("w:tc"))
                if idx < len(tcs):
                    row._tr.remove(tcs[idx])


def first_code(tbl):
    """Return the field code in the first column of the first data row, e.g. 'P1','F1'."""
    if len(tbl.rows) < 2:
        return ""
    return tbl.rows[1].cells[0].text.strip().upper()


def set_answer(row, text):
    """Write text into the last cell of the row (the 'Your answer' column)."""
    row.cells[-1].text = text if text is not None else ""


def fill_simple(tbl, answers):
    """answers: {'A1': 'text', ...} — match by the code in column 0 of each data row."""
    for row in tbl.rows[1:]:
        code = row.cells[0].text.strip().upper()
        if code in answers:
            set_answer(row, answers[code])


def fill_feature(tbl, feat):
    rows = tbl.rows[1:]  # F1..F5
    vals = [feat.get(k, "") for k in FEATURE_FIELDS]
    for row, val in zip(rows, vals):
        set_answer(row, val)


def fill_txn(tbl, txn):
    rows = tbl.rows[1:]  # G1..G5
    vals = [txn.get("name", "")] + [txn.get(k, "") for k in TXN_FIELDS]
    for row, val in zip(rows, vals):
        set_answer(row, val)


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    answers_path, out_path = sys.argv[1], sys.argv[2]
    here = os.path.dirname(os.path.abspath(__file__))
    tpl = sys.argv[3] if len(sys.argv) > 3 else os.path.join(here, "..", "assets", "PRD_Intake-Form_template.docx")

    with open(answers_path, "r", encoding="utf-8") as f:
        ans = json.load(f)

    doc = Document(tpl)
    strip_example_column(doc)  # idempotent: only acts if an Example column exists

    features = ans.get("features", []) or []
    transactions = ans.get("transactions", []) or []

    # Identify the F and G template blocks (first one of each), clone the rest.
    f_tbl = next((t for t in doc.tables if first_code(t).startswith("F")), None)
    g_tbl = next((t for t in doc.tables if first_code(t).startswith("G")), None)

    # Clone feature/transaction blocks to match counts (insert right after the original).
    def expand(orig_tbl, count):
        if orig_tbl is None or count <= 1:
            return [orig_tbl] if orig_tbl is not None else []
        blocks = [orig_tbl]
        ref = orig_tbl._tbl
        for _ in range(count - 1):
            new = copy.deepcopy(orig_tbl._tbl)
            ref.addnext(new)
            ref = new
            blocks.append(Table(new, orig_tbl._parent))
        return blocks

    f_blocks = expand(f_tbl, max(len(features), 1))
    g_blocks = expand(g_tbl, max(len(transactions), 1))

    # Fill simple sections by code.
    simple = {}
    for key in ("pointers", "A", "B", "C", "D", "E", "H", "I", "J", "K", "L"):
        simple.update(ans.get(key, {}) or {})
    for tbl in doc.tables:
        code = first_code(tbl)
        if code and not code.startswith(("F", "G")):
            fill_simple(tbl, simple)

    # Fill feature blocks.
    for tbl, feat in zip(f_blocks, features):
        fill_feature(tbl, feat)
    # Fill transaction blocks.
    for tbl, txn in zip(g_blocks, transactions):
        fill_txn(tbl, txn)

    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    doc.save(out_path)
    print(f"Wrote {out_path}")
    print(f"  features: {len(features)} | transactions: {len(transactions)} | tables: {len(doc.tables)}")


if __name__ == "__main__":
    main()
