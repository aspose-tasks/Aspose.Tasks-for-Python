"""Export all pages or a selected HTML page.

Source: Examples/CSharp/SavingOptions/ExHtmlSaveOptions.cs, WorkWithHtmlSaveOptions.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import HtmlSaveOptions


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:WorkWithHtmlSaveOptions
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "CreateProject2.mpp")
    options = HtmlSaveOptions()
    project.save(output_dir / "SaveProjectDataAsHTML_out.html", options)
    options = HtmlSaveOptions()
    options.pages.append(2)
    project.save(output_dir / "SaveProjectDataAsHTML2_out.html", options)
    # ExEnd:WorkWithHtmlSaveOptions


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
