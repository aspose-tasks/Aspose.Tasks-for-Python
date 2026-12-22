"""Align cells in Gantt and resource sheet views.

Source: Examples/CSharp/ExViewColumn.cs, AlignCellContents.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import Timescale, ProjectView, HorizontalStringAlignment, PresentationFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:AlignCellContents
    project = Project(data_dir / "Project2.mpp")
    options = PdfSaveOptions()
    options.timescale = Timescale.MONTHS
    for name, factory in (("GanttChart", ProjectView.get_default_gantt_chart_view), ("ResourceSheet", ProjectView.get_default_resource_sheet_view)):
        if name == "ResourceSheet":
            options.presentation_format = PresentationFormat.RESOURCE_SHEET
        options.view = factory()
        for i, alignment in ((2, HorizontalStringAlignment.CENTER), (3, HorizontalStringAlignment.FAR), (4, HorizontalStringAlignment.FAR)):
            options.view.columns[i].string_alignment = alignment
        project.save(output_dir / f"AlignCellContents_{name}_out.pdf", options)
    # ExEnd:AlignCellContents


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
