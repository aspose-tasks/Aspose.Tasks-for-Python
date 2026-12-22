"""Set and read the task's commitment start property.

Source: Examples/CSharp/ExTsk.cs, GetSetCommitmentStart.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.COMMITMENT_START] = datetime(2020, 4, 10, 8, 0, 0)
    print(f"Commitment Start: {task[Tsk.COMMITMENT_START]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
