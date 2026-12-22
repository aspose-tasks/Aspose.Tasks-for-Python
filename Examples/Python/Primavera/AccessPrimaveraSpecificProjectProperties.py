"""Read Primavera scheduling options.

Source: Examples/CSharp/ExPrimaveraRead.cs, AccessPrimaveraSpecificProjectProperties.
"""
from pathlib import Path
from aspose.tasks import PrimaveraCriticalActivitiesDefiningMethod, PrimaveraReadOptions, Project


def run(output_dir: Path):
    # ExStart:AccessPrimaveraSpecificProjectProperties
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    options = PrimaveraReadOptions()
    options.project_uid = 4861
    project = Project(data_dir / "ScheduleOptions.xer", options)
    properties = project.primavera_properties
    if properties is not None:
        print("Project's schedule options:")
        print(f"Relationship Lag Calendar: {properties.relationship_lag_calendar}")
        print(f"Make Open Ended Activities Critical: {properties.make_open_ended_activities_critical}")
        print(f"Ignore Other Project Relationships: {properties.ignore_other_project_relationships}")
        print(f"Use Expected Finish Dates: {properties.use_expected_finish_dates}")
        print(f"How critical activities are defined: {properties.critical_activities_defining_method}")
        if properties.critical_activities_defining_method == PrimaveraCriticalActivitiesDefiningMethod.TOTAL_FLOAT:
            print(f"Total Float threshold for critical activities: {properties.critical_total_float_limit}")
    # ExEnd:AccessPrimaveraSpecificProjectProperties


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
