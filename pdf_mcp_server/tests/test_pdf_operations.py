import pytest
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, StreamObject
from tools import pdf_operations, shared


@pytest.fixture
def workspace(tmp_path, monkeypatch):
    """Point the tools at a temporary folder instead of the real workspace."""
    monkeypatch.setattr(shared, "WORKSPACE", tmp_path)
    monkeypatch.setattr(pdf_operations, "WORKSPACE", tmp_path)
    return tmp_path


def make_pdf(path, pages):
    writer = PdfWriter()
    for _ in range(pages):
        writer.add_blank_page(width=200, height=200)
    writer.write(str(path))


def test_merge_combines_all_pages(workspace):
    make_pdf(workspace / "a.pdf", 2)
    make_pdf(workspace / "b.pdf", 3)

    pdf_operations.merge_pdfs(["a.pdf", "b.pdf"], "merged.pdf")

    assert len(PdfReader(workspace / "merged.pdf").pages) == 5


def test_split_creates_one_file_per_page(workspace):
    make_pdf(workspace / "a.pdf", 3)

    outputs = pdf_operations.split_pdf("a.pdf", "part")

    assert outputs == ["part_page_1.pdf", "part_page_2.pdf", "part_page_3.pdf"]
    for name in outputs:
        assert len(PdfReader(workspace / name).pages) == 1


def test_select_pages_rejects_invalid_page(workspace):
    make_pdf(workspace / "a.pdf", 3)

    with pytest.raises(ValueError, match="Invalid page number 99"):
        pdf_operations.select_pages("a.pdf", [99], "out.pdf")

    assert not (workspace / "out.pdf").exists()


def test_rotate_only_changes_selected_pages(workspace):
    make_pdf(workspace / "a.pdf", 2)

    pdf_operations.rotate_pages("a.pdf", "rotated.pdf", pages=[1], degrees=90)

    pages = PdfReader(workspace / "rotated.pdf").pages
    assert pages[0].rotation == 90
    assert pages[1].rotation == 0


def make_compressible_pdf(path):
    writer = PdfWriter()
    page = writer.add_blank_page(width=200, height=200)
    stream = StreamObject()
    stream.set_data(b"0 0 m 100 100 l S\n" * 5000)
    page[NameObject("/Contents")] = writer._add_object(stream)
    writer.write(str(path))


def test_optimize_makes_file_smaller(workspace):
    make_compressible_pdf(workspace / "a.pdf")

    pdf_operations.optimize_pdf_basic("a.pdf", "small.pdf")

    before = (workspace / "a.pdf").stat().st_size
    after = (workspace / "small.pdf").stat().st_size
    assert after < before

    # Smaller must not mean lost content.
    original = PdfReader(workspace / "a.pdf").pages[0].get_contents().get_data()
    optimized = PdfReader(workspace / "small.pdf").pages[0].get_contents().get_data()
    assert optimized.split() == original.split()
