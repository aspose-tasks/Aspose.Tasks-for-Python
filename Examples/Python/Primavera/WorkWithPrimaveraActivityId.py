"""Preserve a custom Primavera activity ID during export.

Source: Examples/CSharp/SavingOptions/ExPrimaveraSaveOptions.cs, WorkWithPrimaveraActivityId.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk
from aspose.tasks.saving import PrimaveraSaveOptions


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:WorkWithPrimaveraActivityId
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "test.xer")
    task = project.root_task.children.get_by_id(1)
    print(f"Task activity_id: {task[Tsk.ACTIVITY_ID]}")
    task[Tsk.ACTIVITY_ID] = "CUSTOM_ACTIVITY_ID"
    options = PrimaveraSaveOptions()
    options.renumber_activity_ids = False
    project.save(output_dir / "WorkWithPrimaveraActivityId_out.xer", options)
    # ExEnd:WorkWithPrimaveraActivityId


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
