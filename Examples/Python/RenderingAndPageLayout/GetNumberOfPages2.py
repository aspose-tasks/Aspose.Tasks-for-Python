"""Count pages with HTML rendering options.

Source: Examples/CSharp/ExProject.cs, GetNumberOfPages2.
"""
from pathlib import Path
from aspose.tasks import Prj, Project
from aspose.tasks.saving import HtmlSaveOptions
from aspose.tasks.visualization import PageSize, Timescale


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "GetNumberOfPages.mpp")
    options = HtmlSaveOptions()
    options.include_project_name_in_page_header = False
    options.include_project_name_in_title = False
    options.page_size = PageSize.A4
    options.timescale = Timescale.DAYS
    options.start_date = project[Prj.START_DATE].replace(hour=0, minute=0, second=0, microsecond=0)
    options.end_date = project[Prj.FINISH_DATE].replace(hour=0, minute=0, second=0, microsecond=0)
    print(project.get_page_count(options))
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
