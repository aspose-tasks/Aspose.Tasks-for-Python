"""Read predecessors, successors and lag values.

Source: Examples/CSharp/ExTaskLinks.cs, WorkWithTaskLinks.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:WorkWithTaskLinks
    project = Project(data_dir / "GetPredecessorSuccessorTasks.mpp")
    for task_link in project.task_links:
        print(f"Predecessor: {task_link.pred_task[Tsk.NAME]}")
        print(f"Successor: {task_link.succ_task[Tsk.NAME]}")
        print(f"Lag Format: {task_link.lag_format}")
        print(f"Link Lag: {task_link.link_lag}\n")
    # ExEnd:WorkWithTaskLinks


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
