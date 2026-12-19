---
id: ph21x-lab-handbook
title: "Lab Handbook"
course: PH21X
audience: student
visibility: public
layer: curriculum
source_file: "originals/PH211/Lab 7 - Capstone - Handout.docx"
source_sha256: "b8f38b5a04e1a01304f7ec7b71e7e54c2e13e46af80f5fe91f58cf76c8722ea6"
status: ruled-change
images:
  - file: "ph21x-lab-handbook-media/graphical-analysis-view-icon.png"
    source_part: "word/media/image1.png"
    sha256: "7a85a2239d2a80de52693e4df786a1a22c14eff78027951153a8b42bdf2c941a"
  - file: "ph21x-lab-handbook-media/graphical-analysis-graph-tools-icon.png"
    source_part: "word/media/image2.png"
    sha256: "36df8e6bdf281576cc60c1e819bfc8b499fad38ed8027eaee5ca5e8dc9a32b4f"
  - file: "ph21x-lab-handbook-media/agreement-ratio.svg"
    sha256: "74cf0cb6cec18745c4140d1b874bb8352baeb1d2de72c4f2fcf7fdc223c9fd13"
  - file: "ph21x-lab-handbook-media/ga-fit-options.png"
    sha256: "e0e60732e68a0bb9b45fb4586b2751ade66d5ee81f944db2be61a77368582fd7"
  - file: "ph21x-lab-handbook-media/ga-linear-fit-result.png"
    sha256: "6329f5bac4d2575adf516eefc293bfe3ca342ebea4a555f0f1573f90b53239f5"
  - file: "ph21x-lab-handbook-media/excel-linest-entry.png"
    sha256: "c1780b525dfb75b82a35a2a45e8e329389f45c132621068f1f7d0bceb778e883"
  - file: "ph21x-lab-handbook-media/excel-linest-output.png"
    sha256: "fd741e1f619325033a14d34fdda0682abde6956a971f00bb528137f8b7b9724f"
---

# Lab Handbook

Every lab after the first uses the ideas on this page. Read it before you start a lab, and come back whenever a lab asks for a plot, a fit or an uncertainty.

1.  [Required Plot Elements](#plot-elements)
2.  [Linearization](#linearization)
3.  [What is Uncertainty?](#what-is-uncertainty)
4.  [Sources of Uncertainty](#sources-of-uncertainty)
5.  [Do Two Results Agree?](#do-two-results-agree)
6.  [Why Compare Results This Way?](#why-compare-results-this-way)
7.  [Uncertainty in a Calculated Quantity](#uncertainty-in-a-calculated-quantity)
8.  [Finding Uncertainty in a Slope](#uncertainty-in-a-slope)
9.  [Predictions, Hypotheses, and Models](#predictions-hypotheses-models)
10. [Tips for Using Graphical Analysis](#graphical-analysis-tips)
11. [Variables and Parameters](#variables-and-parameters)

## Required Plot Elements {#plot-elements}

- Do not connect the data points with lines.
- Make sure you create *Scatter Plots* and not *Line Plots*.
- Evaluate if the plot makes sense. Are the axes correct? Do you have the right number of data points?
- Include a descriptive title and labels on each axis, always including physical units.
- Add a legend, unless you only have one set of data and the title describes it.
- Display the equation and R^2^ value for any trendline you include.

## Linearization {#linearization}

In the context of data analysis, “linear” refers to a directly proportional relationship between the dependent and independent variables in an equation.

- Mathematically, if two variables $x$ and $y$ have a linear relationship, we can express this as $y = mx + b$ where m and b are constants.
- More simply, we can write this as $y \propto x$ where $\propto$ means “is proportional to”.
- When graphed, data with a linear relationship falls on a straight line.

**Linearization comes in handy when your data or hypothesis is *not* linear.**

When you fit data with a linear trendline, you are essentially checking whether the two variables are proportional to each other. To check a nonlinear hypothesis, can we instead check if one variable is proportional to *a function of* the other variable.

In practice, **linearization is done by calculating a new column of data** that gives the values of a function of the input variable. Typically, the input variable is the independent variable, and the function is chosen so that the resulting quantity is proportional to the dependent variable.

**Why Linearize?**

- Linear data is typically easier to understand and analyze.
- There are analysis methods we can apply to linear data that don’t work as well (or at all) with nonlinear data.
- It is relatively easy to fit a line to data - there are just two important values to determine: the slope and intercept of the data.

## What is Uncertainty? {#what-is-uncertainty}

*Uncertainty* is the acknowledgement that we cannot measure things exactly, and so any conclusion based on measurements will always include a range of possible answers. When making a measurement, there is no single “true value” of the measurand (measured quantity) that we can determine. Instead, we can define an interval that defines the range of values that we think are *probable* for the measurand. The narrower the interval, the more precisely we can approximate the measurand.

When including uncertainty in a value, we report it as **A ± δA**. **A** is our best value. **δA** is about one standard deviation of the result: if we repeated the whole measurement many times, about two-thirds of the results would land within δA of their average. About one in three would land farther away, so A ± δA is a likely range, not a limit. (Sometimes it’s written +δ~+~ / −δ~−~ if the uncertainty is larger on one side.) For example, a time might be reported as 2.45 s ± 0.03 s.

A lowercase δ means “the uncertainty in”. A capital Δ means “the change in”.

**The uncertainty in an average.** When you repeat a measurement N times, the standard deviation (SD) of your readings tells you how far a single reading typically lands from the average. The average is known better than any single reading: its statistical uncertainty is SD/√N. For example, nine timings with an SD of 0.06 s give an average with a statistical uncertainty of 0.06 s/√9 = 0.02 s. More readings shrink the uncertainty in the average, but not an offset that repeats every trial.

## Sources of Uncertainty {#sources-of-uncertainty}

The uncertainty in a measurement can be due to a combination of several factors. A crucial aspect of experimentation is to identify all such sources of uncertainty and to numerically estimate their effect on your measurement result.

Common sources of uncertainty include:

a)  your judgement in reading analogue instruments
b)  the effects of environmental conditions on the measurement
c)  the sensitivity of your instruments (e.g. a digital scale, a meter stick)
d)  the rating or stated calibration of the instrument
e)  approximations and assumptions that you make while doing the experiment
f)  variations in repeated readings made under apparently identical conditions (statistical uncertainty)

A mistake is not an uncertainty. If you notice a mistake, fix it and redo the measurements it affected. A person’s limits are a source: for example, the reaction time of whoever runs the stopwatch. To put a number on a limit like this, test it: repeat the action several times on something you can check, and use your results to estimate rather than guessing. “Human error” is too vague to be a source. Say what mistake the human made and what was done to fix it.

When a measurement has several sources of uncertainty that do not depend on each other, combine them with:

$$\delta t_{\text{total}} = \sqrt{(\delta t_1)^2 + (\delta t_2)^2 + (\delta t_3)^2 + \ldots}$$

This is called *adding in quadrature*. If one source is much smaller than the others, you can leave it out. When you average repeated trials, divide only the spread by √N, and add the other sources at full size. If the same thing is off in the same direction every time, such as a timer who is always a little late, repeating the trials cannot show it.

## Do Two Results Agree? {#do-two-results-agree}

Two measurements of the same quantity almost never come out exactly equal. To decide whether they agree, compare the gap between them with the total uncertainty in that gap. For results A ± δA and B ± δB, calculate:

$$\frac{|A - B|}{\sqrt{(\delta A)^2 + (\delta B)^2}}$$

The top is the gap. The bottom is the total uncertainty in the gap: both results are uncertain, so their uncertainties are added in quadrature, the same way you combine several sources in one measurement. This is the *agreement ratio*. It counts how many total uncertainties apart the two results are.

- **Below 1:** no evidence of a difference. Check that your uncertainties are not larger than they should be.
- **Between 1 and 3:** you cannot tell. Improve the measurement.
- **Above 3:** likely a real difference.

**What a real difference means depends on what you compared.**

- **Two measurements:** look for a mistake, or an offset that repeats every trial, in either one.
- **A measurement and a prediction:** look for those in your measurement first. If you find none, the model may leave something out. For δB, use the prediction’s own uncertainty if you calculated it from measured values. Use zero if it is exact or an accepted constant like g.

The agreement ratio is not percent error, which measures the distance from an accepted value and ignores the uncertainties.

Error bars alone do not settle it. Two results whose bars do not quite touch can still be in the “cannot tell” range.

## Why Compare Results This Way? {#why-compare-results-this-way}

Suppose one group measures a time of 0.50 s and another measures 0.55 s. Is the 0.05 s gap real? You cannot tell from the gap alone. It depends on how much each result would move if the group repeated the whole measurement.

Each curve below is centered on one group’s result and is as wide as its uncertainty. It sketches how that group’s results would spread if they repeated the whole measurement many times. The error bar under it is ± one uncertainty. The gap is 0.05 s in all three rows. Only the uncertainty changes.

![](ph21x-lab-handbook-media/agreement-ratio.svg){.drawn label="Three rows, each with a curve and an error bar for result A, 0.50 seconds, and result B, 0.55 seconds. Top, no evidence of a difference: uncertainties of 0.05 seconds. The error bars and most of the curves overlap, and the ratio is 0.7. Middle, you cannot tell: 0.02 seconds. The error bars do not touch, but the curves still overlap and the ratio is 1.8. Bottom, likely a real difference: 0.01 seconds. The curves barely meet and the ratio is 3.5."}

- **Top:** the curves mostly overlap. Two groups measuring the same thing would often be this far apart. A small real difference could also be hiding here, so this does not prove the results are the same.
- **Middle:** the error bars do not touch, but a gap this size could be real or could be chance.
- **Bottom:** the curves barely meet. Chance would rarely put two results this far apart.

Asking only “do the error bars overlap?” gives a yes or a no. In the middle row it says no, and calls the results different when chance could explain the gap. The agreement ratio gives a number that says how far apart the results are, measured in uncertainties. It also tells you what to do next: improve the measurement. If the difference is real, the ratio grows as your uncertainties shrink. If it is not, the ratio usually stays small.

The agreement ratio is a standard way to compare two results. It is called *t′* in the paper that the three ranges come from: N. G. Holmes, C. E. Wieman and D. A. Bonn, [“Teaching critical thinking”](https://doi.org/10.1073/pnas.1505329112), *Proceedings of the National Academy of Sciences* 112(36), 11199–11204 (2015).

## Uncertainty in a Calculated Quantity {#uncertainty-in-a-calculated-quantity}

Suppose you calculate a quantity $w$ from measured quantities $x$, $y$ and $z$. Each has its own uncertainty, and these do not depend on each other. If each uncertainty is small compared with its value, the uncertainty in $w$ is:

$$\delta w = \sqrt{\left(\frac{\partial w}{\partial x}\,\delta x\right)^2 + \left(\frac{\partial w}{\partial y}\,\delta y\right)^2 + \left(\frac{\partial w}{\partial z}\,\delta z\right)^2}$$

$\partial w/\partial x$ is a *partial derivative*: the ordinary derivative of $w$ with respect to $x$, treating everything else as a constant. It says how fast $w$ changes as $x$ changes. Multiplied by $\delta x$, it says how far $w$ moves when $x$ moves by its uncertainty. So each term is the uncertainty in $w$ caused by one measurement, and the terms are added in quadrature.

**When $w$ is only multiplied and divided.** If $w = \frac{x^{\alpha}y^{\beta}}{z^{\gamma}}$, the equation above becomes:

$$\frac{\delta w}{|w|} = \sqrt{\left(\alpha\frac{\delta x}{x}\right)^2 + \left(\beta\frac{\delta y}{y}\right)^2 + \left(\gamma\frac{\delta z}{z}\right)^2}$$

Each $\delta x/x$ is a *relative uncertainty*, often written as a percent. A constant multiplier, such as 2 or π, does not change $\delta w/|w|$.

**Example.** A ball moves in a circle with speed $v = 2.00 \pm 0.06$ m/s and radius $r = 0.50 \pm 0.02$ m. What is its acceleration, $a = v^2/r$, with its uncertainty?

*Solve with symbols first.* The two partial derivatives are:

$$\frac{\partial a}{\partial v} = \frac{2v}{r} \qquad \frac{\partial a}{\partial r} = -\frac{v^2}{r^2}$$

Put them in the general equation, then factor out $v^2/r$:

$$\delta a = \sqrt{\left(\frac{2v}{r}\,\delta v\right)^2 + \left(-\frac{v^2}{r^2}\,\delta r\right)^2} = \frac{v^2}{r}\sqrt{\left(2\,\frac{\delta v}{v}\right)^2 + \left(\frac{\delta r}{r}\right)^2}$$

This is the second equation above, with exponent 2 on $v$ and 1 on $r$.

*Check the units.* $\delta v/v$ and $\delta r/r$ have no units, so $\delta a$ has the units of $v^2/r$: (m/s)²/m = m/s², an acceleration.

*Then put in the numbers.*

$$a = \frac{(2.00\ \text{m/s})^2}{0.50\ \text{m}} = 8.0\ \text{m/s}^2$$

$$\delta a = (8.0\ \text{m/s}^2)\sqrt{\left(2 \times \frac{0.06\ \text{m/s}}{2.00\ \text{m/s}}\right)^2 + \left(\frac{0.02\ \text{m}}{0.50\ \text{m}}\right)^2} = 0.6\ \text{m/s}^2$$

The result is $a = 8.0 \pm 0.6$ m/s².

## Finding Uncertainty in a Slope {#uncertainty-in-a-slope}

1.  Using Graphical Analysis: Highlight the data on the plot and select “Apply Fit”, then hit the options button and select the “Show Uncertainty of Fit Parameters” box.

    ![Graphical Analysis menu labeled "Fit Options." Menu contains a single checkbox labeled "Show Uncertainty of Fit Parameters."](ph21x-lab-handbook-media/ga-fit-options.png){width="2.8097in" height="1.7194in"}![Graphical Analysis textbox with results of a linear curve fit. In the lower right corner is a green button with a gear icon.](ph21x-lab-handbook-media/ga-linear-fit-result.png){width="1.7089in" height="1.6197in" crop="10822 9940 7992 10517"}

2.  Using Excel: Type the function shown below into a cell in your Excel spreadsheet.

=LINEST(*y-data range*, *x-data range*, TRUE, TRUE)

![Excel sheet with two columns of data on the left and the LINEST function on the right](ph21x-lab-handbook-media/excel-linest-entry.png){width="3.2028in" height="1.4833in" crop="0 3262 0 0"}

The function outputs two columns of values. The uncertainty in the slope is the second box down in the left column.

![Output of the Excel LINEST function. An arrow labeled "slope" is pointing to the first cell in the first column, and an arrow labeled "uncertainty in slope" is pointing to the second cell in the first column.](ph21x-lab-handbook-media/excel-linest-output.png){width="2.8705in" height="1.3083in"}

## Predictions, Hypotheses, and Models {#predictions-hypotheses-models}

Experiments are designed to check our understanding of the physical world. An idea about how the world works is a **hypothesis** and is often represented by a **model** that quantifies this idea. In physics, a model is usually an equation. Based on a hypothesis, scientists make specific **predictions** about what will happen in their experiment.

For an experiment to be a valid test of a hypothesis, it must be designed so that the data (and subsequent analysis) can either agree or disagree with the prediction. If the data agree, then we say the hypothesis is **supported** by the data, if not, it is refuted.

We do not refer to hypotheses as “correct” or “incorrect”, rather we discuss the degree to which data support our hypotheses. Models are always just that - a model to describe what we observe. Experiments help us determine to what degree our model works.

## Tips for Using Graphical Analysis: {#graphical-analysis-tips}

::: hint
- Adjust what is displayed using *View* icon, ![Graphical Analysis view icon.](ph21x-lab-handbook-media/graphical-analysis-view-icon.png){width="0.1417in" height="0.1417in"} (top right corner). This will allow you to change the number of graphs displayed and to display the data tables.
- Adjust the graph display and fit data using the *Graph Tools* ![Graphical Analysis graph tools icon](ph21x-lab-handbook-media/graphical-analysis-graph-tools-icon.png){width="0.1417in" height="0.1417in"} .
- Change what is shown on either axis of a graph by clicking on the axis label.
:::

Change the data collection by clicking on *Mode* (bottom left) and choosing *Data Collection Settings*.

## Variables and Parameters {#variables-and-parameters}

It will help you when designing your experiment to think about the different types of numerical quantities that are involved. It will make your explanation clearer if you label the different quantities appropriately.

*Independent variable*: In an experiment you will usually vary one quantity at a time in a controlled manner. This is the independent variable. Typically, you’re trying to discover how the independent variable affects the system.

*Dependent variables*: Your hypothesis should predict the behavior of other quantities in your system as the independent variable is changed. These other quantities are referred to as the dependent variables because their values depend on the value of the independent variable.

*Parameters*: There are other quantities you should specify because they may influence your results, but that will remain fixed throughout the experiment. These are referred to as parameters. Examples could be the length of a track or the mass of an object. The key is that a parameter doesn’t change at any time in the experiment.

In short, parameters are fixed, and variables change. The change is either under your control (independent) or a response to the experiment (dependent).
