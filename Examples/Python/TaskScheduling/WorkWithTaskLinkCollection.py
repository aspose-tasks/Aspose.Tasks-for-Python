"""Create, edit and remove task links.

Source: Examples/CSharp/ExTaskLinkCollection.cs, WorkWithTaskLinkCollection.
"""
from pathlib import Path
from aspose.tasks import Prj, Project, TaskLinkType, TimeUnitType, Tsk


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:WorkWithTaskLinkCollection
    project = Project(data_dir / "SampleProject.mpp")
    task1, task2, task3, task4, task5 = (
        project.root_task.children.get_by_id(index) for index in range(1, 6)
    )
    links = project.task_links
    links.add(task1, task2)
    links.add(task2, task3, TaskLinkType.FINISH_TO_START)
    links.add(task3, task4, TaskLinkType.FINISH_TO_START)
    links.add(task4, task5, TaskLinkType.FINISH_TO_START, project.get_duration(1, TimeUnitType.DAY))
    links.add(task2, task5, TaskLinkType.FINISH_TO_START, project.get_duration(2, TimeUnitType.DAY))
    print(f"Print task links of {links.parent_project[Prj.NAME]} project.")
    print(f"Task links count: {len(links)}")
    for link in links:
        print(f"From ID = {link.pred_task[Tsk.ID]} => To ID = {link.succ_task[Tsk.ID]}\n")
    links[0].lag_format = TimeUnitType.HOUR
    for link in list(links):
        links.remove(link)
    # ExEnd:WorkWithTaskLinkCollection


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
