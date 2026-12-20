---
id: ph211-designing-an-experiment-handout
title: "Lab 5 – Designing an Experiment"   # the original title text; see ledger 22
course: PH211
sequence: 5
audience: student
visibility: public
layer: curriculum
source_file: "originals/PH211/Lab 5 - Designing an Experiment - Handout.docx"
source_sha256: "35a53b8948816cfc710ae22690f260b76228423bf5984792d2ccab4789a98e76"
status: ruled-change
images:
  - file: "ph211-designing-an-experiment-handout-media/ga-view-icon.png"
    source_part: "word/media/image1.png"
    sha256: "7a85a2239d2a80de52693e4df786a1a22c14eff78027951153a8b42bdf2c941a"
  - file: "ph211-designing-an-experiment-handout-media/ga-graph-tools-icon.png"
    source_part: "word/media/image2.png"
    sha256: "36df8e6bdf281576cc60c1e819bfc8b499fad38ed8027eaee5ca5e8dc9a32b4f"
  - file: "ph211-designing-an-experiment-handout-media/ga-mode-button.png"
    source_part: "word/media/image3.png"
    sha256: "f7459dc4a9416684d3abb03eb432a4cd4266ecdc8388f6b1e80bafcdceed5de0"
  - file: "ph211-designing-an-experiment-handout-media/ga-connection-icon.png"
    source_part: "word/media/image4.png"
    sha256: "d71d2df031ec532d9a6da88703c2dc8b097733a7597076e05836fc65bc2c7541"
  - file: "ph211-designing-an-experiment-handout-media/ga-zoom-icon.png"
    source_part: "word/media/image5.png"
    sha256: "df83c5d30010337254effe925381a22b53f5fb1377c27667cd5bcf666bed5894"
  - file: "ph211-designing-an-experiment-handout-media/ga-fit-options.png"
    source_part: "word/media/image6.png"
    sha256: "e0e60732e68a0bb9b45fb4586b2751ade66d5ee81f944db2be61a77368582fd7"
  - file: "ph211-designing-an-experiment-handout-media/ga-linear-fit-result.png"
    source_part: "word/media/image7.png"
    sha256: "6329f5bac4d2575adf516eefc293bfe3ca342ebea4a555f0f1573f90b53239f5"
  - file: "ph211-designing-an-experiment-handout-media/excel-linest-entry.png"
    source_part: "word/media/image8.png"
    sha256: "c1780b525dfb75b82a35a2a45e8e329389f45c132621068f1f7d0bceb778e883"
  - file: "ph211-designing-an-experiment-handout-media/excel-linest-output.png"
    source_part: "word/media/image9.png"
    sha256: "fd741e1f619325033a14d34fdda0682abde6956a971f00bb528137f8b7b9724f"
---

# Lab 5 – Designing an Experiment

## PH211 – General Physics with Calculus

**Experimental goal: Determine whether the given hypothesis is supported or refuted and find an experimental value for a parameter in the model (β).**

Experimental design goes beyond just choosing a procedure. In this lab, you will practice a range of experimental design skills – deciding what data to collect, choosing analysis methods, and quantifying and minimizing the uncertainty in your measurements.

## Learning Objectives

**Learning goal: Decide what data to collect and how to analyze it to achieve a particular goal.**

This lab activity is designed to help you practice the following skills:

1.  Design an experiment to check the predictions of a model.
2.  Understand which factors and design choices contribute to uncertainty.
3.  Identify independent and dependent variables and parameters.
4.  Analyze data by linearizing, plotting, and fitting.
5.  Determine if data supports or refutes a hypothesis.

## Equipment

::: equipment
- A Go Direct cart and track
- Meter stick
- Cushion
- Crates, blocks, etc. for raising track
:::

## Part 0: Getting familiar with new equipment

For the first time in this course, we will use data collection equipment connected to the computer. The software interface for controlling the equipment is called *Graphical Analysis.* This software can also be used for data analysis.

- You can run *Graphical Analysis* in a Chrome browser (only Chrome) or use the app.
- The app is on the lab computers, or you can download it onto your own computer for free.

In this lab we will use Vernier motion carts to explore the motion of objects going down ramps. Our carts directly measure their own position over time. Graphical Analysis can calculate the acceleration vs time by numerically differentiating.

:::: box
### Tips for using Graphical Analysis:

::: hint
- Adjust what is displayed using *View* icon, ![Graphical Analysis view icon](ph211-designing-an-experiment-handout-media/ga-view-icon.png){width="0.1437in" height="0.1437in"} (top right corner). This will allow you to change the number of graphs displayed and to display the data tables.
- Adjust the graph display and fit data using the *Graph Tools* ![Graphical Analysis graph tools icon](ph211-designing-an-experiment-handout-media/ga-graph-tools-icon.png){width="0.1437in" height="0.1437in"} .
- Change what is shown on either axis of a graph by clicking on the axis label.
- Change the data collection by clicking on *Mode* (bottom left) ![Graphical analysis mode button](ph211-designing-an-experiment-handout-media/ga-mode-button.png){width="1.6333in" height="0.2333in"}and choosing *Data Collection Settings*.
- The sampling rate (how often the detector measures the position of an object) can also be adjusted in the *Mode* menu.
:::
::::

::: {.question #ph211-designing-an-experiment:get-familiar-with-data}
**Let’s get familiar with the data that the Go Direct carts generate and how it’s used in Graphical Analysis. First, connect the cart to the software.**

::: hint
- When connecting wireless sensors in Graphical Analysis, do *not* connect using the computer’s Bluetooth settings. Connection should be done through the Graphical Analysis app either when it’s opened or by clicking on the connection icon ![Graphical Analysis connection icon](ph211-designing-an-experiment-handout-media/ga-connection-icon.png){width="0.3229in" height="0.2363in"} in the lower right corner.
- The cart can be identified by the ID below the bar code.
- Once GA successfully connects to the cart, the flashing red light on the cart will turn green.
:::

a.  **Open up Graphical Analysis and measure a trial run of the cart going down the ramp at a low angle. What data is shown in the software?**

::: hint
- You can display the acceleration vs time graph by clicking the *View* ![Graphical Analysis view icon](ph211-designing-an-experiment-handout-media/ga-view-icon.png){width="0.1437in" height="0.1437in"} icon in the top right corner. You can also use this menu to display the raw data (a table of numbers) for position, velocity, and acceleration.
:::

b.  **Which part of the cart’s motion are you interested in analyzing? Describe how you can identify where in your plot that part of the motion is happening. (Note that depending on when you hit “Collect” and “Stop”, the detector might record data before the cart starts to move or after it bounces against the foam.)**

::: hint
- You can use the *Zoom* ![Graphical Analysis zoom icon](ph211-designing-an-experiment-handout-media/ga-zoom-icon.png){width="0.2112in" height="0.2167in"} button at the bottom left of each graph to adjust the axes so the data is easier to see. It can be helpful to use the position vs time graph to identify what motion the cart is undergoing at a given time interval.
:::

c.  **How can you extract a value for acceleration from this data for each ramp angle? (Read the hints below on analyzing data in Graphical Analysis.)**

::: hint
- Useful tip: Clicking and dragging on a graph allows you to highlight portions of it. After highlighting a portion of the data, an options menu pops up (or you can click the *Graph Tools* ![Graphical Analysis graph tools icon](ph211-designing-an-experiment-handout-media/ga-graph-tools-icon.png){width="0.1437in" height="0.1437in"} button near the bottom of the graph.
- You can select “View Statistics” to get an info box that includes the average value and the standard deviation of the highlighted data.
- You can also select “Apply Curve Fit” to fit the highlighted region of the data, then hit “Apply” to display the equation and $r$ value. Note that $r = √R^{2}$. The RMSE (root mean squared error) is also displayed – values closer to 0 indicate better agreement.
:::
:::

Make sure to ask your TA if you have any questions or concerns about how the carts or the Graphical Analysis software work!

## Part 1: Explore a model

Recall from the Hypothesis Testing lab that experiments are designed to check our understanding of the physical world. An idea about how the world works is a **hypothesis**. It is often represented by a **model** that quantifies this idea. In physics, a model is usually an equation. Based on a hypothesis, scientists make specific **predictions** about what will happen in their experiment.

If the data agree with predictions based on the hypothesis, then we say the hypothesis is **supported** by the data, if not, it is refuted. We do not refer to hypotheses as “correct” or “incorrect”, rather we discuss the degree to which data support our hypotheses.

In this lab, we are giving you a model that describes the motion of an object moving down a ramp. Intuitively, you know that as the angle of the track increases and it gets steeper, the cart should roll down at a faster rate.

Exactly how does the cart’s acceleration depend on the angle ϴ above horizontal? One model that you may have seen in class says that the acceleration a down an incline at angle ϴ is given by:

$$\mathbf{a = \beta\ }\mathbf{sin}\mathbf{(\theta)}$$

where $\beta$ is the acceleration due to gravity.

## Part 2: Plan the Experiment

Your task is to use your equipment to see if the relationship $a = \beta\ sin(\theta)$ accurately describes the effect of angle on the acceleration of the cart.

::: {.question #ph211-designing-an-experiment:design-an-experiment}
**Design an experiment to test the given model.**

a.  **Which quantities will you directly measure in each experiment, and how?**
b.  **How will you find acceleration from the directly measured quantities? Check with your instructor to make sure your plan makes sense.**
:::

:::: box
### Variables and Parameters

It will help you when designing your experiment to think about the different types of numerical quantities that are involved. It will make your explanation clearer if you label the different quantities appropriately.

*Independent variable*: In an experiment you will usually vary one quantity at a time in a controlled manner. This is the independent variable. Typically, you’re trying to discover how the independent variable affects the system.

*Dependent variables*: Your hypothesis should predict the behavior of other quantities in your system as the independent variable is changed. These other quantities are referred to as the dependent variables because their values depend on the value of the independent variable.

*Parameters*: There are other quantities you should specify because they may influence your results, but that will remain fixed throughout the experiment. These are referred to as parameters. Examples could be the length of a track or the mass of an object. The key is that a parameter doesn’t change at any time in the experiment.

**In short, parameters are fixed, and variables change.** The change is either under your control (independent) or a response to the experiment (dependent).
::::

::: {.question #ph211-designing-an-experiment:list-important-quantities}
**Make a list of the important quantities in the experiment. These are the quantities that will affect or define the motion of the object.**

a.  **Identify which you plan to change in a controlled manner. List that as the independent variable. Select a range of values to test in your experiment and make sure it’s part of your description.**

::: hint
- Note: You should only be controlling one quantity at a time. If you believe your experiment has two independent variables, talk about it with your instructor.
:::

b.  **Identify the quantity or quantities that you expect to change as you vary the independent variable. List these as the dependent variables. Next to each, briefly describe how you expect it to change as the independent variable changes.**
c.  **Finally, list those quantities that you expect to remain fixed throughout the experiment as your parameters. Focus on those that define your experiment - in other words, those which would change the results if you were to change them.**
:::

::: {.question #ph211-designing-an-experiment:estimate-measurement-uncertainty}
**Estimate the *measurement* uncertainty in the acceleration using the method described below.**
:::

::: hint
- Remember that “human error” is too vague to count as a source of uncertainty: see [Sources of Uncertainty](ph21x-lab-handbook#sources-of-uncertainty) in the Lab Handbook. Use the uncertainty accounting ideas you learned in the Uncertainty lab earlier this term (you can refer to the [Lab Handbook](ph21x-lab-handbook#what-is-uncertainty) for a reminder.)
:::

### Finding measurement uncertainty using Graphical Analysis

For simplicity, we’ll assume that the most significant source of measurement uncertainty comes from fluctuations as the cart records position (and hence velocity and acceleration) over time.

Take a look at the trial-run data you collected and estimate a value for the uncertainty in the acceleration using the method below.

::: hint
- Make sure you only evaluate data taken during the time the cart was rolling down the ramp, by highlighting only that portion of the graph. You may want to ask your instructor to check that you’re choosing this data correctly.
:::

Find the acceleration by fitting a line to the velocity vs time data and using the slope from the fit equation. Graphical Analysis can tell you the uncertainty in the slope. After you click “Apply Fit”, select “Options” and check the box (there’s only one!) to show the uncertainty in the fit parameters.

![Graphical Analysis menu labeled "Fit Options." Menu contains a single checkbox labeled "Show Uncertainty of Fit Parameters."](ph211-designing-an-experiment-handout-media/ga-fit-options.png){width="2.8097in" height="1.7194in"}![Graphical Analysis textbox with results of a linear curve fit. In the lower right corner is a green button with a gear icon. ](ph211-designing-an-experiment-handout-media/ga-linear-fit-result.png){width="1.7089in" height="1.6197in" crop="10822 9940 7992 10517"}

::: hint
- Keep in mind that when you do the experiment you should run multiple trials, and that **you will also have a statistical uncertainty due to the run-to-run variation**.
:::

::: {.question #ph211-designing-an-experiment:plan-your-analysis}
**Plan your analysis. Don’t actually do the analysis now, but your plan should allow you to answer the following:**

- Does the data follow $\mathbf{a\  = \ \beta\ sin(ϴ)}$? Is that the best relationship to explain your data?
- What value do you get for *β*? Considering your uncertainty, is this value consistent with our statement that *β* represents the acceleration of gravity?
- Is there a non-zero x-intercept in your plot(s)? If so, what does it represent physically?

a.  **Describe a graph or graphs you can use to answer the above questions – state what quantity will go on each axis. [You are testing a nonlinear hypothesis, so at least one graph you make should be]{.underline} [linearized](ph21x-lab-handbook#linearization).**
b.  **How will you use your data to find the effect of angle on acceleration, and how will you compare this to the prediction given above? What outcome would support the hypothesis? Your comparison should be quantitative.**
c.  **How will you determine the acceleration of gravity from your data?**
:::

::: hint
- **[IMPORTANT]{.underline}:** You should not be doing calculations with each data point, but rather using a linearized graph to find a value for *β*. If you’re not sure how to do this, ask your instructor.
:::

## Part 3: Collect Data

You should now be ready to run your experiment.

::: {.question #ph211-designing-an-experiment:run-the-experiment}
**Run the experiment that you planned and record what you observe. Don’t try to explain the results, simply record your observations.**

a.  **Describe in words what you observed, including any changes you made to your procedure.**
b.  **Make and include in your report a data table of your measurements that you can use for your analysis. Make sure all columns are labeled and have units.**
c.  **For each value of the independent variable that you test, calculate and report the statistical uncertainty in the dependent variable that you measure.**
:::

## Part 4: Analyze the Data

::: {.question #ph211-designing-an-experiment:analyze-your-data}
**Analyze your data using the method(s) you described above.**

::: hint
- Include the uncertainty in your results by including error bars in your plot.
:::

a.  **Add any graphs you created to your lab report. Remember, all graphs need a title, axis labels with units, and an equation and R^2^ value for any trendlines.**
b.  **Does your fit pass through most of the error bars (about two-thirds or more), with misses on both sides?**
c.  **Report your value for *β* and briefly show or describe how you found it.**
d.  **Find and report the uncertainty in *β* using the method below.**
:::

### Finding uncertainty in a slope:

1.  Using Graphical Analysis: Highlight the data on the plot and select “Apply Fit”, then hit the options button and select the “Show Uncertainty of Fit Parameters” box.

2.  Using Excel: Type the function shown below into a cell in your Excel spreadsheet.

    =LINEST(*y-data range*, *x-data range*, TRUE, TRUE)

    ![Excel sheet with two columns of data on the left and the LINEST function on the right](ph211-designing-an-experiment-handout-media/excel-linest-entry.png){width="3.2028in" height="1.4833in" crop="0 3262 0 0"}

    The function outputs two columns of values. The uncertainty in the slope is the second box down in the left column.

    ![Output of the Excel LINEST function. An arrow labeled "slope" is pointing to the first cell in the first column, and an arrow labeled "uncertainty in slope" is pointing to the second cell in the first column.](ph211-designing-an-experiment-handout-media/excel-linest-output.png){width="2.8705in" height="1.3083in"}

## Part 5: Draw Conclusions

::: {.question #ph211-designing-an-experiment:results-follow-expected-relationship}
**Based on your analysis, including uncertainty, state whether your results follow the expected relationship between angle and acceleration as given by the equation for acceleration in the hypothesis. State your value for *β* (including uncertainty) and whether this agrees with the accepted acceleration of gravity. Defend your conclusions using evidence from your analysis.**
:::

::: hint
- Use the agreement ratio in [Do Two Results Agree?](ph21x-lab-handbook#do-two-results-agree). g is an accepted constant, so use zero for its uncertainty.
:::

::: {.question #ph211-designing-an-experiment:make-results-more-robust}
**What are things you did to make your results more robust or reduce uncertainty? If you were to run the experiment again, what, if anything, would you do differently? If you have nothing you would change, explain why you feel your procedure was optimal.**
:::

## Part 6: Submit Your Group’s Lab Report

Make sure everyone’s name is on your group’s lab report. If you submit through Gradescope remember to add everyone in your group to the assignment. This is done at the end of the submission process.

## Appendix – Reference Information

Read the Lab Handbook. It holds the key information from previous labs:

1.  [Required Plot Elements](ph21x-lab-handbook#plot-elements)
2.  [Linearization](ph21x-lab-handbook#linearization)
3.  [What is Uncertainty?](ph21x-lab-handbook#what-is-uncertainty)
4.  [Sources of Uncertainty](ph21x-lab-handbook#sources-of-uncertainty)
5.  [Do Two Results Agree?](ph21x-lab-handbook#do-two-results-agree)
6.  [Predictions, Hypotheses, and Models](ph21x-lab-handbook#predictions-hypotheses-models)
