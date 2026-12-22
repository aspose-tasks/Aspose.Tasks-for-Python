"""Read task successors.

Source: Examples/CSharp/ExTask.cs, GetTaskSuccessors.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    pred = project.root_task.children.add("Predecessor")
    succ = project.root_task.children.add("Successor")
    project.task_links.add(pred, succ)
    for task in pred.successors:
        print(f"{task[Tsk.ID]} {task[Tsk.NAME]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
