"""Reduce whitespace above the image footer.

Source: Examples/CSharp/SavingOptions/ExImageSaveOptions.cs, ReducingGapBetweenTasksListAndFooter.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import ImageSaveOptions, SaveFileFormat
from aspose.tasks.visualization import PageSize, Timescale


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:ReducingGapBetweenTasksListAndFooter
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "CreateProject2.mpp")
    options = ImageSaveOptions(SaveFileFormat.PNG)
    options.reduce_footer_gap = True
    options.render_to_single_page = False
    options.page_size = PageSize.A0
    options.timescale = Timescale.DAYS
    project.save(output_dir / "ReducingGapBetweenTasksListAndFooter_out.png", options)
    # ExEnd:ReducingGapBetweenTasksListAndFooter


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
