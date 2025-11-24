# Assignment 2: Quadratic Equation Solver

## The Goal
The goal of this project is to build a simple desktop app using Python and Tkinter that can solve quadratic equations. The app takes the coefficients ($a$, $b$, and $c$) from the user, does the math, and shows the roots on the screen.

##  The Math Behind It
The program solves equations that look like this:
$$ax^2 + bx + c = 0$$

It uses the standard quadratic formula:
$$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$$

To decide what kind of answer to show, it calculates the discriminant ($d$):
$$d = b^2 - 4ac$$

##  What the Code Needs to Do

### 1. Handle Inputs
* There should be three boxes for the user to type in numbers (for **A**, **B**, and **C**).
* **Safety Checks:**
    * If the user leaves a box empty, tell them to "fill all boxes."
    * If the user types letters instead of numbers, show an error ("numbers only").

### 2. Logic & Calculation
The app needs to check the discriminant ($d$) to see what happens next:
* **If $d$ is positive:** Calculate two real roots ($r1$ and $r2$) and round them to 3 decimal places.
* **If $d$ is zero:** Calculate the one single root.
* **If $d$ is negative:** Don't crash—just tell the user the roots are "Complex" (no real solution).

### 3. Displaying the Answer
* The answer shouldn't be printed to the console; it needs to appear right on the app window in blue text.

## Interface Design
* **Window Size:** The window is set to a fixed size (400x300).
* **Layout:** Widgets (labels and boxes) are placed manually at specific coordinates to keep things tidy.
* **Colors:**
    * The **SOLVE** button is yellow to make it stand out.
    * The answer text is blue.

##  Tech Stack
* **Language:** Python 3
* **Library:** Tkinter (for the GUI)
