"""Set an as-late-as-possible constraint and render the project.

Source: Examples/CSharp/ExTsk.cs, GetSetTaskConstraint.
"""
from pathlib import Path
from datetime import date
from aspose.tasks import ConstraintType, Prj, Project, Tsk
from aspose.tasks.util import ChildTasksCollector, TaskUtils
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import Timescale


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "Constraints/ConstraintAsLateAsPossible.mpp")
    task = project.root_task.children.get_by_id(11)
    task[Tsk.CONSTRAINT_TYPE] = ConstraintType.AS_LATE_AS_POSSIBLE
    collector = ChildTasksCollector()
    TaskUtils.apply(project.root_task, collector, 0)
    for task in collector.tasks:
        print(task[Tsk.CONSTRAINT_TYPE])
        value = task[Tsk.CONSTRAINT_DATE].date()
        print("NA" if value == date(2000, 1, 1) else value)
    options = PdfSaveOptions()
    options.start_date = project[Prj.START_DATE]
    options.timescale = Timescale.THIRDS_OF_MONTHS
    project.save(output_dir / "SetConstraintAsLateAsPossible_out.pdf", options)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
