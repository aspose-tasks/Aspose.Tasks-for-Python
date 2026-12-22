"""Evaluate a trigonometric formula.

Source: Examples/CSharp/ExExtendedAttributeDefinition.cs, CalculateMathExpressions.
"""
from pathlib import Path
from aspose.tasks import CustomFieldType, ExtendedAttributeDefinition, ExtendedAttributeTask, Project


def run(output_dir: Path):
    # ExStart:CalculateMathExpressions
    project = Project()
    definition = ExtendedAttributeDefinition.create_task_definition(CustomFieldType.NUMBER, ExtendedAttributeTask.NUMBER1, "Sine")
    project.extended_attributes.append(definition)
    task = project.root_task.children.add("Task")
    attribute = definition.create_extended_attribute()
    task.extended_attributes.append(attribute)
    definition.formula = "Sin(3.1415926/2)"
    print(f"Sin(pi/2): {attribute.numeric_value}")
    # ExEnd:CalculateMathExpressions


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
