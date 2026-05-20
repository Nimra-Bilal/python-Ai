# #import required libraries
# from time import time

# import numpy as np  #linear algebra
# import pandas as pd #data processing, CSV file I/O (e.g. pd.read_csv)

# #load csv file into a dataframe
# df = pd.read_csv(C://Users//Desktop//weatheraus.csv)

# print('size of weather dataframe is ' , df.shape)

# #display data 
# print(df[0:5])

# # data preprocessing is the most important step in any machine learning project,
# # as the quality of the data directly affects the performance of the model.
# #checking null values in the dataset
# # print(df.isnull().sum())
# print(df.count().sort_values())

# '''
# As we can see, the first four columns have less than 60% data, so we can ignore these four columns.
# We don’t need the location column because we are going to predict 
# whether it will rain in Australia in general,
# not for a specific location.

# We are going to drop the date column as well, 
# since the prediction should be based on weather conditions rather than time.

# Finally, we need to remove the RISK_MM column because we want to predict RainTomorrow, 
# and RISK_MM can leak information about the future
#  (it contains the amount of rainfall the next day), which would make our model unrealistic.
# '''

# df = df.drop(columns=['Sunshine','Evaporation','Cloud3pm','Cloud9am','Location','RISK_MM', 'Date'], axis=1)
# print(df.shape)

# # lets get rid of all null values in the dataset
# df = df.dropna(how='any')
# print(df.shape)

# # It’s time to remove the outliers in our data. 
# # We are using the Z-score method to detect and remove them,
# # as it helps identify data points that are significantly far from the mean 
# # (typically those with a Z-score greater than 3 or less than -3).

# from scipy import stats
# import numpy as np
# # Calculate Z-scores for each column
# z = np.abs(stats.zscore(df._get_numeric_data()))
# print(z)

# df= df[(z < 3).all(axis=1)]
# print(df.shape)

# # dealing with categorical data cols now
# # simply change yes/no to 1/0 for raintoday and raintomorrow columns

# # another sol
# # df['RainToday'] = df['RainToday'].map({'Yes': 1, 'No': 0})
# # df['RainTomorrow'] = df['RainTomorrow'].map({'Yes': 1, 'No': 0})
# # print(df.head())

# df['RainToday'].replace(('No':0 , 'Yes':1), inplace=True))
# df['RainTomorrow'].replace(('No':0 , 'Yes':1), inplace=True))
# print(df.shape)

# # see unique vals and convert them to int using pd.get_dummies() method
# categorical_cols = ['WindGustDir', 'WindDir9am', 'WindDir3pm']
# for col in categorical_cols:
#     print(np.unique(df[col]))
# # transform the categorical cols 
#     df = pd.get_dummies(df, columns=categorical_cols)
# print(df.iloc[4:9])

# # next step is to standardize our data using minmax scaler
# from sklearn import preprocessing
# scaler = preprocessing.MinMaxScaler()
# scaler.fit(df)
# df = pd.DataFrame(scaler.transform(df), index=df.index ,  columns=df.columns)
# print(df.iloc[4:10])

# # exploratory data Analysis
# from sklearn.feature_selection import SelectKBest , chi2
# X = df.loc[:, df.columns != 'RainTomorrow']   
# Y = df[['RainTomorrow']]
# selector = SelectKBest(chi2, k=3)
# selector.fit(X, Y)
# x_new = selector.transform(X)
# print(x_new[0:5])
# # Print the top 3 selected features based on the selector
# print(X.columns[selector.get_support(indices=True)])  # top 3 columns

# # Let's get hold of the important features and assign them as X
# df = df[['Humidity3pm', 'Rainfall', 'RainToday', 'RainTomorrow']]
# X = df[['Humidity3pm']]  # Let's use only one feature: Humidity3pm
# y = df[['RainTomorrow']]

# # Data modelling
# # Logistic Regression
# from sklearn.linear_model import LogisticRegression
# from sklearn.model_selection import train_test_split
# from sklearn.metrics import accuracy_score
# import  time


# t0 = time.time()

# # Data splicing
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25)

# clf_logreg = LogisticRegression(random_state=0)

# # Building the model using the training data set
# clf_logreg.fit(X_train, y_train)

# # Evaluating the model using the testing data set
# y_pred = clf_logreg.predict(X_test)
# score = accuracy_score(y_test, y_pred)
# # Printing the accuracy and the time taken by the classifier
# print('Accuracy using Logistic Regression:', score)
# print('Time taken using Logistic Regression:', time.time() - t0)

# # Random Forest Classifier
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.model_selection import train_test_split

# # Calculating the accuracy and the time taken by the classifier
# t0 = time.time()

# # Data splitting
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25)
# clf_rf = RandomForestClassifier(n_estimators=100, max_depth=4, random_state=0)
# # building the model using the training data set
# clf_rf.fit(X_train, y_train)
# # evaluating model using the testing data set
# y_pred_rf = clf_rf.predict(X_test)
# score = accuracy_score(y_test, y_pred)
# # printing accuraacy and time taken by the classifier
# print('Accuracy using Random Forest:', score)
# print('Time taken using Random Forest:', time.time() - t0)
# # Decision Tree Classifier
# from sklearn.tree import DecisionTreeClassifier
# from sklearn.model_selection import train_test_split
# # Calculating the accuracy and the time taken by the classifier
# t0 = time.time()

# # Data splicing
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25)

# # Creating the Decision Tree classifier
# clf_dt = DecisionTreeClassifier(random_state=0)

# # Building the model using the training data set
# clf_dt.fit(X_train, y_train)  # Fixed: changed v_train to y_train

# # Evaluating the model using the testing data set
# y_pred_dt = clf_dt.predict(X_test)
# score = accuracy_score(y_test, y_pred_dt)

# # Printing the accuracy and the time taken by the Decision Tree classifier
# print('Accuracy using Decision Tree:', score)
# print('Time taken using Decision Tree:', time.time() - t0)

# # Support Vector Machine
# from sklearn import svm  # Fixed: changed 'Lsvm' to 'svm'
# from sklearn.model_selection import train_test_split

# # Calculating the accuracy and the time taken by the classifier
# t0 = time.time()

# # Data splicing
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25)

# # Creating the SVM classifier with a linear kernel
# clf_svc = svm.SVC(kernel='linear')

# # Building the model using the training data set
# clf_svc.fit(X_train, y_train)

# # Evaluating the model using the testing data set
# y_pred = clf_svc.predict(X_test)
# score_svm = accuracy_score(y_test, y_pred)

# # Printing the accuracy and the time taken by the SVM classifier
# print('Accuracy using Support Vector Machine:', score)
# print('Time taken using Support Vector Machine:', time.time() - t0)











# second gpt code 


# # import required libraries
# from time import time

# import numpy as np
# import pandas as pd

# # load csv file into a dataframe
# df = pd.read_csv("weatheraus.csv")   # ❗ fixed quotes

# print('size of weather dataframe is ', df.shape)

# # display data
# print(df[0:5])

# # checking null values
# print(df.count().sort_values())

# # drop columns
# df = df.drop(columns=['Sunshine','Evaporation','Cloud3pm','Cloud9am','Location','RISK_MM','Date'], axis=1)
# print(df.shape)

# # remove null values
# df = df.dropna(how='any')
# print(df.shape)

# # remove outliers using Z-score
# from scipy import stats

# z = np.abs(stats.zscore(df._get_numeric_data()))
# print(z)

# df = df[(z < 3).all(axis=1)]
# print(df.shape)

# # fixing categorical columns (Yes/No → 1/0)

# df['RainToday'].replace({'No':0, 'Yes':1}, inplace=True)   # ❗ fixed syntax
# df['RainTomorrow'].replace({'No':0, 'Yes':1}, inplace=True) # ❗ fixed syntax
# print(df.shape)

# # categorical columns
# categorical_cols = ['WindGustDir', 'WindDir9am', 'WindDir3pm']

# for col in categorical_cols:
#     print(np.unique(df[col]))

# # ❗ moved outside loop (was wrong before)
# df = pd.get_dummies(df, columns=categorical_cols)

# print(df.iloc[4:9])

# # scaling
# from sklearn import preprocessing
# scaler = preprocessing.MinMaxScaler()

# scaler.fit(df)
# df = pd.DataFrame(scaler.transform(df), index=df.index, columns=df.columns)

# print(df.iloc[4:10])

# # feature selection
# from sklearn.feature_selection import SelectKBest, chi2

# X = df.loc[:, df.columns != 'RainTomorrow']
# Y = df[['RainTomorrow']]

# selector = SelectKBest(chi2, k=3)
# selector.fit(X, Y)

# x_new = selector.transform(X)
# print(x_new[0:5])

# print(X.columns[selector.get_support(indices=True)])

# # select important features
# df = df[['Humidity3pm', 'Rainfall', 'RainToday', 'RainTomorrow']]

# X = df[['Humidity3pm']]
# y = df[['RainTomorrow']]

# # ---------------------------
# # Logistic Regression
# # ---------------------------
# from sklearn.linear_model import LogisticRegression
# from sklearn.model_selection import train_test_split
# from sklearn.metrics import accuracy_score

# t0 = time()

# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25)

# clf_logreg = LogisticRegression(random_state=0)

# clf_logreg.fit(X_train, y_train.values.ravel())   # ❗ fixed shape issue

# y_pred = clf_logreg.predict(X_test)
# score = accuracy_score(y_test, y_pred)

# print('Accuracy using Logistic Regression:', score)
# print('Time taken using Logistic Regression:', time() - t0)

# # ---------------------------
# # Random Forest
# # ---------------------------
# from sklearn.ensemble import RandomForestClassifier

# t0 = time()

# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25)

# clf_rf = RandomForestClassifier(n_estimators=100, max_depth=4, random_state=0)

# clf_rf.fit(X_train, y_train.values.ravel())   # ❗ fix

# y_pred_rf = clf_rf.predict(X_test)

# score = accuracy_score(y_test, y_pred_rf)   # ❗ fixed wrong variable

# print('Accuracy using Random Forest:', score)
# print('Time taken using Random Forest:', time() - t0)

# # ---------------------------
# # Decision Tree
# # ---------------------------
# from sklearn.tree import DecisionTreeClassifier

# t0 = time()

# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25)

# clf_dt = DecisionTreeClassifier(random_state=0)

# clf_dt.fit(X_train, y_train.values.ravel())   # ❗ fix

# y_pred_dt = clf_dt.predict(X_test)

# score = accuracy_score(y_test, y_pred_dt)

# print('Accuracy using Decision Tree:', score)
# print('Time taken using Decision Tree:', time() - t0)

# # ---------------------------
# # SVM
# # ---------------------------
# from sklearn import svm

# t0 = time()

# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25)

# clf_svc = svm.SVC(kernel='linear')

# clf_svc.fit(X_train, y_train.values.ravel())   # ❗ fix

# y_pred = clf_svc.predict(X_test)

# score = accuracy_score(y_test, y_pred)   # ❗ fixed variable name

# print('Accuracy using Support Vector Machine:', score)
# print('Time taken using Support Vector Machine:', time() - t0)







# ---------------------------
# IMPORT LIBRARIES
# ---------------------------
from time import time
import numpy as np
import pandas as pd

# ---------------------------
# LOAD DATA
# ---------------------------
df = pd.read_csv("weatheraus.csv")

print('Size of weather dataframe:', df.shape)
print(df.head())

# ---------------------------
# CHECK NULL VALUES
# ---------------------------
print(df.count().sort_values())

# ---------------------------
# DROP USELESS COLUMNS
# ---------------------------
df = df.drop(columns=[
    'Sunshine', 'Evaporation', 'Cloud3pm',
    'Cloud9am', 'Location', 'RISK_MM', 'Date'
])

print('After dropping columns:', df.shape)

# ---------------------------
# REMOVE NULL VALUES
# ---------------------------
df = df.dropna(how='any')
print('After removing nulls:', df.shape)

# ---------------------------
# REMOVE OUTLIERS (Z-SCORE)
# ---------------------------
from scipy import stats

z = np.abs(stats.zscore(df._get_numeric_data()))
df = df[(z < 3).all(axis=1)]

print('After removing outliers:', df.shape)

# ---------------------------
# FIX CATEGORICAL (Yes/No → 0/1)
# ---------------------------
df['RainToday'] = df['RainToday'].replace({'No': 0, 'Yes': 1})
df['RainTomorrow'] = df['RainTomorrow'].replace({'No': 0, 'Yes': 1})

# ---------------------------
# ONE-HOT ENCODING
# ---------------------------
categorical_cols = ['WindGustDir', 'WindDir9am', 'WindDir3pm']
df = pd.get_dummies(df, columns=categorical_cols)

print(df.head())

# ---------------------------
# CONVERT ALL TO NUMERIC
# ---------------------------
df = df.astype(float)

# ---------------------------
# FEATURE SCALING
# ---------------------------
from sklearn.preprocessing import MinMaxScaler

scaler = MinMaxScaler()
df = pd.DataFrame(scaler.fit_transform(df), columns=df.columns)

print(df.head())

# ---------------------------
# FEATURE SELECTION
# ---------------------------
from sklearn.feature_selection import SelectKBest, chi2

X = df.drop(columns=['RainTomorrow'])
y = df['RainTomorrow']

selector = SelectKBest(score_func=chi2, k=3)
selector.fit(X, y)

print("Top 3 features:", X.columns[selector.get_support(indices=True)])

# ---------------------------
# FINAL DATASET (OPTIONAL SIMPLE MODEL)
# ---------------------------
df = df[['Humidity3pm', 'Rainfall', 'RainToday', 'RainTomorrow']]

X = df[['Humidity3pm']]
y = df['RainTomorrow']

# ---------------------------
# SPLIT FUNCTION
# ---------------------------
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

def split_data():
    return train_test_split(X, y, test_size=0.25, random_state=0)

# ---------------------------
# LOGISTIC REGRESSION
# ---------------------------
from sklearn.linear_model import LogisticRegression

t0 = time()

X_train, X_test, y_train, y_test = split_data()

clf_logreg = LogisticRegression()
clf_logreg.fit(X_train, y_train)

y_pred = clf_logreg.predict(X_test)

print("\nLogistic Regression Accuracy:", accuracy_score(y_test, y_pred))
print("Time:", time() - t0)

# ---------------------------
# RANDOM FOREST
# ---------------------------
from sklearn.ensemble import RandomForestClassifier

t0 = time()

X_train, X_test, y_train, y_test = split_data()

clf_rf = RandomForestClassifier(n_estimators=100, max_depth=4, random_state=0)
clf_rf.fit(X_train, y_train)

y_pred_rf = clf_rf.predict(X_test)

print("\nRandom Forest Accuracy:", accuracy_score(y_test, y_pred_rf))
print("Time:", time() - t0)

# ---------------------------
# DECISION TREE
# ---------------------------
from sklearn.tree import DecisionTreeClassifier

t0 = time()

X_train, X_test, y_train, y_test = split_data()

clf_dt = DecisionTreeClassifier(random_state=0)
clf_dt.fit(X_train, y_train)

y_pred_dt = clf_dt.predict(X_test)

print("\nDecision Tree Accuracy:", accuracy_score(y_test, y_pred_dt))
print("Time:", time() - t0)

# ---------------------------
# SUPPORT VECTOR MACHINE
# ---------------------------
from sklearn import svm

t0 = time()

X_train, X_test, y_train, y_test = split_data()

clf_svc = svm.SVC(kernel='linear')
clf_svc.fit(X_train, y_train)

y_pred_svm = clf_svc.predict(X_test)

print("\nSVM Accuracy:", accuracy_score(y_test, y_pred_svm))
print("Time:", time() - t0)