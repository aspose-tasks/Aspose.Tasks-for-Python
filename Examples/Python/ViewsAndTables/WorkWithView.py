"""Create and configure a Gantt chart view.

Source: Examples/CSharp/ExView.cs, WorkWithView.
"""
from pathlib import Path
from aspose.tasks import GanttChartView, OperationNotSupportedError, Prj, Project
from aspose.tasks.saving import MPPSaveOptions


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:WorkWithView
        project = Project()
        project[Prj.NAME] = "Test View Project"
        view = GanttChartView()
        view.show_in_menu = True
        view.highlight_filter = True
        # Writing these properties is not supported.
        view.filter = None
        view.group = None
        view.table = None
        view.page_info.page_view_settings.first_columns_count = 4
        view.page_info.page_view_settings.print_first_columns_count_on_all_pages = True
        project.views.append(view)
        options = MPPSaveOptions()
        options.write_view_data = True
        project.save(output_dir / "WorkWithView_output.mpp", options)
        print(f"View Uid: {view.uid}")
        print(f"View Screen: {view.screen.name}")
        print(f"View Type: {view.type.name}")
        print(f"Parent Project of the view: {view.parent_project[Prj.NAME]}")
        # ExEnd:WorkWithView
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
