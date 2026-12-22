"""Render a task usage view with custom timescale tiers.

Source: Examples/CSharp/ExTaskUsageView.cs, RenderTaskUsageViewWithTimescaleDefinedInView.
"""
from pathlib import Path
from aspose.tasks import Project, OperationNotSupportedError
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import PresentationFormat, Timescale
from aspose.tasks.visualization import DateLabel, TimescaleUnit


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    try:
        project = Project(data_dir / "TaskUsageView.mpp")
        view = list(project.views)[2]
        view.top_timescale_tier.unit = TimescaleUnit.NONE
        view.middle_timescale_tier.unit = TimescaleUnit.WEEKS
        view.middle_timescale_tier.label = DateLabel.WEEK_DDD_M_DD
        view.middle_timescale_tier.count = 1
        view.bottom_timescale_tier.unit = TimescaleUnit.DAYS
        view.bottom_timescale_tier.label = DateLabel.DAY_MM_DD
        view.bottom_timescale_tier.count = 1
        options = PdfSaveOptions()
        options.timescale = Timescale.DEFINED_IN_VIEW
        options.presentation_format = PresentationFormat.TASK_USAGE
        project.save(output_dir / "TaskUsageView_CustomTimescale_out.pdf", options)
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
