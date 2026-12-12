# CS 424 Assignment 4

## Task 1: Build Your Final Visual Analytics Interface

### Final interface

![Final dashboard](figures/final_dashboard.png)

I developed a visual analytics dashboard using Plotly Dash. The interface combines multiple views of the library occupancy data and allows the user to explore them using the same controls.

The dashboard contains three visualizations:
- Occupancy across days: a line chart showing how occupancy changed across the five collection days.
- Occupancy disparity: a bar chart showing the occupancy difference between the first and second floors for each day.
- Occupancy and noise level: a scatter plot showing the relationship between occupancy and recorded noise level.

### Interactions

The interface provides two main analytical interactions. The Metric dropdown allows the user to switch between Raw occupancy and Occupancy index. This changes the metric displayed in the occupancy and noise visualizations.
The Floor checklist allows the user to show or hide the first and second floors. The selected floors update the visualizations together. The disparity chart is available when both floors are selected because the comparison requires data from both floors.
The charts also provide details on demand through Plotly hover information. Users can move the mouse over individual points to see exact values such as date, occupancy count, occupancy index, and noise level.

### Coordinated interaction

The controls are synced across the entire interface. Switching the chosen metric or floors causes several visualizations to be modified simultaneously. This makes it possible for the views to collaborate rather than being separate visualizations.
This is an addition of a new feature when compared with the functionality of Assignment 3.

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

It is not possible for the data to show whether increased occupancy is always related to increased noise. There are insufficient number of observations, the noise index being subjective, and noise types varying on two floors.

## Task 3: Document the Evolution of the Project

### Questions and data

In Assignment 1, I looked at the differences in occupancy between floor one and two, daily occupancy trends, and the connection between occupancy and noise. The limited data and the subjective nature of measuring noise later proved that there were some things that could not be answered with certainty.

### Visualization design

The project began by sketching bar, line, and noise charts. Assignment 2 involved experimenting with various types of charts, as well as introducing the occupancy index for comparing relative patterns. Assignment 3 involved comparing static and interactive charts. The final Assignment 4 dashboard consists of the line chart, noise chart, and the new occupancy disparity chart.

### Evaluation

Assignment 3 revealed that there was no significant increase in speed or accuracy with the interactive method. In addition to this, disparity questions are more difficult and require more calculation. This is why in the final dashboard, we include direct disparity chart, hover information, and coordinated controls.

### Findings

The final exploration showed that the second floor consistently had higher occupancy, both floors declined by Friday, and higher second-floor occupancy appeared to be associated with higher noise. However, the small dataset was not enough to establish a strong relationship between occupancy and noise.

## Task 4: Development Process and Individual Contributions

### Technical Challenge 1: Python environment issue

- In trying to set up Dash, my current Conda environment did not work as NumPy had an error of "_multiarray_umath" while loading. Rather than making changes to my current environment, I have made a new Conda environment and have added just those packages that I require for Assignment 4, which are NumPy, pandas, Plotly, and Dash. Following this, my application started working fine.
- It became clear to me that having a different environment makes things easy and avoids any kind of conflict of dependencies.


### Technical Challenge 2: Coordinating the dashboard views

- Another challenge was keeping the visualizations consistent when the user changed the floor filter. The disparity chart requires both floors, while the other charts can display only one floor.
- I implemented this in the Dash callback itself. If both floors are selected, the difference plot will be displayed in the usual manner, but if just one floor is selected, then the plot will display a message requesting that both floors be selected.
- This helped ensure logical consistency in the coordinated interaction.

### Evidence
- For challenge 1:
```bash
conda create -n cs424_a4 python=3.12 -y
conda activate cs424_a4
pip install numpy pandas plotly dash
```

- For challenge 2:
```python
if "first" in floors and "second" in floors:
    disparity_chart = px.bar(
        disparity,
        x = "date",
        y = "disparity",
        title = "Occupancy Disparity Between Floors",
        labels = {
            "date": "Date",
            "disparity": "Difference in occupants"
        },
        text = "disparity"
    )
else:
    disparity_chart = px.bar(title = "Occupancy Disparity Between Floors")
    disparity_chart.add_annotation(
        text = "Select both floors to view disparity",
        x = 0.5,
        y = 0.5,
        showarrow = False,
        xref = "paper",
        yref = "paper"
    )
```

### Individual Contribution

- This was an individual assignment. The data gathering, data processing, visualization design, Assignment 3 evaluation, Dash implementation, analysis, and report writing were done by me.

## Task 5: Extra credit - Interaction Analyzer

![Extra credit](figures/extra_credit.png)

I have included an interactive tool to analyze the difference between two days for comparing the occupancy changes. This tool computes the absolute, percentage, and floor difference changes. The selected days are also highlighted in the occupancy chart.

### Analytical example

For example, comparing 9/21 with 9/25:

First floor: 53 → 32, a decrease of 21 occupants (39.6%).
Second floor: 387 → 285, a decrease of 102 occupants (26.4%).
Floor disparity: 334 → 253, a decrease of 81 occupants.

This shows that the second floor had a larger absolute decrease, while the first floor had a larger percentage decrease. The analyzer makes this comparison easier without manual calculation.

### Limitation

The analyzer only compares the observations available in the dataset. Since the dataset contains only five days, the results should not be treated as predictions or general occupancy trends.


