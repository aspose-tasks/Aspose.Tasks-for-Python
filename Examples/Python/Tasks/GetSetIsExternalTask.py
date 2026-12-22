"""Set and read the task's is external task property.

Source: Examples/CSharp/ExTsk.cs, GetSetIsExternalTask.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.IS_EXTERNAL_TASK] = True
    print(f"Is External Task: {task[Tsk.IS_EXTERNAL_TASK]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
