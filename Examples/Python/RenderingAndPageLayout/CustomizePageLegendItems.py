"""Customize task bar legend items.

Source: Examples/CSharp/ExPageLegend.cs, CustomizePageLegendItems.
"""
from pathlib import Path
from aspose.tasks import Project, OperationNotSupportedError, Prj
from aspose.tasks.saving import PdfSaveOptions, LegendDrawingOptions
from aspose.tasks.visualization import BarItemType, PageLegendItem, PageSize


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:CustomizePageLegendItems
        project = Project(data_dir / "Blank2010.mpp")
        options = PdfSaveOptions()
        options.start_date = project[Prj.START_DATE]
        options.end_date = project[Prj.FINISH_DATE]
        options.page_size = PageSize.A4
        options.legend_drawing_options = LegendDrawingOptions.ON_EVERY_PAGE
        options.view_settings = project.views.get_by_name("&Gantt Chart")
        options.legend_items = [
            PageLegendItem(BarItemType.TASK, "Task"),
            PageLegendItem(BarItemType.EXTERNAL_MILESTONE, "External Milestone"),
            PageLegendItem(BarItemType.SUMMARY_ROLLUP, "Summary Rollup"),
            PageLegendItem(BarItemType.INACTIVE_TASK, "Inactive Task"),
            PageLegendItem(BarItemType.MANUAL_SUMMARY, "Manual Summary"),
        ]
        project.save(output_dir / "CustomizePageLegendItems_out.pdf", options)
        # ExEnd:CustomizePageLegendItems
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
