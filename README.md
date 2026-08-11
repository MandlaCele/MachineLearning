# Machine Learning

## Project Overview

This project is a simple machine learning example created using Python. The program predicts a student's exam score based on the number of hours they studied.

I used **Linear Regression** from the Scikit-learn library because it is a simple algorithm that can show how a machine learning model learns from data and makes predictions.

The training data used is:

| Hours Studied | Exam Score |
| ------------: | ---------: |
|             1 |         45 |
|             2 |         50 |
|             3 |         55 |
|             4 |         60 |
|             5 |         65 |
|             6 |         70 |
|             7 |         75 |
|             8 |         80 |

The model is trained using these examples and is then asked to predict the score for a student who studied for **6.5 hours**.

## How It Works

The data is stored in two variables:

```python
X = [[1], [2], [3], [4], [5], [6], [7], [8]]
y = [45, 50, 55, 60, 65, 70, 75, 80]
```

`X` represents the hours studied, while `y` represents the exam scores.

The Linear Regression model is created using:

```python
model = LinearRegression()
```

The model is then trained using:

```python
model.fit(X, y)
```

This allows the model to find the relationship between the hours studied and the exam score.

After training, the program gives the model a new value:

```python
model.predict([[6.5]])
```

The model uses what it learned from the training data to predict the exam score for 6.5 hours of studying.

## Why This Is Machine Learning

This is a supervised machine learning example because the model is trained using data where the expected results are already known.

Instead of manually programming the answer for every possible number of hours, the model learns the relationship from the examples provided. It can then use that relationship to make a prediction for new data.

## Requirements

The project requires:

* Python 3
* Scikit-learn

Install the required package using:

```bash
pip install -r requirements.txt
```

## Running the Project

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Open the project folder:

```bash
cd simple-machine-learning
```

Then run:

```bash
python main.py
```

The program will display the number of hours used for the prediction and the predicted exam score.

## Project Files

* **`main.py`** – contains the machine learning program.
* **`requirements.txt`** – contains the required Python packages.
* **`.gitignore`** – prevents unnecessary files from being uploaded to GitHub.
* **`README.md`** – explains the project and how to set it up and run it.

## Conclusion

This project demonstrates the basic idea of machine learning: providing a model with existing data, allowing it to learn a pattern, and then using that pattern to make a prediction.
