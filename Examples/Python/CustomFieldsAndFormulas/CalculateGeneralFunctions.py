"""Evaluate Choose, IsNumeric and Switch formulas.

Source: Examples/CSharp/ExExtendedAttributeDefinition.cs, CalculateGeneralFunctions.
"""
from pathlib import Path
from aspose.tasks import CustomFieldType, ExtendedAttributeDefinition, ExtendedAttributeTask, Project


def run(output_dir: Path):
    # ExStart:CalculateGeneralFunctions
    # Each group of formulas uses a fresh project, like the source helpers.
    for formulas in (
        ('Choose(3, "This is a", "right", "choice")',),
        ("IsNumeric('AAA')", "IsNUmeric(1)", "IsNumeric(1<0)", 'IsNumeric("1.1")', 'IsNumeric(Choose((2 + Sgn(2^-3)), 123, "one two three"))'),
        ('Switch( 0 < 1, "0 is lesser than 1", 0 > 1, "0 is greater than 1")',),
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
    # ExEnd:CalculateGeneralFunctions


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
