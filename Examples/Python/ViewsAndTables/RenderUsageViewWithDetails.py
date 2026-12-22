"""Render task usage with different detail header settings.

Source: Examples/CSharp/ExUsageView.cs, RenderTaskUsageViewWithDetails.
"""
from pathlib import Path
from aspose.tasks import Project, OperationNotSupportedError
from aspose.tasks.saving import SaveFileFormat
from aspose.tasks.visualization import HorizontalStringAlignment


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    try:
        project = Project(data_dir / "TaskUsageViewWithDetails.mpp")
        view = project.default_view
        view.display_details_header_column = False
        view.repeat_details_header_on_all_rows = False
        view.display_short_detail_header_names = False
        view.align_details_data = HorizontalStringAlignment.NEAR
        project.save(output_dir / "task usage1_out.pdf", SaveFileFormat.PDF)
        view.display_details_header_column = True
        view.repeat_details_header_on_all_rows = True
        view.align_details_data = HorizontalStringAlignment.FAR
        project.save(output_dir / "task usage2_out.pdf", SaveFileFormat.PDF)
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
