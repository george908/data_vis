import pandas as pd
from bokeh.models import ColumnDataSource, HoverTool, FixedTicker
from bokeh.plotting import figure, output_file, save
from bokeh.layouts import row

data = pd.read_csv("llm_comparison_dataset.csv")

# Give Bokeh the table so that both charts can have the same source
source = ColumnDataSource(data)


# setting up the chart with the right labels and box selection and reseting functionality
bubble_chart = figure(
    title="Price vs MMLU performance",
    width=500,
    height=500,
    x_axis_label="Price per Million Tokens",
    y_axis_label="MMLU score",
    tools="box_select,reset",
    active_drag="box_select",
)


# draw bubbles for each row in the CSV file, and when bubbles are selected make them turn 
# orange and make the none selected dots fade 
bubbles = bubble_chart.scatter(
    x="Price / Million Tokens",
    y="Benchmark (MMLU)",
    size=10,
    source=source,
    color="blue",
    alpha=0.5, 
    selection_color="darkorange",
    selection_alpha=1,
    nonselection_alpha=0.12,
)


# show all of these values when a user hovers over a bubble 
hover_values = [
    ("Model", "@Model"),
    ("Provider", "@Provider"),
    ("Price per million tokens", "@{Price / Million Tokens}{0.00}"),
    ("MMLU", "@{Benchmark (MMLU)}"),
    ("Speed", "@{Speed (tokens/sec)} tokens/sec"),
    ("Latency", "@{Latency (sec)}"),
    ("Context window", "@{Context Window}{0,0} tokens"),

]
bubble_chart.add_tools(HoverTool(renderers=[bubbles], tooltips=hover_values))


# the columns of the chart to include
chart_columns = ["Price / Million Tokens", "Benchmark (MMLU)", "Speed (tokens/sec)", "Context Window",]
axis_positions = [0, 1, 2, 3]

# for ever column get the highest and lowest values and use that to get the scaled outputs for the chart
values = data[chart_columns]
lowest_for_each_column = values.min()
highest_for_each_column = values.max()
scaled_values = (values - lowest_for_each_column) / (highest_for_each_column - lowest_for_each_column)


line_x = []
line_y = []
# loop through the scaled table one row at a time
for row_index, model_values in scaled_values.iterrows():
    # list the axis
    line_x.append(axis_positions)
    # gives the height at that axis
    line_y.append(model_values.tolist())
source.data["line_x"] = line_x
source.data["line_y"] = line_y


# set up the selected models chart
selected_models_chart = figure(
    title="Results of the selected models",
    width=500,
    height=500,
    x_range=(0, 3),
    y_range=(0, 1),
    toolbar_location=None,
)

# draw one line per CSV row, makes the lines blue before selection and then turns them orange and not seethrough when seclected while the other lines fade
selected_models_chart.multi_line(
    xs="line_x",
    ys="line_y",
    source=source,
    line_color="blue",
    line_alpha=0.25,
    selection_line_color="darkorange",
    selection_line_alpha=1,
    selection_line_width=3,
    nonselection_line_alpha=0.05,
)

# get the vertical bars and name them 
selected_models_chart.xaxis.ticker = FixedTicker(ticks=axis_positions)
selected_models_chart.xaxis.major_label_overrides = {
    0: "Price per Million Tokens",
    1: "MMLU score",
    2: "Speed (tokens/sec)",
    3: "Context (tokens)",
}
# make the vertical lines grey
selected_models_chart.xgrid.grid_line_color = "grey"

# dont show the scale values because they are not the real values
selected_models_chart.yaxis.visible = False
selected_models_chart.ygrid.visible = False



# show the bokeh charts as a HTML file
output_file("llm_comparison.html", title="LLM comparison", mode="inline")
save(row(bubble_chart, selected_models_chart))