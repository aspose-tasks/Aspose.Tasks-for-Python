"""Set and read the task's is null property.

Source: Examples/CSharp/ExTsk.cs, GetSetIsNull.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.IS_NULL] = True
    print(f"Is Null: {task[Tsk.IS_NULL]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
