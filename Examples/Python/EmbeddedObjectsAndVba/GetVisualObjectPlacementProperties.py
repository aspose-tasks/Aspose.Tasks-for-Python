"""Read visual placement properties of an OLE object.

Source: Examples/CSharp/ExOleObject.cs, GetVisualObjectPlacementProperties.
"""
from pathlib import Path
from aspose.tasks import Project, OperationNotSupportedError


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    try:
        project = Project(data_dir / "TaskImage2010.mpp")
        ole_object = next(iter(project.ole_objects))
        view = next(view for view in project.views if view.name == "&Gantt Chart")
        placement = next(p for p in view.visual_objects_placements if p.ole_object_id == ole_object.id)
        print(f"BorderLineColor: {placement.border_line_color}")
        print(f"BorderLineThickness: {placement.border_line_thickness}")
        if placement.task_id > 0:
            print(f"Attached to task: {placement.task_id}")
        else:
            print(f"Attached to timescale date: {placement.timescale_date}")
        project.save(output_dir / "ClearedProject.mpp")
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
