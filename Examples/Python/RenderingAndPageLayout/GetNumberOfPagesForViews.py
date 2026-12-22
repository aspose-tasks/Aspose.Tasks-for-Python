"""Count pages for resource usage views at different timescales.

Source: Examples/CSharp/ExProject.cs, GetNumberOfPagesForViews.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.visualization import PresentationFormat, Timescale


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "GetNumberOfPagesForViews.mpp")
    print(f"Number of Pages = '{project.get_page_count(PresentationFormat.RESOURCE_USAGE)}'")
    for scale in (Timescale.DAYS, Timescale.MONTHS, Timescale.THIRDS_OF_MONTHS):
        print(f"Number of Pages = '{project.get_page_count(PresentationFormat.RESOURCE_USAGE, scale)}'")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
