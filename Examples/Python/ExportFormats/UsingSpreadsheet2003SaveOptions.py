"""Add custom task, resource and assignment spreadsheet columns.

Source: Examples/CSharp/SavingOptions/ExSpreadsheet2003SaveOptions.cs, UsingSpreadsheet2003SaveOptions.
"""
from pathlib import Path
from aspose.tasks import Asn, Project, Rsc, Tsk
from aspose.tasks.saving import Spreadsheet2003SaveOptions
from aspose.tasks.visualization import AssignmentViewColumn, GanttChartColumn, ResourceViewColumn


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:UsingSpreadsheet2003SaveOptions
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "CreateProject2.mpp")
    options = Spreadsheet2003SaveOptions()
    options.view.columns.append(GanttChartColumn("WBS", 100, lambda task: task[Tsk.WBS]))
    options.resource_view.columns.append(ResourceViewColumn("Cost center", 100, lambda resource: resource[Rsc.COST_CENTER]))
    options.assignment_view.columns.append(AssignmentViewColumn("Notes", 200, lambda assignment: assignment[Asn.NOTES_TEXT]))
    project.save(output_dir / "UsingSpreadsheet2003SaveOptions_out.xml", options)
    # ExEnd:UsingSpreadsheet2003SaveOptions


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
