"""Create a task link to an external project.

Source: Examples/CSharp/ExTaskLinks.cs, CreateCrossProjectTaskLink.
"""
from pathlib import Path
from aspose.tasks import NullableBool, Project, TaskLinkType, Tsk


def run(output_dir: Path):
    # ExStart:CreateCrossProjectTaskLink
    project = Project()
    summary = project.root_task.children.add("Summary Task")
    # Create a duplicate of the external task in the current project.
    external = summary.children.add("External Task")
    external[Tsk.EXTERNAL_TASK_PROJECT] = "ExternalProject.mpp"
    external[Tsk.EXTERNAL_ID] = 1
    external[Tsk.EXTERNAL_UID] = 2
    external[Tsk.IS_EXTERNAL_TASK] = True
    external[Tsk.IS_MANUAL] = NullableBool(False)
    external[Tsk.IS_SUMMARY] = False

    task = summary.children.add("Task")
    link = project.task_links.add(external, task)
    link.is_cross_project = True
    link.link_type = TaskLinkType.FINISH_TO_START
    link.cross_project_name = r"ExternalProject.mpp\\1"
    # ExEnd:CreateCrossProjectTaskLink


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
