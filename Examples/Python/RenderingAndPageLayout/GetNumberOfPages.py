"""Count project pages for different timescales.

Source: Examples/CSharp/ExProject.cs, GetNumberOfPages.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.visualization import Timescale


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "GetNumberOfPages.mpp")
    print(f"Page count: {project.get_page_count()}")
    print(f"Page count (Month): {project.get_page_count(Timescale.MONTHS)}")
    print(f"Page count (Thirds of Months): {project.get_page_count(Timescale.THIRDS_OF_MONTHS)}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
