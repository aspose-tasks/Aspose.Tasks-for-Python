"""Use Boolean values in formulas.

Source: Examples/CSharp/ExExtendedAttributeDefinition.cs, FormulaWithBooleanValues.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import CustomFieldType, ExtendedAttributeDefinition, ExtendedAttributeTask, Project, Prj


def run(output_dir: Path):
    # ExStart:FormulaWithBooleanValues
    project = Project()
    project[Prj.START_DATE] = datetime(2015, 3, 6, 8)
    definition = ExtendedAttributeDefinition.create_task_definition(CustomFieldType.TEXT, ExtendedAttributeTask.TEXT1, "Custom Field")
    project.extended_attributes.append(definition)
    task = project.root_task.children.add("Task")
    attribute = definition.create_extended_attribute()
    task.extended_attributes.append(attribute)
    definition.formula = "[Critical]-[Marked]+4+[Active]-Not [Active]"
    print(f"Formula with boolean values: {attribute.text_value}")
    # ExEnd:FormulaWithBooleanValues


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
