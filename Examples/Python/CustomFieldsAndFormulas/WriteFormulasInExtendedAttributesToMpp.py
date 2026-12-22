"""Save formulas and aliases in MPP.

Source: Examples/CSharp/ExExtendedAttributeDefinition.cs, WriteFormulasInExtendedAttributesToMpp.
"""
from pathlib import Path
from decimal import Decimal

from aspose.tasks import CustomFieldType, ExtendedAttributeDefinition, ExtendedAttributeTask, Project, NullableBool, OperationNotSupportedError, Prj, Tsk
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:WriteFormulasInExtendedAttributesToMpp
        project = Project(data_dir / "Project1.mpp")
        project[Prj.NEW_TASKS_ARE_MANUAL] = NullableBool(False)
        definition = ExtendedAttributeDefinition.create_task_definition(CustomFieldType.TEXT, ExtendedAttributeTask.TEXT1, "Custom")
        definition.alias = "Double Costs"
        definition.formula = "[Cost]*2"
        project.extended_attributes.append(definition)
        task = project.root_task.children.add("Task")
        task[Tsk.COST] = Decimal("100")
        project.save(output_dir / "WriteFormulasInExtendedAttributesToMPP_out.mpp", SaveFileFormat.MPP)
        # ExEnd:WriteFormulasInExtendedAttributesToMpp
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
