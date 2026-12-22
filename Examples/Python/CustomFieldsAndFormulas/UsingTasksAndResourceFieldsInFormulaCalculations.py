"""Use task fields in a custom formula.

Source: Examples/CSharp/ExExtendedAttributeDefinition.cs, UsingTasksAndResourceFieldsInFormulaCalculations.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import CustomFieldType, ExtendedAttributeDefinition, ExtendedAttributeTask, Project, OperationNotSupportedError, Prj, Tsk
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:UsingTasksAndResourceFieldsInFormulaCalculations
        project = Project(data_dir / "Blank2010.mpp")
        project[Prj.START_DATE] = datetime(2015, 3, 6, 8)
        task = project.root_task.children.add("Task")
        definition = ExtendedAttributeDefinition.create_task_definition(CustomFieldType.TEXT, ExtendedAttributeTask.TEXT5, "My Ext Attr")
        project.extended_attributes.append(definition)
        task.extended_attributes.append(definition.create_extended_attribute())
        resource = project.resources.add("Rsc")
        project.resource_assignments.add(task, resource)
        definition.alias = "Days from finish to deadline"
        definition.formula = "[Deadline] - [Finish]"
        task[Tsk.DEADLINE] = datetime(2015, 3, 20, 17)
        project.save(output_dir / "UsingTasksAndResourceFields_out.mpp", SaveFileFormat.MPP)
        # ExEnd:UsingTasksAndResourceFieldsInFormulaCalculations
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
