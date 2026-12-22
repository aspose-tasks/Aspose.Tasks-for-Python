"""Set and read the task's is summary property.

Source: Examples/CSharp/ExTsk.cs, GetSetIsSummary.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.IS_SUMMARY] = True
    print(f"Is Summary: {task[Tsk.IS_SUMMARY]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
