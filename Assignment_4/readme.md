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

## Task 2: Investigate the Data and Report Findings

### Finding 1: Occupancy disparity between floors

**Question:** How large was the occupancy difference between the two floors?

**Process:** I used `Raw occupancy` with both floors selected and compared the line chart with the disparity chart.

**Finding:** The second floor had much higher occupancy every day. The disparity ranged from **253 to 374 occupants**, with the largest difference on Tuesday and the smallest on Friday.

**Interpretation and limitation:** The second floor was consistently more occupied, but the floors are different in size and the dataset only contains five observations.

### Finding 2: Relative occupancy patterns

**Question:** Did the two floors follow similar occupancy patterns?

**Process:** I switched to `Occupancy index` to compare both floors relative to Monday.

**Finding:** The floors had different early-week patterns but both declined by Friday. The first floor peaked on Wednesday, while the second floor peaked on Tuesday. By Friday, their indices were about **60.4** and **73.6**.

**Interpretation and limitation:** Both floors declined late in the week, but five days of data are not enough to know whether this pattern is consistent.

### Finding 3: Occupancy and noise

**Question:** Is higher occupancy associated with higher noise?

**Process:** I used the Occupancy and Noise Level scatter plot.

**Finding:** On the second floor, `Noisy` observations had higher occupancy than `Moderate` observations. The `Noisy` counts were **422 and 405**, while the `Moderate` counts were **387, 365, and 285**. The first floor was always `Quiet`.

**Interpretation and limitation:** Higher occupancy may be related to higher noise on the second floor, but the sample is small and noise level was recorded subjectively.

### Question the data could not resolve

The data cannot determine whether higher occupancy consistently causes higher noise. There are too few observations, the noise measure is subjective, and the two floors have different noise categories.