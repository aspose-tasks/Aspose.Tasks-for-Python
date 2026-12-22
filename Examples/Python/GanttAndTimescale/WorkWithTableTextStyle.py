"""Style selected task table cells.

Source: Examples/CSharp/ExTableTextStyle.cs, WorkWithTableTextStyle.
"""
from pathlib import Path
from aspose.tasks import Project, Prj, Field, NullableBool, OperationNotSupportedError
from aspose.tasks.saving import MPPSaveOptions
from aspose.tasks.visualization import TableTextStyle, FontDescriptor, FontStyles


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:WorkWithTableTextStyle
        project = Project(data_dir / "Project2.mpp")
        project[Prj.NEW_TASKS_ARE_MANUAL] = NullableBool(False)
        view = list(project.views)[0]
        for uid, field, size, font_style in ((1, Field.TASK_NAME, 12, FontStyles.BOLD | FontStyles.ITALIC), (2, Field.TASK_DURATION_TEXT, 16, FontStyles.UNDERLINE)):
            style = TableTextStyle(uid)
            style.field = field
            style.font = FontDescriptor("Impact", size, font_style)
            view.table_text_styles.append(style)
        options = MPPSaveOptions()
        options.write_view_data = True
        project.save(output_dir / "WorkWithTableTextStyle_out.mpp", options)
        # ExEnd:WorkWithTableTextStyle
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
