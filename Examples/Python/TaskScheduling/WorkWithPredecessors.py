"""Read predecessor links for a task.

Source: Examples/CSharp/ExProject.cs, WorkWithPredecessors.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:WorkWithPredecessors
    project = Project(data_dir / "GetPredecessorSuccessorTasks.mpp")
    task = project.root_task.children.get_by_id(10)
    for link in project.get_predecessors(task):
        print(f"Predecessor {link.pred_task[Tsk.NAME]}")
        print(f"Successor {link.succ_task[Tsk.NAME]}")
    # ExEnd:WorkWithPredecessors


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
