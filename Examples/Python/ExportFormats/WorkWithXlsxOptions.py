"""Export task, resource and assignment columns to XLSX.

Source: Examples/CSharp/ExXlsxOptions.cs, WorkWithXlsxOptions.
"""
from pathlib import Path
from aspose.tasks import Project, OperationNotSupportedError
from aspose.tasks import Asn, Rsc, Tsk
from aspose.tasks.saving import XlsxOptions
from aspose.tasks.visualization import AssignmentViewColumn, GanttChartColumn, ResourceViewColumn


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    try:
        project = Project(data_dir / "CreateProject2.mpp")
        options = XlsxOptions()
        options.view.columns.append(GanttChartColumn("WBS", 100, lambda task: task[Tsk.WBS]))
        options.resource_view.columns.append(ResourceViewColumn("Cost center", 100, lambda resource: resource[Rsc.COST_CENTER]))
        options.assignment_view.columns.append(AssignmentViewColumn("Notes", 200, lambda assignment: assignment[Asn.NOTES_TEXT]))
        options.encoding = "utf-16"
        project.save(output_dir / "UsingXlsxOptions_out.xlsx", options)
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
