"""Tests for server/main.py fixes (F-03, F-04, F-07, F-10)."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from docx import Document
from docx.oxml.ns import qn

SRC_ROOT = Path(__file__).resolve().parent.parent
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

import server.main as srv  # noqa: E402


def test_save_draft_as_docx_runs_fix_docx_tables(tmp_path: Path) -> None:
    """F-03: save_draft_as_docx must apply table width and header-row fixes after pandoc."""

    def fake_pandoc(cmd: list[str], **_kwargs: object) -> SimpleNamespace:
        out_path = Path(cmd[cmd.index("-o") + 1])
        doc = Document()
        table = doc.add_table(rows=2, cols=5)
        for idx, heading in enumerate(["Sr.No", "Annx", "Particulars", "Date", "Pgs"]):
            table.rows[0].cells[idx].text = heading
        doc.save(str(out_path))
        return SimpleNamespace(returncode=0, stdout="", stderr="")

    output_docx = tmp_path / "draft-v1.docx"
    with patch.object(srv.subprocess, "run", side_effect=fake_pandoc):
        res = srv.save_draft_as_docx("# Test Heading", str(output_docx))

    assert res["success"] is True
    assert res["tables_fixed"] == 1

    fixed_doc = Document(str(output_docx))
    tbl = fixed_doc.tables[0]
    layouts = tbl._tbl.tblPr.findall(qn("w:tblLayout"))
    assert len(layouts) == 1
    assert layouts[0].get(qn("w:type")) == "fixed"
    assert all(run.bold for cell in tbl.rows[0].cells for p in cell.paragraphs for run in p.runs)


def test_pyproject_pins_mcp_below_2_and_declares_python_docx() -> None:
    """F-03 & Rule 10: pyproject.toml declares python-docx and pins mcp<2."""
    pyproject = (SRC_ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert "python-docx" in pyproject
    assert re.search(r"mcp\[cli\][^\"\n]*<2", pyproject) is not None


def test_acronym_to_case_type_populated_and_valid() -> None:
    """F-04: list_case_types returns a non-empty acronym map covering all CASE_TYPES."""
    result = srv.list_case_types()
    mapping = result["acronym_to_case_type"]
    assert len(mapping) > 0
    assert set(mapping.values()) == set(srv.CASE_TYPES)


def test_save_artifact_allows_case_config_and_rejects_docx(tmp_path: Path) -> None:
    """F-07: save_artifact accepts case-config.md and rejects binary .docx filenames."""
    case_folder = tmp_path / "case"
    case_folder.mkdir()

    ok = srv.save_artifact(str(case_folder), "case-config.md", "State: Karnataka\n")
    assert ok["success"] is True
    assert (case_folder / "case-config.md").read_text(encoding="utf-8") == "State: Karnataka\n"

    for docx_name in ("draft-v1.docx", "draft-v2.docx", "final-draft.docx"):
        bad = srv.save_artifact(str(case_folder), docx_name, "not-a-docx")
        assert bad["success"] is False


def test_section_10_description_distinguishes_reference_order_from_application() -> None:
    """F-10: Section 10 is an appropriate Government Reference Order, not a workman application."""
    desc = srv.CASE_TYPE_DESCRIPTIONS["id-act-section-10-reference"].lower()
    assert "reference application" not in desc
    assert "government" in desc
    assert "reference order" in desc
