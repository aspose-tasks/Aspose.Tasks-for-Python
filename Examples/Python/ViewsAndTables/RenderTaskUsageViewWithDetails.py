"""Render task usage with different details column settings.

Source: Examples/CSharp/ExProject.cs, RenderTaskUsageViewWithDetails.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.visualization import HorizontalStringAlignment
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "TaskUsageViewWithDetails.mpp")
    view = project.default_view
    view.display_details_header_column = False
    view.repeat_details_header_on_all_rows = False
    view.align_details_data = HorizontalStringAlignment.NEAR
    project.save(output_dir / "task usage1_out.pdf", SaveFileFormat.PDF)
    view.display_details_header_column = True
    view.repeat_details_header_on_all_rows = True
    view.align_details_data = HorizontalStringAlignment.FAR
    project.save(output_dir / "task usage2_out.pdf", SaveFileFormat.PDF)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
