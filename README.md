# KH Coder Paper Preprocessor

PDF/DOCXの学術論文をKH Coder用テキストに前処理するパイプライン。

## セットアップ

```bash
pip install -r requirements.txt
```

## 使い方

```bash
python scripts/run_pipeline.py \
  --input input/sample.pdf \
  --paper-id thailand_2-6 \
  --country Thailand \
  --category "Status Quo Bias / Resistance to Change"
```

## 出力（`output/<paper-id>/` 以下）

| ファイル | 内容 |
|---|---|
| `khcoder_cleaned.txt` | KH Coderに投入するクリーニング済みテキスト |
| `cleaning_notes.txt` | 削除セクション・行数などのクリーニング記録 |
| `metadata.json` | 処理メタデータ（文字数、国、カテゴリ等） |
| `processing_log.txt` | 実行ログ |

## 保持するセクション

Abstract / Introduction / Literature Review / Discussion / Conclusion / Findings / Interview引用

## 削除するセクション

References / Appendix / Funding / Acknowledgements / 著者情報 / 表の数値行 / 統計記述の密集行

## スキャンPDFへの対応

スキャンPDFはテキスト抽出できないため警告を出して処理を中断します。
事前にOCR（Adobe Acrobat、tesseract等）でテキストPDFに変換してください。
