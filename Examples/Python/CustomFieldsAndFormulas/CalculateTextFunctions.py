"""Evaluate string conversion and repetition formulas.

Source: Examples/CSharp/ExExtendedAttributeDefinition.cs, CalculateTextFunctions.
"""
from pathlib import Path
from aspose.tasks import CustomFieldType, ExtendedAttributeDefinition, ExtendedAttributeTask, Project


def run(output_dir: Path):
    # ExStart:CalculateTextFunctions
    for formulas in (
        ('StrConv("sTring and sTRINg",3)', 'StrConv("sTring and sTRINg",1)', 'StrConv("sTring and sTRINg",2)'),
        ('String(5, 40)', 'String(5, "A")', 'String(-5, "A")'),
    ):
        project = Project()
        definition = ExtendedAttributeDefinition.create_task_definition(CustomFieldType.TEXT, ExtendedAttributeTask.TEXT1, "Custom Field")
        project.extended_attributes.append(definition)
        task = project.root_task.children.add("Task")
        attribute = definition.create_extended_attribute()
        task.extended_attributes.append(attribute)
        for formula in formulas:
            definition.formula = formula
            print(attribute.text_value)
    # ExEnd:CalculateTextFunctions


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
