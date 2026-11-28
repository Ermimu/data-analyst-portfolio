# Project 2: Retail Sales Dashboard (Power BI)

**One-sentence summary:** A one-page dashboard that helps a retail manager track revenue, profit, customers and channel performance.

## Files
- `sales_data.csv`: simulated sales data (one row per order line, from Project 1)
- `dax_measures.txt`: all DAX measures, ready to copy into Power BI
- This README: dashboard layout and the story to tell

## Build steps (about 3-4 hours)
1. Power BI Desktop > Get Data > Text/CSV > `sales_data.csv`. Set `order_date` to Date type.
2. Create the Calendar table and relationship (see top of `dax_measures.txt`).
3. Create all measures from `dax_measures.txt`.
4. Build the page below. Use 2-3 colors only.
5. Take a screenshot (File > Export > PDF too) and save it in this folder as `dashboard.png`.

## Page layout
| Area | Visual | Fields |
|---|---|---|
| Top row | 4 KPI cards | Revenue, Profit, Profit Margin %, Orders |
| Left middle | Line chart | Calendar month vs Revenue |
| Right middle | Bar chart | Category vs Revenue (color = Profit Margin %) |
| Bottom left | Stacked column | Channel vs Revenue, legend = Segment |
| Bottom right | Map or bar | City vs Revenue |
| Left side | Slicers | Year, Category, Segment, Channel |

## Questions the dashboard answers
1. Is revenue growing or falling month to month?
2. Which category earns the most, and which has the best margin?
3. Which channel and customer segment should we invest in?
4. Which cities are weak?

## Insights (write 3 after you build it)
- Example: "Electronics gives about two thirds of revenue but only 28% margin, while Grocery has 40% margin but tiny volume."

## Recommendation
Write 2 sentences a manager can act on.
