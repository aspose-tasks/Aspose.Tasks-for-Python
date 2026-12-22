"""Configure page info, header, footer and legend.

Source: Examples/CSharp/ExGanttChartColumn.cs, WorkWithPageInfo.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.visualization import PrinterPaperSize, HeaderFooterInfo, PageLegend


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:WorkWithPageInfo
    project = Project(data_dir / "Project2.mpp")
    info = project.default_view.page_info
    print(f"Modify Page Info: {info.name}")
    info.margins.left = info.margins.top = info.margins.right = info.margins.bottom = 10.0
    info.page_settings.is_portrait = True
    info.page_settings.paper_size = PrinterPaperSize.PAPER_A4
    info.page_view_settings.print_notes = True
    for label, section in (("header", HeaderFooterInfo()), ("legend", PageLegend()), ("footer", HeaderFooterInfo())):
        section.left_text = f"Left {label} text"
        section.centered_text = f"Centered {label} text"
        section.right_text = f"Right {label} text"
        setattr(info, label, section)
    # ExEnd:WorkWithPageInfo


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
