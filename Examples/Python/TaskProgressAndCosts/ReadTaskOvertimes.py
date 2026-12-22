"""Read task overtime and completion properties.

Source: Examples/CSharp/ExTsk.cs, ReadTaskOvertimes.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "TaskOvertimes.mpp")
    for task in project.root_task.children:
        for field in (Tsk.OVERTIME_COST, Tsk.OVERTIME_WORK, Tsk.PERCENT_COMPLETE,
                      Tsk.PERCENT_WORK_COMPLETE, Tsk.PHYSICAL_PERCENT_COMPLETE):
            print(task[field])
        task[Tsk.PERCENT_COMPLETE] = 100
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
