"""Use project fields in a formula.

Source: Examples/CSharp/ExExtendedAttributeDefinition.cs, FormulaWithProjectFields.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import CustomFieldType, ExtendedAttributeDefinition, ExtendedAttributeTask, Project, Prj


def run(output_dir: Path):
    # ExStart:FormulaWithProjectFields
    project = Project()
    project[Prj.START_DATE] = datetime(2015, 3, 6, 8)
    definition = ExtendedAttributeDefinition.create_task_definition(CustomFieldType.TEXT, ExtendedAttributeTask.TEXT1, "Custom")
    project.extended_attributes.append(definition)
    task = project.root_task.children.add("Task")
    attribute = definition.create_extended_attribute()
    task.extended_attributes.append(attribute)
    definition.formula = '"Total tasks: " & [Task Count] & " Total resources: " & [Resource Count]'
    print(f"Check Total tasks: 1 Total resources: 0 - {attribute.text_value == 'Total tasks: 1 Total resources: 0'}")
    # ExEnd:FormulaWithProjectFields


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
