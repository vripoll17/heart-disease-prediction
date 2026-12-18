# Exploratory Data Analysis (EDA) Report

## 1. Dataset Overview

The dataset contains 303 observations and 13 features. These features can be divided into numerical and categorical variables.

| Type | Features |
|---|---|
| **Numerical** | `age`, `trestbps`, `chol`, `thalach`, `oldpeak`, `ca` |
| **Categorical** | `sex`, `cp`, `fbs`, `restecg`, `exang`, `slope`, `thal` |

The `ca` and `thal` features contain missing values, which will need to be addressed during preprocessing.

## 2. Target Variable

The original target variable, `num`, contains values from 0 to 4. Since our objective is to predict the presence or absence of heart disease, we transformed it into a binary variable:

- **0:** No heart disease (original value = 0).
- **1:** Heart disease present (original values = 1, 2, 3 or 4).

The resulting target distribution is relatively balanced:

- No heart disease: 54.13%.
- Heart disease: 45.87%.

Therefore, no resampling techniques seem necessary at this stage.

## 3. Main Findings

### 3.1 Numerical Features

Most numerical features show some degree of positive or negative skewness, and potential outliers can be observed.

When comparing numerical features across the two target classes, we identify noticeable differences in `age`, `thalach` and `oldpeak`. In contrast, `trestbps` and `chol` show relatively similar distributions.

![Numerical Features by Heart Disease Status](../../images/eda/numerical_features_heart_disease_boxplots.png)

In particular, for `ca`, we observe that as the number of major vessels visualised increases, the percentage of patients with heart disease also increases, while the percentage without heart disease decreases.

### 3.2 Categorical Features

Some categorical features contain classes with relatively few observations, which should be considered when interpreting their results.

Visual analysis reveals differences in heart disease prevalence across the categories of several features.

### 3.3 Statistical Analysis

The Chi-Squared Test identifies statistically significant associations between the target variable and six out of the seven categorical features analysed. The only exception is `fbs`.

Regarding numerical features, the correlation matrix shows no strong pairwise linear correlations, suggesting that multicollinearity may not be a major concern.

![Correlation Matrix](../../images/eda/correlation_matrix.png)

Finally, Mutual Information identifies `thal`, `cp` and `ca` as the three features with the highest scores. On the other hand, `fbs`, `trestbps` and `age` obtain scores of zero.

![Mutual Information Scores](../../images/eda/mutual_information.png)

## 4. Recommendations for Modeling

Based on these findings, the following recommendations will guide the next stages of the project:

- **Missing values:** Apply an appropriate imputation strategy to `ca` and `thal`.
- **Categorical encoding:** Encode categorical variables appropriately before training the models.
- **Feature selection:** Investigate the importance of `thal`, `cp` and `ca`, while evaluating whether features with lower Mutual Information scores provide additional predictive value.
- **Outliers and skewness:** Evaluate their impact on model performance and consider appropriate preprocessing techniques if necessary.
- **Model evaluation:** Use metrics such as Recall and ROC-AUC to assess model performance.

## 5. Limitations

This dataset contains only 303 observations, which limits the generalisability of our findings. Additionally, some categorical classes have very few observations, making certain estimates less reliable.

The associations identified during this analysis do not imply causation. Furthermore, the results should not be interpreted as evidence of predictive performance until they are validated through model training and evaluation.