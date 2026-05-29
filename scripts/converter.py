"""
PDF→DOCX変換モジュール（オプション）
pdf2docx が利用可能な場合のみ変換を試みる
"""
from pathlib import Path


def try_convert_pdf_to_docx(pdf_path: Path, output_dir: Path) -> Path | None:
    """
    PDFをDOCXに変換を試みる。
    成功したらDOCXのパスを返す。失敗・未インストールならNoneを返す。
    """
    try:
        from pdf2docx import Converter  # type: ignore
    except ImportError:
        return None

    docx_path = output_dir / (pdf_path.stem + "_converted.docx")
    try:
        cv = Converter(str(pdf_path))
        cv.convert(str(docx_path), start=0, end=None)
        cv.close()
        return docx_path
    except Exception:
        # 変換失敗してもパイプラインは続行する
        return None
