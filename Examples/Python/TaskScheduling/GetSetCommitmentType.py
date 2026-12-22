"""Set and read the task's commitment type property.

Source: Examples/CSharp/ExTsk.cs, GetSetCommitmentType.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.COMMITMENT_TYPE] = 2
    print(f"Commitment Type: {task[Tsk.COMMITMENT_TYPE]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
