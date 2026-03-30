# Rugby Match Prediction Project

## Overview

Simply run the app.py file to use this prediction application

This project processes historical  match rugby data and uses a simple machine learning approach (linear regression) to predict match outcomes based on team form and head-to-head history.

The system:

1. Cleans and reformats raw match data
2. Extracts useful features (team performance metrics)
3. Trains a model using historical data
4. Makes predictions on match outcomes

---

## File Structure

### `clean.py`

Preprocesses raw CSV data (`results.csv`) into a structured format.

### `functions.py`

Contains the core logic for:

* Data formatting
* Feature extraction
* Model training
* Prediction

### `main.py`

Runs the full pipeline:

* Loads data
* Trains the model
* Tests prediction accuracy

---

## Data Processing (`clean.py`)

* Reads raw match data from `results.csv`

* Extracts key fields such as:

  * Date
  * Teams
  * Scores
  * Competition type

* Converts match results into a simplified format:

  * `1` = home win
  * `0` = away win
  * `-1` = draw

* Outputs a cleaned dataset:
  → `Format_report.csv`

---

## Core Logic (`functions.py`)

### 1. Data Formatting

* `open_file()` loads the cleaned CSV
* `format_arr()` converts rows into structured arrays:

  * Date → `[year, month, day]`
  * Goal difference
  * World Cup flag

---

### 2. Match Filtering

* `select_country()` → gets all matches for a team
* `find_vs()` → gets matches between two specific teams

---

### 3. Feature Engineering

The model uses **2 main features**:

#### 1. Form Difference (Home vs Away)

* Based on last `n` matches
* Weighted by recency (`0.8^i`)
* Includes goal difference and win/loss

#### 2. Head-to-Head Record

* Number of wins by home team in recent matchups

---

### 4. Dataset Creation

* `create_set()` → builds one training example:

  ```
  Input (X):  [bias, form_difference, head_to_head]
  Output (y): match result (win/loss)
  ```

* `create_array()`:

  * Loops through all matches
  * Builds training dataset
  * Removes statistical anomalies (outliers)

---

### 5. Model Training

* `gen_weight()` calculates weights using linear regression:

  weights = (XᵀX)^(-1) Xᵀy

* Implemented using NumPy matrix operations

---

### 6. Prediction

* `make_prediction()`:

  * Generates features for a match
  * Applies trained weights
  * Outputs:

    * `1` → predicted win
    * `0` → predicted loss

---

### 7. Outlier Removal

* Uses standard deviation (σ)

* Removes data points outside:

  mean ± 3σ

* Helps improve model accuracy

---

## Main Execution (`main.py`)

### Step 1: Load Data

* Reads formatted dataset

### Step 2: Train Model

* Uses last `n = 4` matches for features
* Generates feature matrix `X` and labels `y`
* Computes model weights

### Step 3: Evaluate Model

* Tests predictions on last 100 matches
* Compares predicted vs actual results
* Outputs number of correct predictions

---

## Key Concepts Used

* Linear Regression
* Feature Engineering
* Time-weighted performance
* Head-to-head statistics
* Outlier detection (standard deviation)

---

## Limitations

* Very simple model (linear regression only)
* Limited features (no player data, injuries, etc.)
* Assumes past form directly predicts future performance
* Some functions are incomplete (e.g., `check_date`, `calc_streak`)

---

## Possible Improvements

* Add more features (e.g., home advantage strength, rankings)
* Use logistic regression instead of linear regression
* Improve weighting system
* Fix minor bugs (e.g., `convert_inp` uses wrong variable name)
* Implement missing functions

---

## How to Run

1. Place raw data in `results.csv`
2. Run:

   ```
   python clean.py
   ```
3. Then run:

   ```
   python main.py
   ```

---

## Summary

This project builds a basic football prediction model by:

* Transforming raw data into structured features
* Using recent performance and head-to-head stats
* Applying linear regression to predict match outcomes

---
