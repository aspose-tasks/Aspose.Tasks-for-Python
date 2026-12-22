"""Set and read the project's update manually scheduled tasks when editing links property.

Source: Examples/CSharp/ExPrj.cs, GetSetUpdateManuallyScheduledTasksWhenEditingLinks.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.UPDATE_MANUALLY_SCHEDULED_TASKS_WHEN_EDITING_LINKS] = True
    print(f"Update Manually Scheduled Tasks When Editing Links: {project[Prj.UPDATE_MANUALLY_SCHEDULED_TASKS_WHEN_EDITING_LINKS]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
