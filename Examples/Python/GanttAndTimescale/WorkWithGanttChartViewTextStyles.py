"""Inspect Gantt chart text styles.

Source: Examples/CSharp/ExGanttChartView.cs, WorkWithGanttChartViewTextStyles.
"""
from pathlib import Path
from aspose.tasks import Prj, Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Project2.mpp")
    project[Prj.STATUS_DATE] = project[Prj.START_DATE]
    view = list(project.views)[0]
    for style in view.text_styles:
        print(f"Style Item Type: {style.item_type}")
        print(f"Style Font name: {style.font.font_family}\n")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
