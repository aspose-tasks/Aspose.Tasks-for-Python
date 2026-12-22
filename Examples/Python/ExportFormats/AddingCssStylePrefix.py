"""Set a CSS prefix for HTML export.

Source: Examples/CSharp/SavingOptions/ExHtmlSaveOptions.cs, AddingCssStylePrefix.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import HtmlSaveOptions


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:AddingCssStylePrefix
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "CreateProject2.mpp")
    options = HtmlSaveOptions()
    options.css_style_prefix = "test_prefix"
    project.save(output_dir / "TestCssStylePrefix_out.html", options)
    # ExEnd:AddingCssStylePrefix


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
