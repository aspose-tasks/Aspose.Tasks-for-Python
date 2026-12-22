"""Set the As Soon As Possible task constraint.

Source: Examples/CSharp/ExConstraintType.cs, ExConstraintType0.
"""
from pathlib import Path
from aspose.tasks import ConstraintType, Prj, Project, Tsk
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import Timescale


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:SetConstraintAsSoonAsPossible
    project = Project(data_dir / "Constraints" / "ConstraintAsLateAsPossible.mpp")
    task = project.root_task.children.get_by_id(11)
    task[Tsk.CONSTRAINT_TYPE] = ConstraintType.AS_SOON_AS_POSSIBLE

    options = PdfSaveOptions()
    options.start_date = project[Prj.START_DATE]
    options.timescale = Timescale.THIRDS_OF_MONTHS
    project.save(output_dir / "AsSoonAsPossible_out.pdf", options)
    # ExEnd:SetConstraintAsSoonAsPossible


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
