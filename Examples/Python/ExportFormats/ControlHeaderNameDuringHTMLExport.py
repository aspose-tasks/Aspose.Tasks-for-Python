"""Control project titles and headers in HTML.

Source: Examples/CSharp/SavingOptions/ExHtmlSaveOptions.cs, ControlHeaderNameDuringHTMLExport.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import HtmlSaveOptions


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:ControlHeaderNameDuringHTMLExport
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "CreateProject2.mpp")
    options = HtmlSaveOptions()
    options.include_project_name_in_title = False
    options.include_project_name_in_page_header = False
    options.pages = [1]
    project.save(output_dir / "ControlHeaderNameDuringHTMLExport_out.html", options)
    # ExEnd:ControlHeaderNameDuringHTMLExport


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
