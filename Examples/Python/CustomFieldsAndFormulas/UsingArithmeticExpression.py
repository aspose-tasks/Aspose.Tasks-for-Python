"""Evaluate an arithmetic expression.

Source: Examples/CSharp/ExExtendedAttributeDefinition.cs, UsingArithmeticExpression.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import CustomFieldType, ExtendedAttributeDefinition, ExtendedAttributeTask, Project, Prj


def run(output_dir: Path):
    # ExStart:UsingArithmeticExpression
    project = Project()
    project[Prj.START_DATE] = datetime(2015, 3, 6, 8)
    definition = ExtendedAttributeDefinition.create_task_definition(CustomFieldType.NUMBER, ExtendedAttributeTask.NUMBER1, "Custom")
    project.extended_attributes.append(definition)
    task = project.root_task.children.add("Task")
    attribute = definition.create_extended_attribute()
    task.extended_attributes.append(attribute)
    definition.alias = "Arithmetic Expression"
    definition.formula = "(1+3*(2+ -5)+8/2)^3"
    print(attribute.numeric_value)
    # ExEnd:UsingArithmeticExpression


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
