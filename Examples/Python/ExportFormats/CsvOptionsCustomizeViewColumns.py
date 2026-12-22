"""Customize the columns exported to CSV.

Source: Examples/CSharp/ExCsvOptions.cs, CsvOptionsCustomizeViewColumns.
"""
from pathlib import Path
from aspose.tasks import Project, OperationNotSupportedError
from aspose.tasks.saving import CsvOptions, CsvTextDelimiter
from aspose.tasks.util import FieldHelper
from aspose.tasks.visualization import GanttChartColumn, ProjectView


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    try:
        project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
        options = CsvOptions()
        options.text_delimiter = CsvTextDelimiter.TAB
        view = project.default_view
        options.view = ProjectView.get_default_gantt_chart_view()
        options.view.columns.clear()
        for field in view.table.table_fields:
            title = field.title or FieldHelper.get_default_field_title(field.field)
            options.view.columns.append(GanttChartColumn(title, 10, field.field))
        project.save(output_dir / "CustomizeViewForCsvOptions_out.csv", options)
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
