"""Save tasks with actual dates near the evaluation date limit.

Source: Examples/CSharp/ExTsk.cs, EvaluationDateTimeLimitations.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import Project, Tsk
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    project = Project()
    for name in ("Task1", "Task2"):
        task = project.root_task.children.add(name)
        task[Tsk.ACTUAL_START] = datetime(2000, 2, 10, 8)
        task[Tsk.ACTUAL_FINISH] = datetime(2000, 2, 10, 17)
    project.save(output_dir / "EvaluationDateTimeLimitations_out.xml", SaveFileFormat.XML)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
