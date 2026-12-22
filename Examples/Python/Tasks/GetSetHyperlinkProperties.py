"""Set and read task hyperlink properties.

Source: Examples/CSharp/ExTsk.cs, GetSetHyperlinkProperties.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.HYPERLINK] = "Click here to visit our site"
    task[Tsk.HYPERLINK_ADDRESS] = "https://products.aspose.com"
    task[Tsk.HYPERLINK_SUB_ADDRESS] = "/total/net"
    print(f"Hyperlink: {task[Tsk.HYPERLINK]}")
    print(f"Hyperlink Address: {task[Tsk.HYPERLINK_ADDRESS]}")
    print(f"Hyperlink Sub Address: {task[Tsk.HYPERLINK_SUB_ADDRESS]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
