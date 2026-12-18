# Acceptance record | 18 December 2026

**Release status** · Local checks passed. The project opened in Power BI Desktop. After an initial cyclic reference warning, the Model review page populated and its totals matched the independent checks. Repeat refresh and full Desktop acceptance remain open. The browser companion was tested separately.

| Check | Expected | Observed | Result / response |
|---|---|---|---|
| Source reload | Pinned archive hash | curl and urllib downloads matched | Pass |
| Overlap | Same rows with multiplicities | 22,523 shared rows. Original order differed | Pass after order-independent hash counts |
| Comparable periods | 11 months in each year | 920,749 core lines | Pass after excluding December |
| Transaction grain | Single day, market and linkage per eligible invoice | All matched, some multi-time headers | Pass using day |
| SQLite vs Python | All gross, credit and order cells match | 214 combinations agreed exactly | Pass |
| Cohort SQL | 1,181 / 317 / 276 buyers | 552 / 238 / 250 returned | Pass |
| Forecast evaluation | Frozen 2010 fit on 2011 | AUC 0.721 and Brier 0.2096 | Pass, low-score band unstable |
| Clean source replay | Identical release files | Byte-identical data, Power BI files, analysis and preview outputs | Pass |
| Model storage | Microsoft TOM reads and round-trips TMSL via TMDL | 8 tables, 6 relationships each way | Pass |
| Power Query | 8 syntactically valid queries matching CSV contents | All parse, base64 decode matches all seven CSVs and marker present | Pass for syntax and content only |
| Microsoft structural validation | No errors | 62 schema documents plus report theme passed, all linked resources present | Pass |
| Layout | 4 × 13 non-overlapping containers | 52 in bounds, 69 bound fields | Pass |
| Keys and measure references | No dangling relationships or model fields | All unique lookup keys and references found | Static references passed |
| Preview totals and navigation | Four pages with matching KPI rows | See preview-log.txt | Pass |
| Preview filters | UK Nov sales £1,264,300.58, credits £21,970.91 | Both matched after navigation | Pass |
| Preview group selection | One-day non-repeaters 629, lowest score band 20 | Both matched, reset restored 1,774 | Pass |
| Preview empty combinations | Empty group returns blanks | 77 market/month pairs per trading page and 21 market/depth pairs per cohort page rendered. One empty pair per cohort page | Pass |
| Visual review | No clipped default panels or obscured marks | Reviewed all four renders. Active hover text initially faint and negative labels crowded | Pass after hover, label, axis and header adjustments |
| Palette | Key text at least 4.5:1 | Lowest simulated key ratio 5.11:1 | Pass for tested pairs |
| Native load and refresh | Open Loom.pbip and load the eight partitions | Initial load reported a cyclic reference. A later Desktop view showed populated cohort visuals | Repeat refresh pending |
| Native results | Compare measures.csv, expected.csv and cohort_check.csv | Model review showed 1,774 buyers, 1,040 repeaters, 60.04% predicted, 58.62% actual and −1.42 pp | Page 4 totals match. Other pages pending |
| Native interactions | Test blank December, UK November, multi-select, navigation, slicer eraser, synchronized depth, hover, chart selection | Configurations checked, native events unavailable | Pending |
| Native presentation and performance | Check card fit, legend, dropdown, reading order, tooltips, zoom, keyboard access and Performance Analyzer | HTML visual review only | Pending |
| Drill-through, bookmarks, custom tooltip pages, dynamic titles | Outside chosen scope | Native tabs, slicers, static scopes, standard hover and visible detail tables used | Omitted by design |

## Re-run validation

Use Python 3.12 from repository root. Download [Microsoft json-schemas](https://github.com/microsoft/json-schemas/tree/9466033818aa238128c918ea1082d5421a2d92d8) and the [2.160 theme schema](https://raw.githubusercontent.com/microsoft/powerbi-desktop-samples/main/Report%20Theme%20JSON%20Schema/reportThemeSchema-2.160.json). Pass the extracted repository root and schema file as two arguments to tests/validate.py. Paths must be accessible locally. The script maps the published schema URIs to local files. It checks structure, bindings, inputs and positions. It does not interpret visual-specific formatting objects or execute DAX.

```sh
python tests/validate.py ../json-schemas-main ../themeSchema.json
npm install --no-save @microsoft/powerquery-parser@6.1.0
node tests/parse.cjs
```

The optional TOM check uses .NET 8 and Microsoft.AnalysisServices 19.120.4. The C# source is in tests/tom. From the repository root run the following with the .NET SDK installed. Use a fresh output directory for the TMDL conversion.

```sh
dotnet run --project tests/tom -- powerbi/Loom.SemanticModel/model.bim raw/roundtrip
```

See [PBIP](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview), [PBIR](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-report), [semantic model format](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-dataset) and [theme version mapping](https://github.com/microsoft/powerbi-desktop-samples/blob/main/Report%20Theme%20JSON%20Schema/README.md). Local review used the Microsoft schemas and TOM directly. No native Desktop automation endpoint was available. The project is supplied in supported source formats with no local cache.
