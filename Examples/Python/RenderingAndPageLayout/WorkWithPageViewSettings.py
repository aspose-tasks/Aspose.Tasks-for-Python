"""Render project notes and page columns.

Source: Examples/CSharp/ExPageViewSettings.cs, WorkWithPageViewSettings.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:RenderCommentsWhenConverting
    project = Project(data_dir / "Input.mpp")
    settings = project.default_view.page_info.page_view_settings
    settings.first_columns_count = 2
    settings.print_notes = True
    settings.fit_timescale_to_end_of_page = True
    settings.print_all_sheet_columns = True
    settings.print_blank_pages = False
    settings.print_first_columns_count_on_all_pages = True
    project.save(output_dir / "ProjectWithComments_out.pdf", SaveFileFormat.PDF)
    # ExEnd:RenderCommentsWhenConverting


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
