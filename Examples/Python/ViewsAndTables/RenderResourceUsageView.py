"""Render the resource usage view with a daily timescale.

Source: Examples/CSharp/ExResourceUsageView.cs, RenderResourceUsageView.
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
        project = Project(data_dir / "ResourceUsageView.mpp")
        options = PdfSaveOptions()
        options.timescale = Timescale.DAYS
        options.presentation_format = PresentationFormat.RESOURCE_USAGE
        project.save(output_dir / "ResourceUsage_days_out.pdf", options)
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
