---
id: ph211-projectile-time-of-flight-handout
title: "Lab 3 – Projectile Time of Flight"
course: PH211
sequence: 3
audience: student
visibility: public
layer: curriculum
source_file: "originals/PH211/Lab 3 - Uncertainty - Handout.docx"
source_sha256: "bfc0d03a8df8b718c7fafa075ec9740a3bb0e3001465df7c27d2da983d0078c5"
status: ruled-change
images:
  - file: "ph211-projectile-time-of-flight-handout-media/ball-on-ramp-with-meter-stick.jpg"
    source_part: "word/media/image1.jpg"
    sha256: "310c0f5fa7d24b3aa2f88e0c185383d93027d0ef0eb96e33128b071122b1b22f"
  - file: "ph211-projectile-time-of-flight-handout-media/stopwatch-display-0-16.png"
    source_part: "word/media/image2.png"
    sha256: "ddb7e59e11997f2fb579daf1359d4042663527154245511f56d1e414c7004fde"
  - file: "ph211-projectile-time-of-flight-handout-media/stopwatch-display-01-64.png"
    source_part: "word/media/image3.png"
    sha256: "25948fec7fb448c3e922f7b84a656218b8888e892d2a618c09fce8a23296b11d"
  - file: "ph211-projectile-time-of-flight-handout-media/stopwatch-display-01-642.png"
    source_part: "word/media/image4.png"
    sha256: "cda5d24bdcf9a881f2703d9ec8d38f5fe2dccea6fc127307b662aba847ac6135"
---

# Lab 3 – Projectile Time of Flight

### PH211 – General Physics with Calculus

**Skill:** Uncertainty

**Experimental goal: Quantify the uncertainty in the time of flight for a ball bearing. Use error bars to compare class results.**

Uncertainty refers to limitations on our ability to make accurate measurements due to equipment and experimental design.

### Learning Objectives

**Learning goal:** **Explore what uncertainty is, learn how to quantify it, and see how it can be used to interpret results.**

This lab activity is designed to help you practice the following objectives:

1.  Collect data using available equipment.
2.  Identify major sources of uncertainty and the effects they have on results.
3.  Combine uncertainty from different sources in quadrature.
4.  Design experimental procedures to reduce uncertainty.
5.  Include uncertainty when making conclusions.

### Equipment

::: equipment
- An inclined metal ramp
- A metal ball
- Landing pad
- Meter stick
- Measuring tape
- Calipers
- Stopwatch
:::

### Part 1: Uncertainty in a Single Measurement

Consider the image given below in Figure 1. It is a picture of a metal ball just before it is rolled down a ramp.

![A picture depicting a measuring stick in front of a steel ball on a ramp. The ball is somewhere between 40 centimeters and 43 centimeters on the measuring stick.](ph211-projectile-time-of-flight-handout-media/ball-on-ramp-with-meter-stick.jpg){width="3.4528in" height="3.2049in"}

**Figure 1:** Measuring Height

::: {.question #ph211-projectile-time-of-flight:determine-height}
**Discuss with your lab partners how each of you would determine the height of this ball. (For example, which part of the ball do you measure to?) Come to a consensus on how you should do this. What did you decide, and why did you choose this method?**
:::

::: box
#### What is Uncertainty?

*Uncertainty* is the acknowledgement that we cannot measure things exactly, and so any conclusion based on measurements will always include a range of possible answers. When making a measurement, there is no single “true value” of the measurand (measured quantity) that we can determine. Instead, we can define an interval that defines the range of values that we think are *probable* for the measurand. The narrower the interval, the more precisely we can approximate the measurand.

When including uncertainty in a value, we report it as **A ± δA**. **A** is our best value. **δA** is about one standard deviation of the result: if we repeated the whole measurement many times, about two-thirds of the results would land within δA of their average. About one in three would land farther away, so A ± δA is a likely range, not a limit. (Sometimes it’s written +δ~+~ / −δ~−~ if the uncertainty is larger on one side.) For example, a time might be reported as 2.45 s ± 0.03 s.

A lowercase δ means “the uncertainty in”. A capital Δ means “the change in”.

**The uncertainty in an average.** When you repeat a measurement N times, the standard deviation (SD) of your readings tells you how far a single reading typically lands from the average. The average is known better than any single reading: its statistical uncertainty is SD/√N. For example, nine timings with an SD of 0.06 s give an average with a statistical uncertainty of 0.06 s/√9 = 0.02 s. More readings shrink the uncertainty in the average, but not an offset that repeats every trial.
:::

::: {.question #ph211-projectile-time-of-flight:height-determined}
**What height did you determine for the ball?**
:::

::: {.question #ph211-projectile-time-of-flight:lowest-highest-probable}
**Read the box above about uncertainty. What is the smallest increment marked on the meter stick in the picture? Take half of that increment as the uncertainty in your reading, and report the height of the ball with its uncertainty.**
:::

The uncertainty in a measurement can be due to a combination of several factors. A crucial aspect of experimentation is to identify all such sources of uncertainty and to numerically estimate their effect on your measurement result. Common sources of uncertainty include:

a)  your judgement in reading analogue instruments; (see Question 3)
b)  the effects of environmental conditions on the measurement; (see Question 4)
c)  the sensitivity of your instruments (e.g. a digital scale, a meter stick); (see Question 5)
d)  the rating or stated calibration of the instrument; (see Part 2)
e)  approximations and assumptions that you make while doing the experiment; and
f)  variations in repeated readings made under apparently identical conditions (statistical uncertainty) (see Part 3).

A mistake is not an uncertainty. If you notice a mistake, fix it and redo the measurements it affected. A person’s limits are a source: for example, the reaction time of whoever runs the stopwatch. To put a number on a limit like this, test it: repeat the action several times on something you can check, and use your results to estimate rather than guessing. “Human error” is too vague to be a source.

::: {.question #ph211-projectile-time-of-flight:flat-surface-humid-air}
**How might your estimate of the height of the ball change if it were on a flat surface instead of a ramp? What might your uncertainty be in that case? What if the air were very humid, causing your wooden meter stick to expand slightly? (These are examples of the effects of environmental conditions on your measurement.)**
:::

::: {.question #ph211-projectile-time-of-flight:centimeter-markings}
**How might your estimate of the height of the ball change if the meter stick only had markings for each centimeter, instead of each millimeter? What might your uncertainty be in that case? (This is an example of the sensitivity of your instruments and your judgement in reading it.)**
:::

### Part 2: Statistical Uncertainty

You will now measure how long it takes a ball to hit the ground after rolling down a ramp from a certain height. (Your instructor will assign or tell you how to choose your height.) Your objective is to determine as accurately as possible how long the ball is in the air **starting from when it leaves the ramp and ending when it hits the ground**.

In order to measure the time, we will be using a digital stopwatch. Digital measurement tools have uncertainties associated with them, just like analog measurement tools.

Below is a table showing a digital readout of a stopwatch with different levels of sensitivity. The sensitivity of the digital instrument will determine what we estimate the uncertainty *associated with the instrument* to be.

::: {.question #ph211-projectile-time-of-flight:fill-in-blanks-rule}
**Fill in the blanks in the last two rows of the table. Write a description of the general rule for estimating the uncertainty in a digital instrument based on the information in the table.**
:::

+------------------------------------------------------------------------------------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------+
| **The stopwatch display reads:**                                                                                                               | **Inference about the time in the air, based only on the reading:**                                                                         |
+:==============================================================================================================================================:+:===========================================================================================================================================:+
| ![The numbers 0.16 in a stopwatch display](ph211-projectile-time-of-flight-handout-media/stopwatch-display-0-16.png){width="1.7766in" height="0.9993in"}     | **The time on the stopwatch lies between**                                                                                                  |
|                                                                                                                                                |                                                                                                                                             |
|                                                                                                                                                | **1.55 sec and 1.65 sec**                                                                                                                   |
+------------------------------------------------------------------------------------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------+
| ![The numbers 01.64 in a stopwatch display](ph211-projectile-time-of-flight-handout-media/stopwatch-display-01-64.png){width="1.7766in" height="0.9993in"}   | **The time on the stopwatch lies between**                                                                                                  |
|                                                                                                                                                |                                                                                                                                             |
|                                                                                                                                                | **\_\_\_\_\_\_\_\_ sec and \_\_\_\_\_\_\_\_ sec**                                                                                           |
+------------------------------------------------------------------------------------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------+
| ![The numbers 01.642 in a stopwatch display](ph211-projectile-time-of-flight-handout-media/stopwatch-display-01-642.png){width="1.7778in" height="1.0000in"} | **The time on the stopwatch lies between**                                                                                                  |
|                                                                                                                                                |                                                                                                                                             |
|                                                                                                                                                | **\_\_\_\_\_\_\_\_ sec and \_\_\_\_\_\_\_\_ sec**                                                                                           |
+------------------------------------------------------------------------------------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------+

::: {.question #ph211-projectile-time-of-flight:other-factors}
**What are some other factors that might affect the value that you measure for the length of time the ball is in the air? Identify at least two possible factors. For each factor that you identify, state whether you think it affects your measurement in a large way or a small way.**
:::

::: hint
- **You may find it helpful to refer to the list of common sources of uncertainty earlier in the handout.**
:::

One example of a factor that can affect our measurements is the *reaction time* of the person operating the stopwatch.

::: {.question #ph211-projectile-time-of-flight:reaction-time}
**Determine and describe a way to find your reaction time with the stopwatch. Report the value that you decide on here. This should be a reaction to an *external* event that you can see coming, as you can with the ball, not something you initiate yourself. You may want to discuss your idea with your instructor.**
:::

### Part 3: Collect Data

::: action
- Place the provided ball on your track and measure the height of the ball. Make the most accurate determination you can. Estimate how accurate you think this measurement is.
- Next release the ball from this point. Make sure it is oriented to roll off the ramp without hitting the table and has enough space to hit the floor.
:::

::: {.question #ph211-projectile-time-of-flight:record-trials}
**Record both the starting height of the ball and the time it was in the air. Do a minimum of five trials – that is, drop the ball at least five times from the same height (as closely as possible) and take a time measurement for each drop. Use a table with labeled columns to neatly report your results.**

a.  **Are all of these numbers the same? Does this mean the ball actually took a different amount of time for each trial?**
:::

When we have multiple measurements of a single value, we want to report a single value that captures all of the information we have about that value. We can also use the spread of the measurements to provide another contribution to the uncertainty.

::: {.question #ph211-projectile-time-of-flight:average-statistical-uncertainty}
**Calculate the average time from all of your trials. Now find the *statistical uncertainty* in your average time. First find the spread of your measurements using one of the two methods below. Then divide the spread by √N, where N is the number of measurements.**

a.  **One method for calculating the spread is to take half of the difference between the largest and smallest measurement you made. With three to five measurements this is close to the standard deviation. With more, use the other method.**
b.  **Another method is to calculate the standard deviation of your measurements.**
:::

We now want to quantify the total uncertainty in the average measurement. Remember, uncertainty comes from a variety of sources, and we want to take all of them into account. Ultimately, the goal of uncertainty is to answer the question:

> “From my data (and other information that I might have), what do I know about the measurand?”

::: {.question #ph211-projectile-time-of-flight:three-estimates}
**You should now have (at least) three estimates of the uncertainty in your measurement of the fall time of the ball, from three different sources – the stopwatch reading, the reaction time, and the statistical uncertainty from multiple measurements.**

a.  **Are all three values similar in size? Is there one that is much smaller or much larger than the others? If there is one source that is much larger than the others, we say that source *dominates* the uncertainty. If there is one source that is much smaller than the others, we say that source of uncertainty is *negligible*.**
b.  **Combine the three values of uncertainty into a single value of the total uncertainty.** When a measurement has several sources of uncertainty that do not depend on each other, combine them with:

    $$\delta t_{\text{total}} = \sqrt{(\delta t_1)^2 + (\delta t_2)^2 + (\delta t_3)^2 + \ldots}$$

    This is called *adding in quadrature*. If one source is much smaller than the others, you can leave it out. When you average repeated trials, divide only the spread by √N, and add the other sources at full size. If the same thing is off in the same direction every time, such as a timer who is always a little late, repeating the trials cannot show it.
:::

**Share your result with the class. (Your instructor should tell you how.) Make sure to report your starting height, your average time, and your total uncertainty in the time.**

### Part 4: Analyze the Data

::: {.question #ph211-projectile-time-of-flight:plot-time-vs-height}
**Make a plot of time vs. starting height using the class data. Include the uncertainty for each value as error bars on your plot. (You’ll need the desktop version of Excel; instructions are in the Excel Skills document and in the appendix of this lab handout.) Include the plot in your report.**
:::

::: box
#### Do Two Results Agree?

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

To see why this works, read [Why Compare Results This Way?](ph21x-lab-handbook#why-compare-results-this-way) in the Lab Handbook.
:::

::: {.question #ph211-projectile-time-of-flight:analyze-class-results}
**Analyze the class results:**

a.  **Look at the error bars on the class plot. Calculate the agreement ratio in the box above for your group’s result and the result that looks farthest from yours. Which range is it in, and what does that tell you about those two results?**
b.  **What can you conclude about the relationship between height and time? How do those conclusions depend on the uncertainties?**
c.  **Is this what you expected?**
:::

When each group has had a chance to complete their measurements, your instructor will lead a class discussion about this activity.

### Part 5: Reflect and Conclude

:::: {.question #ph211-projectile-time-of-flight:individual-reflection}
**Each lab member should write an individual concise paragraph reflecting on the lab. Identify each contribution by name. Each should specifically address the following:**

- **Is the outcome of a successful measurement a single value or an interval?**
- **Can the “true” value of a measurand ever be known?**
- **Why is it important to report the uncertainty of a measurement?**
- **Are there any remaining questions or confusions for you about today’s lab activity?**

::::

### Part 6: Submit Your Group’s Lab Report

Make sure everyone’s name is on your group’s lab report. If you submit through Gradescope remember to add everyone in your group to the assignment. This is done at the end of the submission process.

## Appendix – Error Bars

#### **To add error bars to a plot in Excel:**

1.  Click the data set you want to add error bars to, and then under “Chart Design”, select “Add Chart Element” → “Error Bars” → “More Error Bar Options”
2.  Both horizontal and vertical error bars will be added. We usually just want vertical error bars, so select the horizontal error bars and delete them
3.  Under “Format Error Bars” → “Error Amount” select “Custom”
4.  Click “Specify Value” and highlight the uncertainty values for both the positive and negative error bar values
5.  Repeat for each dataset that needs error bars

Note: adding custom error bars is only available in the desktop version of Excel. Excel Online and Google Sheets only have options for constant error bars.

## Appendix – Reference Information

Read the Lab Handbook. It holds the key information from previous labs:

::: {.numbered anchors="o14.0.1 o14.0.2"}
1.  [Required Plot Elements](ph21x-lab-handbook#plot-elements)
2.  [Linearization](ph21x-lab-handbook#linearization)
:::
