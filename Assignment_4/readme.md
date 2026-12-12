# CS 424 Assignment 4

## Task 1: Build Your Final Visual Analytics Interface

### Final interface

![Final dashboard](figures/final_dashboard.png)

I developed a visual analytics dashboard using Plotly Dash. The interface combines multiple views of the library occupancy data and allows the user to explore them using the same controls.

The dashboard contains three visualizations:
- Occupancy Across Days: a line chart showing how occupancy changed across the five collection days.
- Occupancy Disparity Between Floors: a bar chart showing the occupancy difference between the first and second floors for each day.
- Occupancy and Noise Level: a scatter plot showing the relationship between occupancy and recorded noise level.

### Interactions

The interface provides two main analytical interactions. The Metric dropdown allows the user to switch between Raw occupancy and Occupancy index. This changes the metric displayed in the occupancy and noise visualizations.
The Floor checklist allows the user to show or hide the first and second floors. The selected floors update the visualizations together. The disparity chart is available when both floors are selected because the comparison requires data from both floors.
The charts also provide details on demand through Plotly hover information. Users can move the mouse over individual points to see exact values such as date, occupancy count, occupancy index, and noise level.

### Coordinated interaction

The controls are coordinated across the interface. Changing the selected metric or floors updates multiple visualizations at the same time. This allows the views to work together instead of acting as independent charts.
This is new functionality compared with Assignment 3, where the interaction mainly switched the metric shown in a single visualization.

### Refinement

The Assignment 3 evaluation influenced the final design in two ways. First, the metric dropdown reduces visual clutter by showing one metric at a time. Second, I added the Occupancy Disparity Between Floors chart because disparity tasks were harder and required more calculation in Assignment 3.
The final interface also adds coordinated filtering and hover details to make comparisons easier.

## Task 2: 