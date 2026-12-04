# Student Score Predictor

A small machine learning project in Python. It predicts a student's score from **study hours** and **attendance**.

## Data

The file `students.csv` has 60 rows and 3 columns:

| Column | Meaning |
|---|---|
| `study_hours` | study hours per day (0 to 10) |
| `attendance` | attendance in percent (50 to 100) |
| `score` | final score (0 to 100) |

**Important:** this is made-up (synthetic) data. It is not from real students. `generate_data.py` creates it with a fixed random seed. I made it only to learn how a model works.

## Model

I use **Linear Regression** from scikit-learn. It learns a straight-line rule like this:

`score = a * study_hours + b * attendance + c`

Steps in `train.py`:

1. Load the CSV with pandas.
2. Use `study_hours` and `attendance` as inputs, and `score` as the answer.
3. Split the data: 80% for training, 20% for testing.
4. Train the model with `fit`.
5. Test it on the 20% it did not see, and print the error.
6. Predict the score of a new student.

## How to run

```
pip install -r requirements.txt
python generate_data.py
python train.py
```

## Result

When I ran it, I got:

```
Mean absolute error: 3.07
R2 score: 0.929
Score change for +1 study hour: 4.82
Score change for +1% attendance: 0.44
Predicted score for 6 hours and 90% attendance: 73.1
```

- Mean absolute error 3.07 means the predictions are about 3 points away from the real score on average.
- R2 score 0.929 means the model explains most of the changes in the score.

These results are good because the data was made with a simple rule. Real student data would be harder, so real results would be worse.

## What I learned

- How to split data into train and test sets
- How to train a model and check it with error and R2
- That a model is only as good as its data
