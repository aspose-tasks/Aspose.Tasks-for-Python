"""Render task usage with predefined timescales.

Source: Examples/CSharp/ExTaskUsageView.cs, RenderTaskUsageViewWithPredefinedTimescales.
"""
from pathlib import Path
from aspose.tasks import Project, OperationNotSupportedError
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import PresentationFormat, Timescale


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    try:
        project = Project(data_dir / "TaskUsageView.mpp")
        options = PdfSaveOptions()
        options.presentation_format = PresentationFormat.TASK_USAGE
        for timescale, suffix in (
            (Timescale.DAYS, "days"),
            (Timescale.THIRDS_OF_MONTHS, "thirdsOfMonths"),
            (Timescale.MONTHS, "months"),
        ):
            options.timescale = timescale
            project.save(output_dir / f"TaskUsageView_result_{suffix}_out.pdf", options)
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
