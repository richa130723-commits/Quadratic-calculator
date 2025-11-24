# Quadratic-calculator
# Quadratic Equation Solver

A lightweight GUI application built with Python and Tkinter that calculates the roots of quadratic equations. This tool takes coefficients $a$, $b$, and $c$ as input and determines the real roots using the quadratic formula.

##  Description

This application provides a user-friendly interface to solve equations in the format:

$$ax^2 + bx + c = 0$$

It calculates the discriminant ($D$) to determine the nature of the roots (real and distinct, real and equal, or complex) and displays the result instantly.

##  Features

* **Graphical User Interface:** Simple windowed interface built with Tkinter.
* **Input Validation:** Checks for empty fields and ensures inputs are numeric.
* **Discriminant Logic:**
    * Calculates two distinct roots if $D > 0$.
    * Calculates one unique root if $D = 0$.
    * Identifies complex/imaginary roots if $D < 0$.
* **Precision:** Automatically rounds results to 3 decimal places.

##  Mathematical Logic

The program uses the quadratic formula:

$$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$$

Where the discriminant is $D = b^2 - 4ac$.

1.  **If $D > 0$**: Two real roots exist.
2.  **If $D = 0$**: One real root exists ($x = -b / 2a$).
3.  **If $D < 0$**: No real solution (Complex roots).

##  Prerequisites

To run this application, you need **Python 3.x** installed on your system. Tkinter is included with standard Python installations on Windows and macOS.

* **Linux Users:** If you don't have Tkinter, you may need to install it:
    ```bash
    sudo apt-get install python3-tk
    ```

##  How to Run

1.  Save the script as `vityarthi_python.py`.
2.  Open your terminal or command prompt.
3.  Navigate to the directory containing the file.
4.  Run the following command:

```bash
python vityarthi_python.py
