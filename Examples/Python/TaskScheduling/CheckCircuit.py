"""Check the project task tree for cycles.

Source: Examples/CSharp/ExCheckCircuit.cs, CheckCircuit.
"""
from pathlib import Path
from aspose.tasks import Project, TasksException
from aspose.tasks.util import CheckCircuit, TaskUtils


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "ParentChildTasks.mpp")
    try:
        TaskUtils.apply(project.root_task, CheckCircuit(), 0)
    except TasksException as error:
        print(error)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
