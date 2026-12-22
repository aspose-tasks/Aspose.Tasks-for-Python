"""Set baselines for selected tasks.

Source: Examples/CSharp/ExProject.cs, CreateTaskBaselineForTasks.
"""
from pathlib import Path
from aspose.tasks import BaselineType, Project


def run(output_dir: Path):
    # ExStart:CreateTaskBaselineForTasks
    project = Project()
    task = project.root_task.children.add("Task")
    task2 = project.root_task.children.add("Task2")
    project.set_baseline(BaselineType.BASELINE, [task, task2])
    # ExEnd:CreateTaskBaselineForTasks


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
