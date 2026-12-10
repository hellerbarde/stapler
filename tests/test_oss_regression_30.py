from PyPDF2 import PdfFileReader, PdfFileWriter

from staplelib import main


def test_cat_selects_pages_from_extensionless_pdfs(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    for name, widths in (("file1", (100, 110)), ("2nd", (200, 210)), ("1", (300, 310))):
        writer = PdfFileWriter()
        for width in widths:
            writer.addBlankPage(width=width, height=100)
        with (tmp_path / name).open("wb") as pdf:
            writer.write(pdf)

    exit_code = 0
    try:
        main(["cat", "file1", "1", "2nd", "1", "out.pdf"])
    except SystemExit as error:
        exit_code = error.code
    assert exit_code == 0, capsys.readouterr().err

    with (tmp_path / "out.pdf").open("rb") as pdf:
        widths = [page.mediaBox.getWidth() for page in PdfFileReader(pdf).pages]
    assert widths == [100, 200]
