"""Set and read the task's work variance property.

Source: Examples/CSharp/ExTsk.cs, GetSetWorkVariance.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.WORK_VARIANCE] = project.get_duration(1)
    print(f"Work Variance: {task[Tsk.WORK_VARIANCE]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
