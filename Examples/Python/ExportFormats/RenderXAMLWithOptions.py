"""Render a project as XAML without a legend.

Source: Examples/CSharp/ExXamlOptions.cs, RenderXAMLWithOptions.
"""
from pathlib import Path
from aspose.tasks import Project, OperationNotSupportedError
from aspose.tasks.saving import LegendDrawingOptions, XamlOptions
from aspose.tasks.visualization import Timescale


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    try:
        project = Project(data_dir / "Project2.mpp")
        options = XamlOptions()
        options.fit_content = True
        options.legend_drawing_options = LegendDrawingOptions.NO_LEGEND
        options.timescale = Timescale.THIRDS_OF_MONTHS
        project.save(output_dir / "RenderXAMLWithOptions_out.xaml", options)
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
