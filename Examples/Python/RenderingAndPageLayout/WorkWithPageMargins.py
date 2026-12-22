"""Configure page margins and borders.

Source: Examples/CSharp/ExPageMargins.cs, WorkWithPageMargins.
"""
from pathlib import Path
from aspose.tasks import Project, OperationNotSupportedError
from aspose.tasks.saving import SaveFileFormat
from aspose.tasks.visualization import Border


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:WorkWithPageMargins
        project = Project(data_dir / "Project2.mpp")
        margins = project.default_view.page_info.margins
        margins.left = margins.top = margins.right = margins.bottom = 10.0
        margins.borders = Border.OUTSIDE_PAGES
        project.save(output_dir / "WorkWithPageMargins_out.mpp", SaveFileFormat.MPP)
        # ExEnd:WorkWithPageMargins
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
