"""Compare solid and gradient Gantt bars in XAML.

Source: Examples/CSharp/SavingOptions/ExSaveOptions.cs, ChangeGanttBarsColorGradient.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import XamlOptions


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:ChangeGanttBarsColorGradient
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "Project2.mpp")
    options = XamlOptions()
    options.use_gradient_brush = False
    project.save(output_dir / "ChangeGanttBarsColorGradient_Solid_out.xaml", options)
    options.use_gradient_brush = True
    project.save(output_dir / "ChangeGanttBarsColorGradient_Gradient_out.xaml", options)
    # ExEnd:ChangeGanttBarsColorGradient


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
