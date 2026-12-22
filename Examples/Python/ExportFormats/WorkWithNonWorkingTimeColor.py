"""Set the rendering color for non-working time.

Source: Examples/CSharp/SavingOptions/ExPdfSaveOptions.cs, WorkWithNonWorkingTimeColor.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.types import Color


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:WorkWithNonWorkingTimeColor
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "ReadCurrencyProperties.mpp")
    options = PdfSaveOptions()
    options.non_working_time_color = Color.light_gray
    project.save(output_dir / "ReadCurrencyProperties_out.pdf", options)
    # ExEnd:WorkWithNonWorkingTimeColor


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
