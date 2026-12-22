# Aspose.Tasks for Python examples

These examples target Aspose.Tasks for Python via .NET 26.12.0 and compatible later versions.

- `Python/<topic>/<example>.py`: independent Python translations organized by functional topic. The original C# source reference is recorded in each script.
- `Data/`: read-only sample project files used by the examples.
- `Output/<topic>/<example>/`: generated files.
- `Lic/`: optional local license; ignored by Git.

Install Aspose.Tasks and run the examples from the repository root:

```shell
python -m pip install "aspose-tasks>=26.12.0"
python Examples/run_examples.py
```

Run an example individually:

```shell
python -X utf8 Examples/Python/Tasks/CreateNewTask.py
```

The runner applies `ASPOSE_TASKS_LICENSE` or discovers a local `*.lic` file in `Examples/Lic/`. If none exists, it runs in evaluation mode. The runner executes the existing examples sequentially and reports failures. Generated files are isolated from the input data.

The runner writes UTF-8 output on every platform. Use `-X utf8` when running individual examples that print non-ASCII text. `UseCustomFontFolders.py` discovers existing standard font directories on Windows, Linux and macOS; set `ASPOSE_TASKS_FONT_DIR` to use a specific directory instead. Suitable fonts must be installed.

The Python API uses `task[Tsk.NAME]`, `project[Prj.START_DATE]`, and the corresponding `Rsc` and `Asn` indexers, standard Python dates, paths and collections. No CLR import or translation runtime is required.

## Example topics

| Topic | Examples | Description |
|---|---:|---|
| [GettingStarted](Python/GettingStarted/) | 7 | Project creation, licensing, application and version information. |
| [ProjectFiles](Python/ProjectFiles/) | 42 | Load, save, copy and protect project files; streams, templates and formats. |
| [ProjectProperties](Python/ProjectProperties/) | 37 | Project metadata, default settings, currency and formats. |
| [ProjectScheduling](Python/ProjectScheduling/) | 35 | Project calculation, rescheduling, default scheduling settings and resource leveling. |
| [Tasks](Python/Tasks/) | 37 | Create, remove, move and organize tasks; general task properties. |
| [TaskScheduling](Python/TaskScheduling/) | 51 | Task durations, constraints, dates, links and slack. |
| [TaskProgressAndCosts](Python/TaskProgressAndCosts/) | 29 | Progress, actual and remaining work, costs and variances. |
| [RecurringAndSplitTasks](Python/RecurringAndSplitTasks/) | 20 | Recurring tasks and split parts. |
| [Resources](Python/Resources/) | 48 | Resource creation, deletion, availability and properties. |
| [ResourceWorkAndCosts](Python/ResourceWorkAndCosts/) | 27 | Rates, work, costs and resource timephased data. |
| [Assignments](Python/Assignments/) | 53 | Resource assignments and assignment/task timephased data. |
| [Calendars](Python/Calendars/) | 56 | Working calendars, exceptions, weeks and working time. |
| [BaselinesAndEarnedValue](Python/BaselinesAndEarnedValue/) | 17 | Project, task and resource baselines; earned value. |
| [CustomFieldsAndFormulas](Python/CustomFieldsAndFormulas/) | 40 | Extended attributes, custom fields, formulas and graphical indicators. |
| [OutlineAndWbs](Python/OutlineAndWbs/) | 23 | Outline codes, masks, values and work breakdown structure. |
| [FiltersAndGroups](Python/FiltersAndGroups/) | 16 | Filters, groups and criteria. |
| [ViewsAndTables](Python/ViewsAndTables/) | 36 | Views, tables, columns and usage views. |
| [GanttAndTimescale](Python/GanttAndTimescale/) | 38 | Gantt chart styling, timescale tiers and progress lines. |
| [RenderingAndPageLayout](Python/RenderingAndPageLayout/) | 26 | Page settings, legends, headers, footers, pagination and reports. |
| [ExportFormats](Python/ExportFormats/) | 46 | PDF, HTML, images, CSV, spreadsheet, SVG, XPS and XAML exports. |
| [Primavera](Python/Primavera/) | 18 | Primavera XML/XER and database integration. |
| [ProjectServerAndDatabases](Python/ProjectServerAndDatabases/) | 11 | Project Server, Project Online, MPD and MSP databases. |
| [EmbeddedObjectsAndVba](Python/EmbeddedObjectsAndVba/) | 22 | OLE objects, VBA modules, attributes and references. |
| [RiskAnalysis](Python/RiskAnalysis/) | 7 | Risk patterns, settings, analysis and statistics. |
| [UtilitiesAndExceptions](Python/UtilitiesAndExceptions/) | 23 | Conditions, utility algorithms and exception handling. |
| **Total** | **765** | |

## Licensing and support

Some examples require a valid license or access to external services. See the [licensing documentation](https://docs.aspose.com/tasks/python-net/licensing/) and [support forum](https://forum.aspose.com/c/tasks).
