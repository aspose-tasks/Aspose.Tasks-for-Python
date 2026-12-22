"""Load a selected Primavera project.

Source: Examples/CSharp/ExLoadOptions.cs, WorkWithLoadOptionsAndPrimaveraOptions.
"""
from pathlib import Path
from aspose.tasks import LoadOptions, PrimaveraReadOptions, Prj, Project, UndefinedConstraintHandlingBehavior


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    options = LoadOptions()
    primavera = PrimaveraReadOptions()
    primavera.project_uid = 3882
    primavera.undefined_constraint_handling_behavior = UndefinedConstraintHandlingBehavior.NONE
    primavera.preserve_uids = True
    options.primavera_read_options = primavera
    project = Project(data_dir / "PrimaveraProject.xml", options)
    print(f"Project Name: {project[Prj.NAME]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
