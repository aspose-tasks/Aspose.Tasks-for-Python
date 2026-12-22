"""Render only the second page as JPEG.

Source: Examples/CSharp/SavingOptions/ExImageSaveOptions.cs, SaveSelectedPagesImageSaveOptions.
"""
from pathlib import Path
from aspose.tasks import Prj, Project
from aspose.tasks.saving import ImageSaveOptions, SaveFileFormat
from aspose.tasks.visualization import PageSize


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:SaveSelectedPagesImageSaveOptions
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
    options = ImageSaveOptions(SaveFileFormat.JPEG)
    options.render_to_single_page = False
    options.start_date = project[Prj.START_DATE]
    options.end_date = project[Prj.FINISH_DATE]
    options.page_size = PageSize.LETTER
    options.pages.append(2)
    project.save(output_dir / "SaveSelectedPagesImageSaveOptions_page2_out.jpeg", options)
    # ExEnd:SaveSelectedPagesImageSaveOptions


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
