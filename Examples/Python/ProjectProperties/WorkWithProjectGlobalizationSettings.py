"""Customize a formula's language-specific unavailable-date literal.

Source: Examples/CSharp/ExProject.cs, WorkWithProjectGlobalizationSettings.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import ExtendedAttributeDefinition, ExtendedAttributeTask, GlobalizationSettings, Project


def run(output_dir: Path):
    # ExStart:WorkWithProjectGlobalizationSettings
    class MyGlobalizationSettings(GlobalizationSettings):
        @property
        def formula_date_na(self):
            return "n.a."

    project = Project()
    definition = ExtendedAttributeDefinition.create_task_definition(ExtendedAttributeTask.NUMBER1, "Number")
    definition.formula = "IIf(ProjDateValue('n.a.')=[Date1];100;200)"
    project.extended_attributes.append(definition)
    task = project.root_task.children.add("Task")
    attribute = definition.create_extended_attribute()
    task.extended_attributes.append(attribute)
    date_definition = ExtendedAttributeDefinition.create_task_definition(ExtendedAttributeTask.DATE1, "Date")
    task.extended_attributes.append(date_definition.create_extended_attribute(datetime.min))
    print(attribute.numeric_value)
    project.globalization_settings = MyGlobalizationSettings()
    print(attribute.numeric_value)
    # ExEnd:WorkWithProjectGlobalizationSettings


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
