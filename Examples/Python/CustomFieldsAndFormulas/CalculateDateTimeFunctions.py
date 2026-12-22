"""Use MS Project date and time formulas.

Source: Examples/CSharp/ExExtendedAttribute.cs, CalculateDateTimeFunctions.
"""
from pathlib import Path
from aspose.tasks import CustomFieldType, ExtendedAttributeDefinition, ExtendedAttributeTask, Project


def run(output_dir: Path):
    # ExStart:CalculateDateTimeFunctions
    project = Project()
    task = project.root_task.children.add("Task")
    def create(field, alias):
        definition = ExtendedAttributeDefinition.create_task_definition(field, alias)
        project.extended_attributes.append(definition)
        attribute = definition.create_extended_attribute()
        task.extended_attributes.append(attribute)
        return definition, attribute

    number, number_attribute = create(ExtendedAttributeTask.NUMBER1, None)
    for formula in ('ProjDateDiff("03/23/2015","03/18/2015")', 'ProjDateDiff("03/23/2015","03/25/2015")'):
        number.formula = formula
        print(number_attribute.numeric_value)
    date, date_attribute = create(ExtendedAttributeTask.DATE1, None)
    duration, duration_attribute = create(ExtendedAttributeTask.DURATION4, "Custom duration field")
    text, text_attribute = create(ExtendedAttributeTask.TEXT5, "Custom text field")
    date.formula = 'ProjDateSub("3/19/2015", "1d")'
    print(date_attribute.date_value)
    duration.formula = "ProjDurConv([Duration], pjHours)"
    print(duration_attribute.duration_value)
    text.formula = "ProjDurConv([Duration], pjWeeks)"
    print(text_attribute.text_value)
    number.formula = 'Second("4/21/2015 2:53:41 AM")'
    print(number_attribute.numeric_value)
    for first_day in (1, 2, 3):
        number.formula = f'Weekday("24/3/2015", {first_day})'
        print(number_attribute.numeric_value)
    # ExEnd:CalculateDateTimeFunctions


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
