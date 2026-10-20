import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import colorsys

# get the data from the csv
data = pd.read_csv("cars.csv")

# create the figure and axes
fig, axes = plt.subplots(2, 1, figsize=(8.27, 11.69))

# Chart 1 -------------------------

# set the x axis to the price, y to the horsepower and the fuel efficiecy to the size x2
axes[0].scatter(data["price"], data["horsepower"], s=(data["highway-mpg"]*2))

# make an array of fuel efficiencies as a legend to show what different dot sizes are equal to 
legend_labels = [
    axes[0].scatter([], [], s=(20 * 2), label="20 MPG", color = 'C0'),
    axes[0].scatter([], [], s=(30 * 2), label="30 MPG", color = 'C0'),
    axes[0].scatter([], [], s=(40 * 2), label="40 MPG", color = 'C0'),
    axes[0].scatter([], [], s=(50 * 2), label="50 MPG", color = 'C0')
]

# plot the colur labels of the legend on the right side of the legend 
axes[0].legend(handles=legend_labels, loc="upper right", title="Miles Per Gallon", frameon=True)

# label all of the axises and show which chart this is
axes[0].set_xlabel("Price: dollars")
axes[0].set_ylabel("Horsepower: hp")
axes[0].set_title("Chart 1")

# Chart 2 -------------------------

# use the grey colourmap to plot the graph based on its brightness 
brightness_variables = axes[1].scatter(data["price"], data["horsepower"], c=data["highway-mpg"], cmap="Greys")

# add a colour bar to explain the brightness
fig.colorbar(brightness_variables, ax=axes[1], label="Miles Per Gallon")

# label all of the axises and show which chart this is
axes[1].set_xlabel("Price: dollars")
axes[1].set_ylabel("Horsepower: hp")
axes[1].set_title("Chart 2")

plt.tight_layout()
plt.savefig("page 1") # PDF to see how the final version of it would work 
plt.show()

# Chart 3 -------------------------

fig_2, axes_2 = plt.subplots(2, 1, figsize=(8.27, 11.69))

# create a colour map where only the saturation is changed from 0 to 1 and the hue and value stay the same
saturation_colourmap = LinearSegmentedColormap.from_list("Saturation_colourmap_array", [colorsys.hsv_to_rgb(0.6, 0, 0.8), colorsys.hsv_to_rgb(0.6, 1, 0.8)])

# use the colourmap to plot the graph based on its saturation
saturation_variables = axes_2[0].scatter(data["price"], data["horsepower"], c=data["highway-mpg"], cmap=saturation_colourmap)

# add a colour bar to explain the saturation
fig_2.colorbar(saturation_variables, ax=axes_2[0], label="Miles Per Gallon")

# label all of the axises and show which chart this is
axes_2[0].set_xlabel("Price: dollars")
axes_2[0].set_ylabel("Horsepower: hp")
axes_2[0].set_title("Chart 3")

# Chart 4 -------------------------

# make an array with every unique car make in the data
unique_car_make = data["make"].unique()

# create a unique colour for every unique car make from the nipy_spectral colour specturm as this as the most diversity of colours 
# when divided
unique_colours = plt.get_cmap("nipy_spectral", len(unique_car_make))

# loop through every unique car along with its index for the colour array
for index, unique_car in enumerate(unique_car_make):
    current_unique_car = data[data["make"] == unique_car]
    # plot the x and y axis with the points having the same sizes as the first chart and the colour of each point taken from the unique colours array. 
    axes_2[1].scatter(current_unique_car["price"], current_unique_car["horsepower"], s=current_unique_car["highway-mpg"] * 2, color=unique_colours(index), label=unique_car)

# plot the legend with two columns and a small text size in the top left so that it fits
colours_legend = axes_2[1].legend(ncol=2, fontsize=6.5, loc="upper left")
# add the first legend
axes_2[1].add_artist(colours_legend)
# add the legend to show the size from the first graph
axes_2[1].legend(handles=legend_labels, title="Miles Per Gallon", loc="upper right")

# label the axes
axes_2[1].set_xlabel("Price: dollars")
axes_2[1].set_ylabel("Horsepower: hp")
axes_2[1].set_title("Chart 4")

plt.tight_layout()
plt.savefig("page 2") # PDF to see how the final version of it would work 
plt.show()


