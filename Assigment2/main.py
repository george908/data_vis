import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import colorsys

# get the data from the csv
data = pd.read_csv("cars.csv")

# split an A4 page into half 
fig, axes = plt.subplots(2, 1, figsize=(8.27, 11.69))

# Chart 1 -------------------------

# set the x axis to the price, y to the horsepower and the fuel efficiecy to the size x2
axes[0].scatter(data["price"], data["horsepower"], s=(data["highway-mpg"]*2), edgecolors="black", linewidths=0.2)

# make an array of fuel efficiencies as a legend to show what different dot sizes are equal to 
legend_labels = [
    axes[0].scatter([], [], s=(20 * 2), label="20 MPG", color = 'C0', edgecolors="black", linewidths=0.2),
    axes[0].scatter([], [], s=(30 * 2), label="30 MPG", color = 'C0', edgecolors="black", linewidths=0.2),
    axes[0].scatter([], [], s=(40 * 2), label="40 MPG", color = 'C0', edgecolors="black", linewidths=0.2),
    axes[0].scatter([], [], s=(50 * 2), label="50 MPG", color = 'C0', edgecolors="black", linewidths=0.2)
]

# plot the colur labels of the legend on the right side of the legend 
axes[0].legend(handles=legend_labels, loc="upper right", title="Size: MPG", frameon=True)

# label all of the axises and show which chart this is
axes[0].set_xlabel("Price: dollars")
axes[0].set_ylabel("Horsepower: hp")
axes[0].set_title("Miles Per Gallon by Size")
# make a caption for the chart
axes[0].text(0, -0.15, "Chart 1: The price and horsepower are represented by position and the highway MPG is represented by dot size.", ha="left", fontsize=9, transform=axes[0].transAxes)

# Chart 2 -------------------------

# use the grey colourmap to plot the graph based on its brightness 
brightness_variables = axes[1].scatter(data["price"], data["horsepower"], c=data["highway-mpg"], cmap="Greys", edgecolors="black", linewidths=0.2)

# add a colour bar to explain the brightness
fig.colorbar(brightness_variables, ax=axes[1], label="Brightness: MPG")

# label all of the axises and show which chart this is
axes[1].set_xlabel("Price: dollars")
axes[1].set_ylabel("Horsepower: hp")
axes[1].set_title("Miles Per Gallon by Brightness")
# make a caption for the chart
axes[1].text(0, -0.15, "Chart 2: The price and horsepower are represented by position and the highway MPG is represented by brightness.", ha="left", fontsize=9, transform=axes[1].transAxes)

plt.tight_layout(h_pad=3)
plt.savefig("page 1") 
plt.show()

# Chart 3 -------------------------

# split an A4 page into half 
fig_2, axes_2 = plt.subplots(2, 1, figsize=(8.27, 11.69))

# create a colour map where only the saturation is changed from 0 to 1 and the hue and value stay the same
saturation_colourmap = LinearSegmentedColormap.from_list("Saturation_colourmap_array", [colorsys.hsv_to_rgb(0.6, 0, 0.8), colorsys.hsv_to_rgb(0.6, 1, 0.8)])

# use the colourmap to plot the graph based on its saturation
saturation_variables = axes_2[0].scatter(data["price"], data["horsepower"], c=data["highway-mpg"], cmap=saturation_colourmap, edgecolors="black", linewidths=0.2)

# add a colour bar to explain the saturation
fig_2.colorbar(saturation_variables, ax=axes_2[0], label="Saturation: MPG")

# label all of the axises and show which chart this is
axes_2[0].set_xlabel("Price: dollars")
axes_2[0].set_ylabel("Horsepower: hp")
axes_2[0].set_title("Miles Per Gallon by Saturation")
# make a caption for the chart
axes_2[0].text(0, -0.15, "Chart 3: The price and horsepower are represented by position and the highway MPG is represented by saturation.", ha="left", fontsize=9, transform=axes_2[0].transAxes)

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
    axes_2[1].scatter(current_unique_car["price"], current_unique_car["horsepower"], s=current_unique_car["highway-mpg"] * 2, color=unique_colours(index), label=unique_car, edgecolors="black", linewidths=0.2)

# plot the legend with two columns and a small text size in the top left so that it fits
colours_legend = axes_2[1].legend(ncol=2, fontsize=6.5, loc="upper left", title="Colour: Car Make")
# make the dots the same size to just show the colour
for dot in colours_legend.legend_handles:
    dot.set_sizes([60])
# add the first legend
axes_2[1].add_artist(colours_legend)
# add the legend to show the size from the first graph
axes_2[1].legend(handles=legend_labels, title="Size: MPG", loc="upper right")

# label the axes
axes_2[1].set_xlabel("Price: dollars")
axes_2[1].set_ylabel("Horsepower: hp")
axes_2[1].set_title("Car Make by Colour")
# make a caption for the chart
axes_2[1].text(0, -0.18, "Chart 4: The price and horsepower are represented by position. The highway MPG is represented by\n" 
               "dot size and the car make is represented by colour.", ha="left", fontsize=9, transform=axes_2[1].transAxes)

plt.tight_layout(h_pad=3)
plt.savefig("page 2")  
plt.show()

# Chart 5 -------------------------

# split an A4 page into half 
fig_3, axes_3 = plt.subplots(2, 1, figsize=(8.27, 11.69))

# make an array of 22 unique shapes for the different car makes 
unique_shapes = ["1", "2", "3", "4", "8", "<", ">", "o", "x", "s", "p", "d", "_", "+", ".", "|", "D", "H", "^", "*", "P", "v"]

# loop through every unique car along with its index for the colour array
for index, unique_car in enumerate(unique_car_make):
    current_unique_car = data[data["make"] == unique_car]
    # plot the x and y axis with the points having the same sizes as the first chart and the shape of each point taken from the unique shapes array. 
    axes_3[0].scatter(current_unique_car["price"], current_unique_car["horsepower"], s=current_unique_car["highway-mpg"] * 2, marker=unique_shapes[index], label=unique_car)

# plot the legend with two columns and a small text size in the top left so that it fits
shapes_legend = axes_3[0].legend(ncol=2, fontsize=6.5, loc="upper left", title="Shape: Car Make")
# make the dots the same size to just show the saturation
for dot in shapes_legend.legend_handles:
    dot.set_sizes([60])
# add the first legend
axes_3[0].add_artist(shapes_legend)
# add the legend to show the size from the first graph
axes_3[0].legend(handles=legend_labels, title="Size: MPG", loc="upper right")

# label the axes
axes_3[0].set_xlabel("Price: dollars")
axes_3[0].set_ylabel("Horsepower: hp")
axes_3[0].set_title("Car Make by Shape")
# make a caption for the chart
axes_3[0].text(0, -0.18, "Chart 5: The price and horsepower are represented by position. The highway MPG is represented by dot \n"
               "size and the car make is represented by shape.", ha="left", fontsize=9, transform=axes_3[0].transAxes)

# Chart 6 -------------------------

# loop through every unique car along with its index for the colour array
for index, unique_car in enumerate(unique_car_make):
    current_unique_car = data[data["make"] == unique_car]
    # plot the x and y axis with the points having the same sizes as the first chart and the the saturation values on the scale of 0 to 1 we created earlier  
    axes_3[1].scatter(current_unique_car["price"], current_unique_car["horsepower"], s=current_unique_car["highway-mpg"] * 2, color=saturation_colourmap(index / (len(unique_car_make) - 1)), label=unique_car, edgecolors="black", linewidths=0.2)

# plot the legend with two columns and a small text size in the top left so that it fits
saturation_legend = axes_3[1].legend(ncol=2, fontsize=6.5, loc="upper left", title="Saturation: Car Make")
# make the dots the same size to just show the saturation
for dot in saturation_legend.legend_handles:
    dot.set_sizes([60])
# add the first legend
axes_3[1].add_artist(saturation_legend)
# add the legend to show the size from the first graph
axes_3[1].legend(handles=legend_labels, title="Size: MPG", loc="upper right")

# label the axes
axes_3[1].set_xlabel("Price: dollars")
axes_3[1].set_ylabel("Horsepower: hp")
axes_3[1].set_title("Car Make by Saturation")
# make a caption for the chart
axes_3[1].text(0, -0.18, "Chart 6: The price and horsepower are represented by position. The highway MPG is represented by dot\n"
               "size and the car make is represented by saturation.", ha="left", fontsize=9, transform=axes_3[1].transAxes)


plt.tight_layout(h_pad=3)
plt.savefig("page 3")
plt.show()

# Chart 7 -------------------------

# values that I am gonna chose fuel type is binary, drive wheels has 3 types, price, horspower, engine size, curb weight, 

# split an A4 page into half twice 
fig_4, axes_4 = plt.subplots(2, 2, figsize=(8.27, 11.69))

# get all of the unique fuel types and drive_wheels
unique_fuel_types = data["fuel-type"].unique()
unique_drive_wheels = data["drive-wheels"].unique()

# make an array of 2 shapes for the fuel type
fuel_shapes = ["D", "s"]
# make an array of 3 colours for the wheels 
wheels_colours = ["blue", "purple", "green"]

# loop through all of the fuel types and wheels 
for fuel_index, fuel_type in enumerate(unique_fuel_types):
    for wheels_index, drive_wheel in enumerate(unique_drive_wheels):
        # get the cars that match the fuel type and the wheels 
        current_unique_cars = data[(data["fuel-type"] == fuel_type) & (data["drive-wheels"] == drive_wheel)]
        # plot the price on the x axis the horspower on the y axis and the miles per gallon as the size with the fuel type shapes and the wheel colour
        axes_4[0][0].scatter(current_unique_cars["price"], current_unique_cars["horsepower"], s=current_unique_cars["highway-mpg"] * 2, marker=fuel_shapes[fuel_index], color=wheels_colours[wheels_index], edgecolors="black", linewidths=0.2)
        # plot the curb weight on the x axis and teh engine size on the y axis and the miles per gallon as the size with the fuel type shapes and the wheel colour
        axes_4[0][1].scatter(current_unique_cars["curb-weight"], current_unique_cars["engine-size"], s=current_unique_cars["highway-mpg"] * 2, marker=fuel_shapes[fuel_index], color=wheels_colours[wheels_index], edgecolors="black", linewidths=0.2)


axes_4[0][0].set_xlabel("Price: dollars")
axes_4[0][0].set_ylabel("Horsepower: hp")
axes_4[0][0].set_title("Price vs Horsepower")

axes_4[0][1].set_xlabel("Curb weight: lbs")
axes_4[0][1].set_ylabel("Engine size: cubic inches")
axes_4[0][1].set_title("Curb Weight vs Engine Size")

fig_4.text(0.08, 0.43, "Chart 7: The Fuel Type is represented by Shape, the Wheels are represented by Colour and the Miles Per Gallon is represented by\n"
            "Size. In the left subchart the Price and the Horsepower are represented by Position and in the right subchart the Engine Size and the\n"
            "Curb Weight are represented by Position.", ha="left", fontsize=8)

# make a legend for the fuel type to show the shapes
fuel_legend = []
for index, fuel_type in enumerate(unique_fuel_types):
    legend_point = axes_4[0][0].scatter([], [], s=60, marker=fuel_shapes[index], color="grey", label=fuel_type, edgecolors="black", linewidths=0.2)
    fuel_legend.append(legend_point)

legend_for_fuel = fig_4.legend(handles=fuel_legend, title="Shape: Fuel Type", loc="upper left", bbox_to_anchor=(0.83, 0.96))
fig_4.add_artist(legend_for_fuel)


# make a legend for the wheels by showing the colour
wheels_legend = []
for index, drive_wheel in enumerate(unique_drive_wheels):
    legend_point = axes_4[0][0].scatter([], [], s=60, color=wheels_colours[index], label=drive_wheel, edgecolors="black", linewidths=0.2)
    wheels_legend.append(legend_point)

legend_for_wheels = fig_4.legend(handles=wheels_legend, title="Colour: Wheels", loc="upper left", bbox_to_anchor=(0.83, 0.85))
fig_4.add_artist(legend_for_wheels)


# make a legend for to show the sizes for the miles per gallon
mpg_legend = []

for mpg in [20, 30, 40]:
    square_size = axes_4[0][0].scatter([], [], s=mpg * 2, marker="s", color="grey", edgecolors="black", linewidths=0.2)
    mpg_legend.append(square_size)

for mpg in [20, 30, 40]:
    diamond_size = axes_4[0][0].scatter([], [], s=mpg * 2, marker="D", color="grey", edgecolors="black", linewidths=0.2)
    mpg_legend.append(diamond_size)

legend_for_mpg = fig_4.legend(handles=mpg_legend, labels=["", "", "", "20 MPG", "30 MPG", "40 MPG"], title="Size: MPG", ncol=2, columnspacing=0.2, handlelength=1, loc="upper left", bbox_to_anchor=(0.83, 0.72))
fig_4.add_artist(legend_for_mpg)

# get rid of the bottom 2 graphs
axes_4[1][0].axis("off")
axes_4[1][1].axis("off")

# save a bit of the right side of the page for the legend 
plt.tight_layout(rect=(0, 0, 0.82, 1))
plt.savefig("page 4")
plt.show()



