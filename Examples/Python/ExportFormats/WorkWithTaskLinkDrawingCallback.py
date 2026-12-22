"""Color finish-to-finish links red during rendering.

Source: Examples/CSharp/SavingOptions/ExPdfSaveOptions.cs, WorkWithTaskLinkDrawingCallback.
"""
from pathlib import Path
from datetime import timedelta
from aspose.tasks import Prj, Project, TaskLinkType
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import PageSize
from aspose.tasks.types import Color


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:WorkWithTaskLinkDrawingCallback
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "schedule-conflict.mpp")
    options = PdfSaveOptions()
    options.page_size = PageSize.A3
    options.start_date = project[Prj.START_DATE] - timedelta(days=2)
    options.end_date = project[Prj.FINISH_DATE] + timedelta(days=2)
    options.view_settings = project.default_view

    def draw_link(args):
        if args.link.link_type == TaskLinkType.FINISH_TO_FINISH:
            args.color = Color.red

    options.task_link_drawing_callback = draw_link
    project.save(output_dir / "WorkWithTaskLinkDrawingCallback_out.pdf", options)
    # ExEnd:WorkWithTaskLinkDrawingCallback


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
