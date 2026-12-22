"""Render a Gantt chart as SVG.

Source: Examples/CSharp/SavingOptions/ExSvgOptions.cs, WorkWithSvgOptions.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import SvgOptions
from aspose.tasks.visualization import PresentationFormat, Timescale


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:WorkWithSvgOptions
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
    options = SvgOptions()
    options.presentation_format = PresentationFormat.GANTT_CHART
    options.fit_content = True
    options.timescale = Timescale.THIRDS_OF_MONTHS
    project.save(output_dir / "UseSvgOptions_out.svg", options)
    # ExEnd:WorkWithSvgOptions


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
