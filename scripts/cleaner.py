"""
テキストクリーニングモジュール
KH Coder向けに不要セクションを除去し、有用セクションを保持する
"""
import re
from dataclasses import dataclass, field


# 優先して残すセクション見出しのパターン（大文字小文字不問）
KEEP_SECTIONS = [
    r"abstract",
    r"introduction",
    r"literature\s+review",
    r"theoretical\s+framework",
    r"background",
    r"findings",
    r"results\s+and\s+discussion",
    r"discussion",
    r"conclusion",
    r"qualitative",
    r"interview",
    r"thematic\s+analysis",
]

# 削除するセクション見出しのパターン
REMOVE_SECTIONS = [
    r"references",
    r"bibliography",
    r"appendix",
    r"appendices",
    r"funding",
    r"acknowledgements?",
    r"acknowledgments?",
    r"conflict\s+of\s+interest",
    r"author\s+(information|contributions?|details?|notes?)",
    r"about\s+the\s+authors?",
    r"declarations?",
    r"data\s+availability",
    r"supplementary",
    r"ethics\s+(approval|statement)",
]

# 統計・数値パターン（削除対象）
STATS_PATTERN = re.compile(
    r"\b(n\s*=\s*\d+|p\s*[<>=]\s*[\d.]+|χ²\s*[\(\d,\s\)]*=\s*[\d.]+|"
    r"t\s*\(\d+\)\s*=\s*[\d.]+|F\s*\(\d+,\s*\d+\)\s*=\s*[\d.]+|"
    r"r\s*=\s*[\d.]+|OR\s*=\s*[\d.]+|CI\s*[\d.%\-\[\]]+)\b",
    re.IGNORECASE,
)

# 表の行（数値が大半を占める行）を検出するパターン
TABLE_ROW_PATTERN = re.compile(r"^[\d\s.,;%\(\)\-\+/±]+$")

# ヘッダー・フッター系（ページ番号など）
PAGE_NUMBER_PATTERN = re.compile(r"^\s*\d+\s*$")
DOI_PATTERN = re.compile(r"https?://doi\.org/\S+|doi:\s*\S+", re.IGNORECASE)

# 著者情報行のパターン
AUTHOR_LINE_PATTERN = re.compile(
    r"^(received|accepted|published|copyright|©|\*\s*corresponding|"
    r"email:|e-mail:|orcid:)",
    re.IGNORECASE,
)


@dataclass
class CleaningNotes:
    removed_sections: list[str] = field(default_factory=list)
    removed_lines: int = 0
    stats_lines_removed: int = 0
    table_lines_removed: int = 0
    warnings: list[str] = field(default_factory=list)

    def summary(self) -> str:
        lines = [
            "=== クリーニング記録 ===",
            f"削除セクション: {', '.join(self.removed_sections) if self.removed_sections else 'なし'}",
            f"削除行数（合計）: {self.removed_lines}",
            f"  うち統計記述行: {self.stats_lines_removed}",
            f"  うち表の数値行: {self.table_lines_removed}",
        ]
        if self.warnings:
            lines.append("警告:")
            lines.extend(f"  - {w}" for w in self.warnings)
        return "\n".join(lines)


def _build_section_pattern(patterns: list[str]) -> re.Pattern:
    joined = "|".join(patterns)
    # 見出し行：行頭に番号やスペースがあってもマッチ、末尾に句読点なし
    return re.compile(
        rf"^\s*(\d+[\.\d]*\s+)?({joined})\s*:?\s*$",
        re.IGNORECASE | re.MULTILINE,
    )


KEEP_PATTERN = _build_section_pattern(KEEP_SECTIONS)
REMOVE_PATTERN = _build_section_pattern(REMOVE_SECTIONS)


def _is_stats_heavy(line: str) -> bool:
    """統計記述が多い行かを判定"""
    stripped = line.strip()
    if not stripped or len(stripped) < 5:
        return False
    matches = STATS_PATTERN.findall(stripped)
    return len(matches) >= 2


def _is_table_row(line: str) -> bool:
    """表の数値行かを判定"""
    stripped = line.strip()
    if not stripped or len(stripped) < 3:
        return False
    return bool(TABLE_ROW_PATTERN.match(stripped))


def clean_text(raw_text: str) -> tuple[str, CleaningNotes]:
    """
    raw textをKH Coder向けにクリーニングする
    戻り値: (cleaned_text, CleaningNotes)
    """
    notes = CleaningNotes()
    lines = raw_text.splitlines()

    # --- フェーズ1: セクション単位での削除 ---
    # セクション見出しを検出し、削除セクションに入ったら除外
    cleaned_lines = []
    in_remove_section = False
    current_section = ""

    for line in lines:
        # 見出し行の判定
        if REMOVE_PATTERN.match(line):
            in_remove_section = True
            current_section = line.strip()
            notes.removed_sections.append(current_section)
            notes.removed_lines += 1
            continue

        if KEEP_PATTERN.match(line):
            in_remove_section = False

        if in_remove_section:
            notes.removed_lines += 1
            continue

        cleaned_lines.append(line)

    # --- フェーズ2: 行レベルのクリーニング ---
    final_lines = []
    for line in cleaned_lines:
        stripped = line.strip()

        # ページ番号のみの行
        if PAGE_NUMBER_PATTERN.match(stripped):
            notes.removed_lines += 1
            continue

        # DOI行
        if DOI_PATTERN.match(stripped):
            notes.removed_lines += 1
            continue

        # 著者情報行
        if AUTHOR_LINE_PATTERN.match(stripped):
            notes.removed_lines += 1
            continue

        # 統計記述が密集した行
        if _is_stats_heavy(stripped):
            notes.stats_lines_removed += 1
            notes.removed_lines += 1
            continue

        # 表の数値行
        if _is_table_row(stripped):
            notes.table_lines_removed += 1
            notes.removed_lines += 1
            continue

        final_lines.append(line)

    # --- フェーズ3: 連続する空行を圧縮 ---
    result_lines = []
    prev_blank = False
    for line in final_lines:
        is_blank = not line.strip()
        if is_blank and prev_blank:
            continue
        result_lines.append(line)
        prev_blank = is_blank

    cleaned_text = "\n".join(result_lines).strip()
    return cleaned_text, notes
