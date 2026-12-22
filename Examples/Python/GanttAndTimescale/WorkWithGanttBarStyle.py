"""Read task-specific Gantt bar styles.

Source: Examples/CSharp/ExGanttBarStyle.cs, WorkWithGanttBarStyle.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ReadCustomBarStyle
    project = Project(data_dir / "CustomBarStyle.mpp")
    styles = project.default_view.custom_bar_styles
    print(f"Custom bar styles count: {len(styles)}")
    print(f"Style1.ParentStyle Name: {styles[0].parent_style.name}")
    for i, style in enumerate(list(styles)[:3], 1):
        for field in ("left_field", "right_field", "top_field", "bottom_field", "inside_field", "from_", "to", "row"):
            print(f"Style{i}.{field}: {getattr(style, field)}")
        if i == 3:
            for field in ("start_shape", "start_shape_type", "start_shape_color", "end_shape", "end_shape_type", "end_shape_color", "middle_shape", "middle_fill_pattern", "middle_shape_color"):
                print(f"Style{i}.{field}: {getattr(style, field)}")
    # ExEnd:ReadCustomBarStyle


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
