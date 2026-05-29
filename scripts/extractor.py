"""
テキスト抽出モジュール
PDF/DOCXからraw textを取り出す
"""
import fitz  # PyMuPDF
from docx import Document
from pathlib import Path


def extract_from_pdf(pdf_path: Path) -> tuple[str, bool]:
    """PDFからテキスト抽出。戻り値は (text, is_scanned)"""
    doc = fitz.open(str(pdf_path))
    pages_text = []
    total_chars = 0

    for page in doc:
        text = page.get_text()
        pages_text.append(text)
        total_chars += len(text.strip())

    doc.close()

    # ページ数に対してテキストが極端に少ない場合はスキャンPDFと判定
    num_pages = len(pages_text)
    avg_chars = total_chars / num_pages if num_pages > 0 else 0
    is_scanned = avg_chars < 50  # 1ページ平均50文字未満ならスキャン疑い

    full_text = "\n".join(pages_text)
    return full_text, is_scanned


def extract_from_docx(docx_path: Path) -> str:
    """DOCXからテキスト抽出"""
    doc = Document(str(docx_path))
    paragraphs = [p.text for p in doc.paragraphs if p.text.strip()]
    return "\n".join(paragraphs)


def extract_text(file_path: Path) -> tuple[str, bool, str]:
    """
    ファイル種別を判定してテキスト抽出
    戻り値: (raw_text, is_scanned, file_type)
    """
    suffix = file_path.suffix.lower()

    if suffix == ".pdf":
        text, is_scanned = extract_from_pdf(file_path)
        return text, is_scanned, "pdf"
    elif suffix in (".docx", ".doc"):
        text = extract_from_docx(file_path)
        return text, False, "docx"
    else:
        raise ValueError(f"未対応のファイル形式: {suffix}")
