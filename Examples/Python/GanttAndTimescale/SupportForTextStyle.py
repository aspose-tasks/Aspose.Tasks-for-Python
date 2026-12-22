"""Add custom table text styles.

Source: Examples/CSharp/ExGanttChartView.cs, SupportForTextStyle.
"""
from pathlib import Path
from aspose.tasks import Field, Project
from aspose.tasks.types import Color
from aspose.tasks.visualization import FontStyles, TableTextStyle


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:SupportForTextStyle
    project = Project(data_dir / "Project5.mpp")
    view = list(project.views)[0]
    view.table_text_styles.clear()
    style = TableTextStyle(1)
    style.color = Color.red
    style.field = Field.TASK_NAME
    view.table_text_styles.append(style)
    style = TableTextStyle(1)
    style.color = Color.gray
    style.field = Field.TASK_DURATION_TEXT
    view.table_text_styles.append(style)
    style = TableTextStyle(2, FontStyles.BOLD | FontStyles.ITALIC | FontStyles.UNDERLINE)
    style.color = Color.blue
    view.table_text_styles.append(style)
    # ExEnd:SupportForTextStyle


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
