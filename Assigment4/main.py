import pandas as pd
from bokeh.models import ColumnDataSource, HoverTool
from bokeh.plotting import figure, output_file, save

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

# show the bokeh chart as a HTML file
output_file("llm_comparison.html", title="LLM comparison", mode="inline")
save(bubble_chart)