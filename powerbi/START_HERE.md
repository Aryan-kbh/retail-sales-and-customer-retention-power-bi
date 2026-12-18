# Open Loom

1. Extract the entire repository ZIP to a short local folder on Windows, such as C:\BI\Loom. Keep the report and semantic model folders beside **Loom.pbip**. Use current standard Power BI Desktop, targeting November 2026 (2.160) or newer. An exact minimum build has not been tested.
2. In the powerbi folder, open **Loom.pbip** in Desktop. Choose **Home > Refresh** to populate the local import model. Allow the initial load to finish. The eight Power Query expressions include the data and require no paths, credentials, Python, gateway or service. Refresh replays the packaged snapshot. It does not retrieve new sales. The source rebuild is in the repository.
3. Start on Trading with all filters clear. Expect **£8,590,689.43**, **+2.19%**, **17,407** and **£510.01**. Select UK and Nov to check **£1,264,300.58** net. Use slicer erasers to clear. In Desktop edit mode use Ctrl+click for the page navigator, or use page tabs. Full-sample notes stay fixed.
4. The HTML companion opens locally in a browser and works independently. Its PNG and PDF views are mockups. They are not captures from Power BI.

## Evidence

Local checks passed for the PBIP file structure, PBIR schemas, theme schema, M syntax, Microsoft Tabular Object Model round trip, relationships, fields, embedded values and page geometry. Python and SQLite agree. The HTML companion passed interaction checks. The Desktop Model review totals matched the expected values. An initial refresh showed a cyclic reference warning. A repeat refresh and the remaining native page and interaction checks are pending. See the repository test record for details.

## Source and rights

Adapted, filtered and aggregated from D. Chen (2012), [Online Retail II](https://doi.org/10.24432/C5CG6D), UCI, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The fictional brand Loom has no connection to the provider. Microsoft's CY23SU04 base theme is included under the accompanying MIT notice. Do not treat aggregate cells with few buyers as reliable targeting rules.
