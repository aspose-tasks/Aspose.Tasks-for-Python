"""Render all concrete predefined page sizes.

Source: Examples/CSharp/SavingOptions/ExSaveOptions.cs, RenderProjectToPredefinedPageSizes.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import PageSize, PresentationFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:RenderProjectToPredefinedPageSizes
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "Project2.mpp")
    for page_size in PageSize:
        # DEFINED_IN_VIEW is not a concrete size; the source view has ID 0.
        if page_size == PageSize.DEFINED_IN_VIEW:
            continue
        options = PdfSaveOptions()
        options.presentation_format = PresentationFormat.GANTT_CHART
        options.fit_content = True
        options.page_size = page_size
        project.save(output_dir / f"PredefinedPageSizes_GanttChart_{page_size.name}_out.pdf", options)
    # ExEnd:RenderProjectToPredefinedPageSizes


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
