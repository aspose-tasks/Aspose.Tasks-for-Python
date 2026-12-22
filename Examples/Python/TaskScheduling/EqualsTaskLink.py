"""Compare two task links.

Source: Examples/CSharp/ExTaskLinks.cs, EqualsTaskLink.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "GetPredecessorSuccessorTasks.mpp")
    link1, link2 = project.task_links[0], project.task_links[1]
    print(f"Link 1 Pred: {link1.pred_task}", end="")
    print(f"Link 1 Succ: {link1.succ_task}", end="")
    print(f"Link 2 Pred: {link2.pred_task}", end="")
    print(f"Link 2 Succ: {link2.succ_task}", end="")
    print(f"Are task links equal: {link1 == link2}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
