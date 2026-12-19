---
id: ph211-describing-an-experiment-handout
title: "Lab 6 – Describing an Experiment"   # the original title text; see ledger 22
course: PH211
sequence: 6
audience: student
visibility: public
layer: curriculum
source_file: "originals/PH211/Lab 6 - Describing an Experiment - Handout.docx"
source_sha256: "cf18da95fc358c0c1006d8a9a42e2d027a27889363bc44a3fcdc8f5487754c19"
status: ruled-change
---

# Lab 6 – Describing an Experiment

## PH 211 – General Physics with Calculus

**Experimental goal: Find the coefficient of static friction between a block and a whiteboard.**

In this activity you will devise and describe an experiment, take data and find results, and then give your experimental description to another group. The other group will repeat it and compare their results to yours. At the same time, you’ll repeat their experiment using their description, and compare your results with theirs.

Each experiment will determine the coefficient of static friction between a wooden block and a whiteboard, but in different ways. Your instructor will tell your group which face of the block to put down.

1.  By placing the block on a whiteboard on a ramp.
2.  By measuring force on the block.

## Learning Objectives

**Learning goal: Describe your experiment in such a way and with enough detail that the other group can do it *without any input other than the written description.***

You’ll also practice the following skills:

1.  Design an experiment to test a hypothesis.
2.  Collect and analyze data following someone else’s description of an experiment.
3.  Determine if your results match someone else’s within experimental uncertainty.

## Equipment

You will have access to different equipment depending on which experiment you’re doing.

All stations:

::: equipment
- Wooden block (two wood faces, two felt faces)
- Whiteboard
- Meter stick
- Balance
:::

Some stations:

::: equipment
- Adjustable ramp with the whiteboard clamped to it, and a protractor, or
- Cart with a built-in force sensor, and masses
:::

You must design an experiment you can perform using only the equipment at your station.

## Part 1: Explore a Model

Two objects in contact but not moving relative to one another will exert a frictional force on each other. This is known as *static friction* because it’s the friction that occurs when the objects don’t move relative to each other. It is different from the friction between two objects that are moving against each other.

Each object exerts a force of static friction $F^{s}$ on the other as a pair of equal and opposite forces (Newton’s third law). Each force is parallel to the contact surface between the objects.

The magnitude of the static friction is given by $\mathbf{F}^{\mathbf{s}}\mathbf{\leq \ }\mathbf{\mu}_{\mathbf{s}}\mathbf{F}^{\mathbf{N}}$***.***

Here $F^{N}$ is the *normal force*, the total of all forces *perpendicular* to the surface between the two objects, and $\mu_{s}$ is the *coefficient of static friction*, a dimensionless number that depends only on the contacting surfaces of the two objects.

**[Note]{.underline}: The coefficient depends on which surfaces are in contact and how they’re oriented.**

Notice that the expression has a less-than-or-equal-to sign. It gives the maximum *possible* frictional force. The frictional force will oppose other forces acting on the object parallel to the surface, and it will be only as large as needed to keep the object stationary.

::: hint
- **At the moment the other forces exceed the maximum possible value given by the expression above, the object will begin to move.** (Once it starts moving, the friction typically gets smaller, and its behavior is no longer described by the above equation.)
:::

When an object is on a ramp at an angle $\theta$ from the horizontal, gravity creates both a force parallel to the surface (which tries to move the object down the ramp) and a force perpendicular to the surface (which creates a normal force).

::: hint
- Using a free-body diagram with the force of gravity and the force of static friction, you can show that the object will not move if $\mathbf{tan(\theta)\  \leq \ }\mathbf{\mu}_{\mathbf{s}}$.
:::

*These two statements are the underlying principles to the experiments in this lab (see below). In both cases, the key is noting values just as the block begins to move.*

## Part 2: Plan the Experiment

Below are two possible experiments. You should do the one that fits the equipment at your station. (Your lab instructor may move you to a different station to even out the number of groups doing each experiment.)

**[Experiment 1 (Ramp):]{.underline} Use the block on the ramp to determine the coefficient of static friction. Use the fact that the block will start moving at a ramp angle** $\theta$ **related to the coefficient by** $\mathbf{\tan}\left( \mathbf{\theta} \right)\mathbf{= \ }\mathbf{\mu}_{\mathbf{s}}$**.**

**[Experiment 2 (Force sensor):]{.underline} Measure the force necessary to move the block to determine the coefficient of static friction. Use the fact that the block will start moving when the force just overcomes the maximum possible static friction,** $\mathbf{F}_{\mathbf{\max}}^{\mathbf{s}}\mathbf{= \ }\mathbf{\mu}_{\mathbf{s}}\mathbf{F}^{\mathbf{N}}$**.**

While the general approach for your experiment is given above, there are many details left to decide about exactly how you will take and analyze your data. Your group should start by determining a specific procedure. Think about what you need to measure and what analysis is needed to determine the coefficient of friction.

Your description should be such that someone familiar with the physical principles around friction, but not familiar with your experiment, could reproduce your results.

::: {.question #ph211-describing-an-experiment:describe-experiment}
**Describe your experiment in enough detail that someone else could reproduce it.**

a.  **Explicitly identify what you will vary and what you will measure. List the important parameters. (Hint: There are several parameters that should be the same each time the experiment is done.)**
b.  **Describe the procedure, including how to collect relevant data and what data to record.**
:::

::: action
- **If your experiment uses the force sensor, refer to the instructions below on how to set it up.**
:::

::: {.question #ph211-describing-an-experiment:statistical-uncertainty}
**For simplicity, we will assume that variation between seemingly identical measurements is the most significant source of uncertainty. Describe how you will determine this statistical uncertainty in your measurements.**
:::

::: {.question #ph211-describing-an-experiment:analysis-plan}
**Describe *how* you’ll analyze your data to find the coefficient of static friction. Remember, it’s always preferable to use a plot of your data for analysis instead of repeating a calculation for every data point. Don’t include the actual analysis here, just how you plan to do it.**
:::

::: action
- **Create a document that you will share with another lab group. Paste in your answers to questions 1, 2, and 3.**
:::

## Part 3: Collect Data

*[Experiment 1 (ramp):]{.underline}* Skip to Question 4 below.

*[Experiment 2 (force sensor):]{.underline}* Before taking data using the cart’s force sensor, you need to prepare it:

1.  Open Graphical Analysis ([graphicalanalysis.app](https://graphicalanalysis.app)) in Chrome or Edge. Choose *Sensor Data Collection*, click *Wireless*, and select your cart. Do *not* connect it using the computer’s Bluetooth settings.
2.  Open *Sensor Setup*.
3.  Open *Sensor Channels*.
4.  Select *Force*.
5.  Deselect *Position*.
6.  Click *Done*.
7.  At the bottom left, click *Mode* to open *Data Collection Settings*. Change *End Collection* from a set duration to *Manually*, and click *Done*.

::: action
- **If necessary, prepare the force sensor as described above.**
:::

::: {.question #ph211-describing-an-experiment:our-data}
**Create a heading that says, “Our Data”. Under this, record your data in a table with labeled columns, including units. Include a description or value for each parameter in your list. \*\*\* [This should *not* be part of your shared document.]{.underline} \*\*\***
:::

**Don’t analyze your data yet. If you made any changes to your procedure, make sure you update it in the shared document. Reset your lab station so that it looks how you found it at the beginning of the lab.**

At this point, let your instructor know you’re ready to share your procedure. Your instructor will give you instructions on how to share your document with another group.

Once they have it, the other group will move to your lab station. They will use your apparatus to reproduce your experiment and find their own value for the coefficient of friction.

## Part 4: Reproduce Experimental Results

Your instructor will also give you a procedure from another group. You should [go to their station]{.underline} and run the experiment.

::: hint
- You cannot ask any questions; you must run the experiment using only the information in the procedure.
- If you are using the force sensor, see the note above about preparing it.
- If there is no procedure ready for you yet, you can analyze the results of your first experiment until a procedure is available.
:::

Run the new experiment, record your data, and analyze the results as described in the procedure.

**Be sure to run the experiment exactly as described, improvising only if and when it’s not clear what you should do. Do not change the procedure just because you think your idea will work better – that’s not the point and will invalidate the comparison of results later. [You may not ask the group who wrote the procedure for any guidance.]{.underline}**

::: action
- **Create a report on this experiment including the following:**
:::

::: report-item
1.  **Your data, neatly reported in a table with labeled columns.**
2.  **Your analysis.**
3.  **Your results including uncertainty, reported in A ± δA format.**
4.  **Any confusion you had about what to do, assumptions you had to make, and any other problems you may have had. Be specific about any steps you had to improvise due to lack of information.**
:::

::: action
- **Paste this information directly into the shared document you were given.**
:::

## Part 5: Analyze the Data

Ask the instructor for the report of the other group that repeated your experiment.

::: {.question #ph211-describing-an-experiment:other-groups-report}
**Create a heading in your report called “Other Group’s Report”. Under it, paste the data, analysis, and results from the other group that used your description. *Make sure this is clearly distinguished from the data and results of your own experiment (it can help to change the color of text written by the other group).***
:::

::: {.question #ph211-describing-an-experiment:our-analysis}
**Create a heading that says, “Our Analysis”. Analyze your data from your original experiment (the one that you described) using the method in your procedure.**

a.  **Find the statistical uncertainty using the method you described in your procedure. Report your experimental value of the coefficient of friction in the A ± δA format.**
b.  **Compare your results to the results of the group that repeated your experiment. Report the other group’s experimental value and uncertainty. Do your results agree? Defend your response using a quantitative comparison.**
c.  **Comment on any differences, considering any problems the other group may have had when repeating your experiment.**
:::

::: hint
- For part b, use the agreement ratio in [Do Two Results Agree?](ph21x-lab-handbook#do-two-results-agree).
:::

## Part 6: Reflect and Conclude

This activity is meant to help you understand the level of detail you need to include so that someone else can reproduce your work - an important part of reporting an experiment.

::: {.question #ph211-describing-an-experiment:better-explanation}
**As a group, choose one thing that you wish the other group had explained better, or some important or helpful detail that was missing. In addition, choose one thing your group could have explained better.**

a.  **For each item, explain how a better explanation would improve your ability to find a value for the coefficient of static friction. This might be improved consistency (less ambiguity in what to do), reduced uncertainty, or something else that gives you more confidence in your result.**
b.  **Be prepared to discuss some of your answers with the class. If there is no discussion today, bring a copy of your answers to the next class.**
:::

## Part 7: Submit Your Group’s Lab Report

Make sure everyone’s name is on your group’s lab report. If you submit through Gradescope remember to add everyone in your group to the assignment. This is done at the end of the submission process.

## Appendix – Reference Information

Read the Lab Handbook. It holds the key information from previous labs:

1.  [Required Plot Elements](ph21x-lab-handbook#plot-elements)
2.  [Linearization](ph21x-lab-handbook#linearization)
3.  [What is Uncertainty?](ph21x-lab-handbook#what-is-uncertainty)
4.  [Sources of Uncertainty](ph21x-lab-handbook#sources-of-uncertainty)
5.  [Do Two Results Agree?](ph21x-lab-handbook#do-two-results-agree)
6.  [Finding Uncertainty in a Slope](ph21x-lab-handbook#uncertainty-in-a-slope)
7.  [Predictions, Hypotheses, and Models](ph21x-lab-handbook#predictions-hypotheses-models)
8.  [Tips for Using Graphical Analysis](ph21x-lab-handbook#graphical-analysis-tips)
9.  [Variables and Parameters](ph21x-lab-handbook#variables-and-parameters)
