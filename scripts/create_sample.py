"""サンプルDOCXを生成するスクリプト（テスト用）"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from docx import Document

def create_sample_docx(output_path: Path) -> None:
    doc = Document()

    doc.add_heading("Resistance to Change in Thai Healthcare: A Qualitative Study", 0)

    # 著者情報（削除対象）
    doc.add_paragraph("John Smith, Jane Doe")
    doc.add_paragraph("Email: john.smith@university.ac.th")
    doc.add_paragraph("Received: 2023-01-10  Accepted: 2023-03-15")

    doc.add_heading("Abstract", 1)
    doc.add_paragraph(
        "This study examines resistance to change among healthcare professionals in Thailand. "
        "Using a qualitative approach, we conducted semi-structured interviews with 32 nurses and physicians. "
        "Findings reveal that status quo bias, institutional inertia, and lack of communication "
        "are the primary drivers of resistance. Implications for hospital management are discussed."
    )

    doc.add_heading("1. Introduction", 1)
    doc.add_paragraph(
        "Healthcare systems worldwide face continuous pressure to adapt to new technologies and policies. "
        "Thailand's public hospital sector has undergone significant reform over the past decade, "
        "yet implementation of evidence-based practices remains uneven. "
        "Resistance to change (RTC) is frequently cited as a barrier to successful reform."
    )
    doc.add_paragraph(
        "This paper investigates the qualitative dimensions of RTC in Thai hospitals, "
        "drawing on interviews conducted between 2022 and 2023. "
        "We seek to answer: What factors drive healthcare workers to resist organizational change?"
    )

    doc.add_heading("2. Literature Review", 1)
    doc.add_paragraph(
        "Resistance to change has been studied extensively in organizational behavior literature. "
        "Oreg (2003) identified four dimensions: routine seeking, emotional reaction, "
        "short-term focus, and cognitive rigidity. "
        "In healthcare contexts, Coch and French (1948) demonstrated that participation "
        "in change planning reduces resistance."
    )
    doc.add_paragraph(
        "Status quo bias, first described by Samuelson and Zeckhauser (1988), "
        "refers to the tendency to prefer the current state of affairs. "
        "In hospital settings, this manifests as reluctance to adopt new clinical protocols."
    )

    doc.add_heading("3. Methodology", 1)
    doc.add_paragraph(
        "We employed a qualitative phenomenological design. "
        "Purposive sampling was used to recruit 32 participants from three public hospitals in Bangkok. "
        "Semi-structured interviews lasted 45–90 minutes and were conducted in Thai."
    )

    # 統計記述（削除対象）
    doc.add_paragraph("n = 32, age M = 41.2 (SD = 8.3), p < 0.001, χ² (3) = 12.4, OR = 2.1 CI [1.3, 3.4]")

    doc.add_heading("4. Findings", 1)
    doc.add_paragraph(
        "Three major themes emerged from the thematic analysis: "
        "(1) fear of the unknown, (2) distrust of management, and (3) workload concerns."
    )
    doc.add_paragraph(
        "Participants frequently expressed anxiety about new electronic health record systems. "
        "As one nurse explained: 'We were never properly trained. The new system just appeared one day.'"
    )
    doc.add_paragraph(
        "A senior physician noted: 'Management makes decisions without consulting clinicians. "
        "How can we trust changes imposed from above?'"
    )
    doc.add_paragraph(
        "Another participant stated: 'Every change means more paperwork. "
        "We are already overwhelmed. There is no time to learn new things properly.'"
    )

    # 表の数値行（削除対象）
    doc.add_heading("Table 1. Participant Demographics", 2)
    doc.add_paragraph("32  41.2  8.3  18  14")
    doc.add_paragraph("15  38.5  7.1  9   6")
    doc.add_paragraph("17  43.6  9.2  9   8")

    doc.add_heading("5. Discussion", 1)
    doc.add_paragraph(
        "The findings align with Oreg's (2003) model of individual resistance to change. "
        "Fear of the unknown corresponds to the emotional reaction dimension, "
        "while distrust of management reflects cognitive rigidity and short-term thinking. "
        "Workload concerns suggest that Thai healthcare workers engage in rational cost-benefit analysis "
        "when evaluating proposed changes."
    )
    doc.add_paragraph(
        "Importantly, status quo bias appears embedded in the organizational culture of Thai hospitals. "
        "This is consistent with Hofstede's findings on power distance and uncertainty avoidance "
        "in Thai society, which may amplify individual tendencies toward RTC."
    )

    doc.add_heading("6. Conclusion", 1)
    doc.add_paragraph(
        "This qualitative study illuminates the complex interplay of individual, organizational, "
        "and cultural factors driving resistance to change in Thai healthcare. "
        "Effective change management must address communication deficits, "
        "provide adequate training, and involve frontline workers in planning processes. "
        "Future research should examine whether these patterns persist across other Southeast Asian contexts."
    )

    # 削除対象セクション
    doc.add_heading("Acknowledgements", 1)
    doc.add_paragraph(
        "The authors thank the hospital administrators and staff who participated in this study. "
        "Funding was provided by the Thailand Research Fund."
    )

    doc.add_heading("Funding", 1)
    doc.add_paragraph("This research received no specific grant from any funding agency.")

    doc.add_heading("References", 1)
    doc.add_paragraph("Coch, L., & French, J. R. P. (1948). Overcoming resistance to change. Human Relations, 1(4), 512–532.")
    doc.add_paragraph("Oreg, S. (2003). Resistance to change. Journal of Applied Psychology, 88(4), 587–604.")
    doc.add_paragraph("Samuelson, W., & Zeckhauser, R. (1988). Status quo bias in decision making. Journal of Risk and Uncertainty, 1(1), 7–59.")

    doc.add_heading("Appendix A. Interview Guide", 1)
    doc.add_paragraph("1. Can you describe a recent change initiative at your hospital?")
    doc.add_paragraph("2. How did you feel about this change?")
    doc.add_paragraph("3. What factors made it difficult to adapt?")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(output_path))
    print(f"サンプルDOCX作成完了: {output_path}")


if __name__ == "__main__":
    create_sample_docx(Path("input/sample_thailand.docx"))
