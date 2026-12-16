import pandas as pd
import numpy as np
from bokeh.models import ColumnDataSource, HoverTool, FixedTicker, BoxSelectTool, CustomJS, Label, Div
from bokeh.models import DataTable, TableColumn, NumberFormatter, RangeSlider, Slider, Select
from bokeh.plotting import figure, output_file, show
from bokeh.layouts import row, column

data = pd.read_csv("llm_comparison_dataset.csv")

print(data.shape, data["Model"].nunique(), data["Provider"].nunique())

# get the bubble size and if the data source is pen source or not 
data["Bubble Size"] = 25 * (np.sqrt(data["Context Window"] / data["Context Window"].max()))
data["Open Source Text"] = data["Open-Source"].map({1: "Yes", 0: "No"})

# the columns of the chart to include
chart_columns = ["Price / Million Tokens", "Benchmark (MMLU)", "Speed (tokens/sec)", "Context Window",]
axis_positions = [0, 1, 2, 3]

# for ever column get the highest and lowest values and use that to get the scaled outputs for the chart
values = data[chart_columns].copy()
# log scale so that the spacing is wider and the visualistion becomes more obvious and better
values["Context Window"] = np.log10(values["Context Window"])         
lowest_for_each_column = values.min()
highest_for_each_column = values.max()
scaled_values = (values - lowest_for_each_column) / (highest_for_each_column - lowest_for_each_column)
# flip the scale so that cheaper models are higher
scaled_values["Price / Million Tokens"] = 1 - scaled_values["Price / Million Tokens"]  

data["line_x"] = [axis_positions] * len(data)
data["line_y"] = scaled_values.values.tolist()

# Give Bokeh the table so that both charts can have the same source
source = ColumnDataSource(data)
# for the highlighted selected values
selected_source = ColumnDataSource(data=dict(source.data))


# setting up the chart with the right labels and box selection and reseting functionality
bubble_chart = figure(
    title="Price vs MMLU performance",
    width=540,
    height=420,
    x_axis_label="Price per million tokens (US$)",
    y_axis_label="MMLU score",
    tools="box_select,reset",
    active_drag="box_select",
)


# draw bubbles for each row in the CSV file, and when bubbles are selected make them turn 
# purple and make the none selected dots fade 
bubbles = bubble_chart.scatter(
    x="Price / Million Tokens",
    y="Benchmark (MMLU)",
    size="Bubble Size",
    source=source,
    fill_color="cadetblue",
    line_color="black",
    alpha=0.5, 
    selection_fill_color="darkmagenta",
    selection_line_color="black",
    selection_alpha=1,
    nonselection_alpha=0.12,
)


# show all of these values when a user hovers over a bubble 
hover_values = [
    ("Model", "@Model"),
    ("Provider", "@Provider"),
    ("Price", "$@{Price / Million Tokens}{0.00} per million tokens"),
    ("MMLU", "@{Benchmark (MMLU)}{0}"),
    ("Speed", "@{Speed (tokens/sec)}{0} tokens/sec"),
    ("Latency", "@{Latency (sec)}{0.00} sec"),
    ("Context window", "@{Context Window}{0,0} tokens"),
    ("Open source", "@{Open Source Text}"),

]
# an invisible copy of the bubbles that only holds the selected rows
hover_bubbles = bubble_chart.scatter(
    x="Price / Million Tokens",
    y="Benchmark (MMLU)",
    size="Bubble Size",
    source=selected_source,
    alpha=0,
)
# make box select work only on the real bubbles not on the invisible copy ones 
bubble_chart.select_one(BoxSelectTool).renderers = [bubbles]
bubble_chart.add_tools(HoverTool(renderers=[hover_bubbles], tooltips=hover_values, visible=False))
bubble_chart.toolbar.logo = None
bubble_chart.axis.axis_label_text_font_style = "normal"

# set up the selected models chart
selected_models_chart = figure(
    title="Selected models on four attributes (higher is better on every axis)",
    width=560,
    height=420,
    x_range=(-0.15, 3.45),
    y_range=(-0.05, 1.05),
    toolbar_location=None,
)

# draw one line per CSV row, makes the lines blue before selection and then turns them purple and not seethrough when seclected while the other lines fade
selected_models_chart.multi_line(
    xs="line_x",
    ys="line_y",
    source=source,
    line_color="cadetblue",
    line_alpha=0.20,
    selection_line_color="darkmagenta",
    selection_line_alpha=1,
    selection_line_width=2,
    nonselection_line_alpha=0.05,
)

# an invisible copy of the lines that only have the selected rows just for the hover tool to work on 
hover_lines = selected_models_chart.multi_line(
    xs="line_x",
    ys="line_y",
    source=selected_source,
    line_alpha=0,
    hover_line_color="black",
    hover_line_alpha=1,
    hover_line_width=3,
)
selected_models_chart.add_tools(HoverTool(renderers=[hover_lines], tooltips=hover_values))

# when the selection changes just copy the selected rows into selected_source otherwise do all rows 
source.selected.js_on_change("indices", CustomJS(args=dict(source=source, selected_source=selected_source), 
    code="""
        const selected_indices = source.selected.indices;
        const hover_data = {};

        for (const [column_name, column_values] of Object.entries(source.data)) {
            if (selected_indices.length > 0) {
                hover_data[column_name] = selected_indices.filter(row_index => row_index < column_values.length).map(row_index => column_values[row_index]);
            } else {
                hover_data[column_name] = Array.from(column_values);
            }
        }
        selected_source.data = hover_data;
    """,
))

# get the vertical bars and name them 
selected_models_chart.xaxis.ticker = FixedTicker(ticks=axis_positions)
selected_models_chart.xaxis.major_label_overrides = {
    0: "Price per million tokens",
    1: "MMLU score",
    2: "Speed (tokens/sec)",
    3: "Context (tokens)",
}
# make the vertical lines grey
selected_models_chart.xgrid.grid_line_color = "grey"

# dont show the scale values because they are not the real values
selected_models_chart.yaxis.visible = False
selected_models_chart.ygrid.visible = False

# manually write the actual values on the axes as the scales are 0-1 scales
axis_label_values = {
    "Price / Million Tokens": [0.20, 10, 20, 29.89],
    "Benchmark (MMLU)": [60, 70, 80, 90, 94],
    "Speed (tokens/sec)": [20, 100, 200, 294],
    "Context Window": [128000, 256000, 1000000, 2000000],
}
for axis_position, column_name in enumerate(chart_columns):
    low = lowest_for_each_column[column_name]
    high = highest_for_each_column[column_name]
    for real_value in axis_label_values[column_name]:
        # log, scale to 0-1, flip price
        if column_name == "Context Window":
            height = (np.log10(real_value) - low) / (high - low)
            if real_value >= 1000000:
                text = f"{real_value / 1000000:g}M"
            else:
                text = f"{real_value / 1000:,.0f}k"
        else:
            height = (real_value - low) / (high - low)
            if column_name == "Price / Million Tokens":
                text = f"{real_value:,.2f}"
            else:
                text = f"{real_value:,.0f}"
        if column_name == "Price / Million Tokens":
            height = 1 - height
            text = "$" + text
        selected_models_chart.add_layout(Label(x=axis_position, y=height, text=text, x_offset=4, text_baseline="middle", text_font_size="8pt"))


# title and instructions to actual read the chart if you are a reader
instructions = Div(width=1100, text="""
<h2 style="margin:0 0 4px 0; text-align:center">Which LLM models offer the best mix of cost and performance?</h2>
<p style="margin:0; font-size:13px; color:dimgrey">Select your requirements with the sliders and dropdowns or drag a box around bubbles to select models, whichever you use last will be shown. 
Selected models will turn purple in both charts and be shown in the table below, which you can sort by clicking on column headings.
Hover over a bubble or line for exact values. Click the reset button (circular arrow) in the bubble chart's toolbar to clear the selected values and requirements. Bubble size shows context window size.</p>
""")
# the table showing everything that is selected 
table_columns = [
    TableColumn(field="Model", title="Model"),
    TableColumn(field="Provider", title="Provider"),
    TableColumn(field="Price / Million Tokens", title="Price ($/M)", formatter=NumberFormatter(format="0.00")),
    TableColumn(field="Benchmark (MMLU)", title="MMLU"),
    TableColumn(field="Speed (tokens/sec)", title="Speed (tok/s)"),
    TableColumn(field="Latency (sec)", title="Latency (s)", formatter=NumberFormatter(format="0.00")),
    TableColumn(field="Context Window", title="Context", formatter=NumberFormatter(format="0,0")),
    TableColumn(field="Open Source Text", title="Open source"),
]
selected_table = DataTable(source=selected_source, columns=table_columns, width=1100, height=150, index_position=None)

# 2 sliders and 2 drop downs to restrict the LLM models shown
price_slider = RangeSlider(title="Price per million tokens ($)", start=0, end=30, step=1, value=(0, 30), width=200)
mmlu_slider = Slider(title="Minimum MMLU score", start=60, end=94, step=1, value=60, width=200)
context_select = Select(title="Minimum context window", value="128000", width=200, options=[("128000", "128k"), ("256000", "256k"), ("1000000", "1M"), ("2000000", "2M")])
open_source_select = Select(title="Open source", value="Any", width=200, options=[("Any", "Any"), ("Yes", "Open source"), ("No", "Not open source")])
match_count = Div(text="200 of 200 models match these requirements", width=290, align="end")

# runs evertime a requirement changes to select the new models that meet the new requirements 
filter_callback = CustomJS(args=dict(source=source, price=price_slider, mmlu=mmlu_slider, context=context_select, open_source=open_source_select, count=match_count),
code="""
    const data = source.data;
    const total_rows = data["Model"].length;
    const [lowest_price, highest_price] = price.value;
    const minimum_context = Number(context.value);
    const matching_rows = [];

    for (let i = 0; i < total_rows; i++) {
        const row_price = data["Price / Million Tokens"][i];
        const price_matches = row_price >= lowest_price && row_price <= highest_price;
        const mmlu_matches = data["Benchmark (MMLU)"][i] >= mmlu.value;
        const context_matches = data["Context Window"][i] >= minimum_context;
        const open_source_matches = open_source.value === "Any" || data["Open Source Text"][i] === open_source.value;
        if (price_matches && mmlu_matches && context_matches && open_source_matches) {
            matching_rows.push(i);
        }
    }

    if (matching_rows.length === total_rows) {
        source.selected.indices = [];
    } 
    else {
        if (matching_rows.length > 0) {
            source.selected.indices = matching_rows;
        } 
        else {
            source.selected.indices = [total_rows];
        }
    }

    if (matching_rows.length === 0) {
        setTimeout(() => {count.text = `<span style="color:red">No models match these requirements</span>`;}, 0);
    }
""")
price_slider.js_on_change("value_throttled", filter_callback)
mmlu_slider.js_on_change("value_throttled", filter_callback)
context_select.js_on_change("value", filter_callback)
open_source_select.js_on_change("value", filter_callback)
requirement_controls = row(price_slider, mmlu_slider, context_select, open_source_select, match_count)

# change the text everytime the selection changes 
source.selected.js_on_change("indices", CustomJS(args=dict(source=source, count=match_count), 
code="""
    const number_selected = source.selected.indices.length;
    if (number_selected > 0) {
        count.text = `<b>${number_selected}</b> of ${source.data["Model"].length} models match these requirements`;
    } 
    else {
        count.text = `${source.data["Model"].length} of ${source.data["Model"].length} models match these requirements`;
    }
"""))

# when a user draws a box then reset all of the sliders and dropdowns
bubble_chart.js_on_event("selectiongeometry", CustomJS(args=dict(source=source, price=price_slider, mmlu=mmlu_slider, context=context_select, open_source=open_source_select),
    code="""
    if (cb_obj.final) {
        const boxed_rows = source.selected.indices;
        price.value = [0, 30];
        mmlu.value = 60;
        context.value = "128000";
        open_source.value = "Any";
        setTimeout(() => {source.selected.indices = boxed_rows;}, 50);
    }
"""))

# reset all of the values to their smallest type when a reset happens 
bubble_chart.js_on_event("reset", CustomJS(
    args=dict(price=price_slider, mmlu=mmlu_slider, context=context_select, open_source=open_source_select, count=match_count),
    code="""
    price.value = [0, 30];
    mmlu.value = 60;
    context.value = "128000";
    open_source.value = "Any";
"""))

#  a key with bubbles the same size as in the chart 
key_contexts = [128000, 1000000, 2000000]
key_sizes = [25 * np.sqrt(context / data["Context Window"].max()) for context in key_contexts]
size_key = figure(title="Bubble area = context window", width=400, height=70, x_range=(0, 6.6), y_range=(0, 1), toolbar_location=None)
size_key.scatter(x=[0.3, 2.3, 4.4], y=[0.5, 0.5, 0.5], size=key_sizes, fill_color="cadetblue", line_color="black", alpha=0.5)
size_key.text(x=[0.45, 2.55, 4.72], y=[0.5, 0.5, 0.5], text=["128k tokens", "1M tokens", "2M tokens"], text_baseline="middle", text_font_size="8pt")
# put a label on the 3 bubbles on the bottom and then hide everything else that is supposed to be shown in the chart 
size_key.axis.visible = False
size_key.grid.visible = False
size_key.title.text_font_style = "normal"
size_key.outline_line_color = "lightgrey"

# put the titles of the charts in the center
bubble_chart.title.align = "center"
selected_models_chart.title.align = "center"

# show the bokeh charts as a HTML file
output_file("llm_comparison.html", title="LLM comparison", mode="inline")
show(column(instructions, requirement_controls, row(column(bubble_chart, size_key), selected_models_chart), selected_table, styles={"margin": "0 auto"}))