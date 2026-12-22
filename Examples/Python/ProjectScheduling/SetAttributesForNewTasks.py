"""Configure start dates for newly created tasks.

Source: Examples/CSharp/ExProject.cs, SetAttributesForNewTasks.
"""
from pathlib import Path
from aspose.tasks import Project, Prj, TaskStartDateType
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:SetAttributesForNewTasks
    project = Project()
    project[Prj.NEW_TASK_START_DATE] = TaskStartDateType.CURRENT_DATE
    project.save(output_dir / "SetAttributesForNewTasks_out.xml", SaveFileFormat.XML)
    # ExEnd:SetAttributesForNewTasks


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
