"""
KH Coder論文前処理パイプライン
使用例:
  python scripts/run_pipeline.py \
    --input input/sample.pdf \
    --paper-id thailand_2-6 \
    --country Thailand \
    --category "Status Quo Bias / Resistance to Change"
"""
import argparse
import json
import sys
import traceback
from datetime import datetime
from pathlib import Path

# scripts/ ディレクトリを sys.path に追加（直接実行用）
sys.path.insert(0, str(Path(__file__).parent))

from cleaner import clean_text
from converter import try_convert_pdf_to_docx
from extractor import extract_text


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="KH Coder用論文前処理パイプライン"
    )
    parser.add_argument("--input", required=True, help="入力ファイルパス (PDF or DOCX)")
    parser.add_argument("--paper-id", required=True, help="論文ID（出力ディレクトリ名に使用）")
    parser.add_argument("--country", default="", help="対象国")
    parser.add_argument("--category", default="", help="分析カテゴリ")
    parser.add_argument("--output-dir", default="output", help="出力ルートディレクトリ")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    start_time = datetime.now()

    input_path = Path(args.input)
    output_root = Path(args.output_dir) / args.paper_id
    output_root.mkdir(parents=True, exist_ok=True)

    log_lines: list[str] = []

    def log(msg: str) -> None:
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        line = f"[{ts}] {msg}"
        print(line)
        log_lines.append(line)

    log(f"パイプライン開始: {input_path}")
    log(f"出力ディレクトリ: {output_root}")

    # --- 入力ファイル確認 ---
    if not input_path.exists():
        log(f"ERROR: 入力ファイルが存在しません: {input_path}")
        return 1

    # --- PDF→DOCX変換（オプション）---
    converted_docx = None
    if input_path.suffix.lower() == ".pdf":
        log("PDFを検出。DOCX変換を試みます...")
        converted_docx = try_convert_pdf_to_docx(input_path, output_root)
        if converted_docx:
            log(f"DOCX変換成功: {converted_docx}")
        else:
            log("DOCX変換スキップ（pdf2docx未インストールまたは変換失敗）。PDFから直接抽出します。")

    # --- テキスト抽出 ---
    # 変換成功したDOCXがあればそちらを優先
    extract_source = converted_docx if converted_docx else input_path
    log(f"テキスト抽出: {extract_source}")

    try:
        raw_text, is_scanned, file_type = extract_text(extract_source)
    except Exception as e:
        log(f"ERROR: テキスト抽出失敗: {e}")
        traceback.print_exc()
        return 1

    # スキャンPDFの警告
    if is_scanned:
        log("WARNING: スキャンPDFと判定されました。テキスト抽出が不完全な可能性があります。")
        log("WARNING: OCRツール（例: Adobe Acrobat、tesseract）でテキストPDFに変換してから再実行してください。")
        # スキャンPDFでもゼロでなければ続行、完全に空なら終了
        if not raw_text.strip():
            log("ERROR: テキストを抽出できませんでした。処理を中断します。")
            _write_log(output_root, log_lines)
            return 1

    log(f"抽出文字数（raw）: {len(raw_text)}")

    # --- クリーニング ---
    log("テキストクリーニング開始...")
    cleaned_text, notes = clean_text(raw_text)
    log(f"クリーニング後文字数: {len(cleaned_text)}")
    log(f"削除セクション: {notes.removed_sections}")

    # --- 出力1: khcoder_cleaned.txt ---
    cleaned_path = output_root / "khcoder_cleaned.txt"
    cleaned_path.write_text(cleaned_text, encoding="utf-8")
    log(f"出力: {cleaned_path}")

    # --- 出力2: cleaning_notes.txt ---
    notes_path = output_root / "cleaning_notes.txt"
    notes_path.write_text(notes.summary(), encoding="utf-8")
    log(f"出力: {notes_path}")

    # --- 出力3: metadata.json ---
    end_time = datetime.now()
    metadata = {
        "paper_id": args.paper_id,
        "country": args.country,
        "category": args.category,
        "input_file": str(input_path),
        "input_file_type": file_type,
        "is_scanned_pdf": is_scanned,
        "converted_docx": str(converted_docx) if converted_docx else None,
        "raw_char_count": len(raw_text),
        "cleaned_char_count": len(cleaned_text),
        "removed_sections": notes.removed_sections,
        "removed_lines": notes.removed_lines,
        "warnings": notes.warnings,
        "processed_at": start_time.isoformat(),
        "elapsed_seconds": (end_time - start_time).total_seconds(),
    }
    meta_path = output_root / "metadata.json"
    meta_path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
    log(f"出力: {meta_path}")

    # --- 出力4: processing_log.txt ---
    _write_log(output_root, log_lines)

    log("パイプライン正常終了")
    return 0


def _write_log(output_root: Path, log_lines: list[str]) -> None:
    log_path = output_root / "processing_log.txt"
    log_path.write_text("\n".join(log_lines), encoding="utf-8")
    print(f"ログ出力: {log_path}")


if __name__ == "__main__":
    sys.exit(main())
