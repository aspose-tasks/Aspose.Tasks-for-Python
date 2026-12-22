"""Set normal and interval gridline styles.

Source: Examples/CSharp/ExGridlines.cs, WorkWithGridlines.
"""
from pathlib import Path
from aspose.tasks import Project, OperationNotSupportedError
from aspose.tasks.saving import SaveFileFormat
from aspose.tasks.visualization import GridlineType, LinePattern
from aspose.tasks.types import Color


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart
        project = Project(data_dir / "Project2.mpp")
        gridlines = list(project.views)[0].gridlines[0]
        gridlines.interval = 2
        gridlines.interval_color = Color.red
        gridlines.interval_pattern = LinePattern.SOLID
        gridlines.normal_color = Color.blue
        gridlines.normal_pattern = LinePattern.CLOSE_DOT
        gridlines.type = GridlineType.GANTT_ROW
        project.save(output_dir / "WorkWithGridlines_out.mpp", SaveFileFormat.MPP)
        # ExEnd
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
