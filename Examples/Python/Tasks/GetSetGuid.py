"""Set and read the task's guid property.

Source: Examples/CSharp/ExTsk.cs, GetSetGuid.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.GUID] = "60648d59-9c2b-4dc6-bfdb-bfd38f331d61"
    print(f"Guid: {task[Tsk.GUID]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
