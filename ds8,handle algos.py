# code at very end works 
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import math
# %matplotlib inline

titanic_data = pd.read_csv('titanic2.csv')
titanic_data.head(10)
print("No. of passengers in original dataset:" +str(len(titanic_data.index)))
# titanic_data = titanic_data.dropna()

# analyzing the data
sns.countplot(x='Survived', data=titanic_data)
sns.countplot(x='Survived', hue='Sex', data=titanic_data)  # Fixed: removed extra spaces
sns.countplot(x='Survived', hue='Pclass', data=titanic_data)
titanic_data['Age'].plot.hist()
titanic_data['Fare'].plot.hist(bins=20, figsize=(10,5))
sns.countplot(x='SibSp', data=titanic_data)

# data wrangling
titanic_data.info()
titanic_data.isnull()
titanic_data.isnull().sum()
sns.heatmap(titanic_data.isnull(), yticklabels=False, cbar=False, cmap='viridis')
sns.boxplot(x='Pclass', y='Age', data=titanic_data)

# Fixed: Added the missing impute_age function
def impute_age(row):
    Age = row['Age']
    Pclass = row['Pclass']
    if pd.isnull(Age):
        if Pclass == 1:
            return 37
        elif Pclass == 2:
            return 29
        else:
            return 24
    else:
        return Age

titanic_data['Age'] = titanic_data.apply(impute_age, axis=1)  # Fixed: changed to apply with row
sns.heatmap(titanic_data.isnull(), yticklabels=False, cbar=False, cmap='viridis')
titanic_data.head(5)
titanic_data.drop('Cabin', axis=1, inplace=True)
titanic_data.head(5)
titanic_data.dropna(inplace=True)
titanic_data.info()
sns.heatmap(titanic_data.isnull(), yticklabels=False, cbar=False, cmap='viridis')  # Fixed: changed titanic_data.heatmap to sns.heatmap
titanic_data.head(5)
titanic_data.isnull().sum()
# # # import pandas as pd
# # # import numpy as np
# # # import seaborn as sns
# # # import matplotlib.pyplot as plt
# # # import math
# # # %matplotlib inline

# # # titanic_data = pd.read_csv('titanic2.csv')
# # # titanic_data.head(10)
# # # print("No. of passengers in original dataset:" +str(len(titanic_data.index)))
# # # # titanic_data = titanic_data.dropna()

# # # # analyzing  the data
# # # sns.countplot(x='Survived', data=titanic_data)
# # # sns.countplot(x='Survived', hue='Sex    ', data=titanic_data)
# # # sns.countplot(x='Survived', hue='Pclass', data=titanic_data)
# # # titanic_data['Age'].plot.hist()
# # # titanic_data['Fare'].plot.hist(bins=20, figsize=(10,5))
# # # sns.countplot(x='SibSp', data=titanic_data)

# # # # data wrangling
# # # titanic_data.info()
# # # titanic_data.isnull()
# # # titanic_data.isnull().sum()
# # # sns.heatmap(titanic_data.isnull(), yticklabels=False, cbar=False, cmap='viridis')
# # # sns.boxplot(x='Pclass', y='Age', data=titanic_data)

# # # titanic_data['Age'] = titanic_data[['Age', 'Pclass']].apply(impute_age, axis=1)
# # # sns.heatmap(titanic_data.isnull(), yticklabels=False, cbar=False, cmap='viridis')
# # # titanic_data.head(5)
# # # titanic_data.drop('Cabin', axis=1, inplace=True)
# # # titanic_data.head(5)
# # # titanic_data.dropna(inplace=True)
# # # titanic_data.info()
# # # titanic_data.heatmap(titanic_data.isnull(), yticklabels=False, cbar=False, cmap='viridis')
# # # titanic_data.head(5)
# # # titanic_data.isnull().sum()



# # import pandas as pd
# # import numpy as np
# # import seaborn as sns
# # import matplotlib.pyplot as plt
# # import math
# # from sklearn.model_selection import train_test_split
# # from sklearn.linear_model import LogisticRegression
# # from sklearn.metrics import accuracy_score, confusion_matrix

# # # %matplotlib inline

# # # ------------------------------------------------------------
# # # 1. Load data from the web (no local file needed)
# # # ------------------------------------------------------------
# # url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
# # titanic_data = pd.read_csv(url)

# # print("No. of passengers in original dataset: " + str(len(titanic_data.index)))
# # print("\nFirst 10 rows:")
# # print(titanic_data.head(10))

# # # ------------------------------------------------------------
# # # 2. Analyze the data (visual exploration)
# # # ------------------------------------------------------------
# # sns.countplot(x='Survived', data=titanic_data)
# # plt.title('Survival Count')
# # plt.show()

# # sns.countplot(x='Survived', hue='Sex', data=titanic_data)
# # plt.title('Survival by Gender')
# # plt.show()

# # sns.countplot(x='Survived', hue='Pclass', data=titanic_data)
# # plt.title('Survival by Passenger Class')
# # plt.show()

# # titanic_data['Age'].plot.hist()
# # plt.title('Age Distribution')
# # plt.show()

# # titanic_data['Fare'].plot.hist(bins=20, figsize=(10,5))
# # plt.title('Fare Distribution')
# # plt.show()

# # sns.countplot(x='SibSp', data=titanic_data)
# # plt.title('Number of Siblings/Spouses Aboard')
# # plt.show()

# # # ------------------------------------------------------------
# # # 3. Data wrangling (handle missing values)
# # # ------------------------------------------------------------
# # print("\n--- Data Info Before Cleaning ---")
# # titanic_data.info()
# # print("\nMissing values per column:")
# # print(titanic_data.isnull().sum())

# # # Heatmap of missing data
# # sns.heatmap(titanic_data.isnull(), yticklabels=False, cbar=False, cmap='viridis')
# # plt.title('Missing Data Heatmap')
# # plt.show()

# # # Boxplot to see Age vs Pclass (used for imputation)
# # sns.boxplot(x='Pclass', y='Age', data=titanic_data)
# # plt.title('Age Distribution by Passenger Class')
# # plt.show()

# # # Function to impute missing Age based on median Age of each Pclass
# # def impute_age(cols):
# #     Age = cols[0]
# #     Pclass = cols[1]
# #     if pd.isnull(Age):
# #         if Pclass == 1:
# #             return 37  # median age for 1st class
# #         elif Pclass == 2:
# #             return 29  # median age for 2nd class
# #         else:
# #             return 24  # median age for 3rd class
# #     else:
# #         return Age

# # # Apply the imputation
# # titanic_data['Age'] = titanic_data[['Age', 'Pclass']].apply(impute_age, axis=1)

# # # Check again
# # sns.heatmap(titanic_data.isnull(), yticklabels=False, cbar=False, cmap='viridis')
# # plt.title('Missing Data After Age Imputation')
# # plt.show()

# # # Drop the Cabin column (too many missing values)
# # titanic_data.drop('Cabin', axis=1, inplace=True)

# # # Drop any remaining rows with missing values (e.g., Embarked)
# # titanic_data.dropna(inplace=True)

# # print("\n--- Data Info After Cleaning ---")
# # titanic_data.info()

# # # Final check for missing values
# # print("\nRemaining missing values:")
# # print(titanic_data.isnull().sum())

# # # ------------------------------------------------------------
# # # 4. Prepare data for AI (convert categories to numbers)
# # # ------------------------------------------------------------
# # # Convert Sex to numeric: 0 = female, 1 = male
# # titanic_data['Sex'] = titanic_data['Sex'].map({'female': 0, 'male': 1})

# # # Convert Embarked with one-hot encoding (simple version)
# # embarked_dummies = pd.get_dummies(titanic_data['Embarked'], prefix='Embarked', drop_first=True)
# # titanic_data = pd.concat([titanic_data, embarked_dummies], axis=1)
# # titanic_data.drop('Embarked', axis=1, inplace=True)

# # # Optionally convert Pclass to dummy (but it's already numeric; keep as is for simplicity)
# # # We'll use Pclass as a numeric feature.

# # # Select features and target
# # features = ['Pclass', 'Sex', 'Age', 'SibSp', 'Parch', 'Fare', 'Embarked_Q', 'Embarked_S']
# # target = 'Survived'

# # X = titanic_data[features]
# # y = titanic_data[target]

# # print("\nFeatures (X) shape:", X.shape)
# # print("Target (y) shape:", y.shape)

# # # ------------------------------------------------------------
# # # 5. Split into training and testing sets
# # # ------------------------------------------------------------
# # X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
# # print(f"\nTraining set size: {len(X_train)} passengers")
# # print(f"Testing set size:  {len(X_test)} passengers")

# # # ------------------------------------------------------------
# # # 6. Train an AI model (Logistic Regression)
# # # ------------------------------------------------------------
# # model = LogisticRegression(max_iter=1000)
# # model.fit(X_train, y_train)
# # print("\n✅ Model training completed!")

# # # ------------------------------------------------------------
# # # 7. Evaluate the model on unseen test data
# # # ------------------------------------------------------------
# # y_pred = model.predict(X_test)
# # accuracy = accuracy_score(y_test, y_pred)
# # print(f"\nModel accuracy on test data: {accuracy:.2%}")

# # # Confusion matrix
# # cm = confusion_matrix(y_test, y_pred)
# # print("\nConfusion matrix:")
# # print("       Predicted 0  Predicted 1")
# # print(f"Actual 0     {cm[0,0]}          {cm[0,1]}")
# # print(f"Actual 1     {cm[1,0]}          {cm[1,1]}")

# # # ------------------------------------------------------------
# # # 8. Make a new prediction (example)
# # # ------------------------------------------------------------
# # # New passenger: Male, 1st class, 30 years old, no siblings/spouse, no parents/children, fare $50, embarked from Southamption (S)
# # new_passenger = [[1, 1, 30, 0, 0, 50, 0, 1]]  # Embarked_Q=0, Embarked_S=1
# # prediction = model.predict(new_passenger)[0]
# # probability = model.predict_proba(new_passenger)[0][1]

# # print("\n--- New passenger prediction ---")
# # print("Passenger: Male, 1st class, 30 years, no family, fare $50, embarked from Southampton")
# # print(f"Survived? {'Yes' if prediction == 1 else 'No'}")
# # print(f"Probability of survival: {probability:.2%}")

# # # ------------------------------------------------------------
# # # 9. Simple explanation of how this AI works
# # # ------------------------------------------------------------
# # print("\n" + "="*70)
# # print("HOW THIS AI WORKS (for beginners):")
# # print("1. We gave the model many examples of real passengers (training data).")
# # print("2. It learned patterns: e.g., women, children, and 1st-class passengers often survived.")
# # print("3. We tested it on passengers it had never seen before (test data).")
# # print("4. The accuracy score tells us how often it guessed correctly (high is good).")
# # print("5. Now we can use it to predict survival for a new passenger.")
# # print("="*70)




# import pandas as pd
# import numpy as np
# import seaborn as sns
# import matplotlib.pyplot as plt
# import math
# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LogisticRegression
# from sklearn.metrics import accuracy_score, confusion_matrix

# # %matplotlib inline

# # ------------------------------------------------------------
# # 1. Load data from the web (no local file needed)
# # ------------------------------------------------------------
# url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
# titanic_data = pd.read_csv(url)

# print("No. of passengers in original dataset: " + str(len(titanic_data.index)))
# print("\nFirst 10 rows:")
# print(titanic_data.head(10))

# # ------------------------------------------------------------
# # 2. Analyze the data (visual exploration)
# # ------------------------------------------------------------
# sns.countplot(x='Survived', data=titanic_data)
# plt.title('Survival Count')
# plt.show()

# sns.countplot(x='Survived', hue='Sex', data=titanic_data)
# plt.title('Survival by Gender')
# plt.show()

# sns.countplot(x='Survived', hue='Pclass', data=titanic_data)
# plt.title('Survival by Passenger Class')
# plt.show()

# titanic_data['Age'].plot.hist()
# plt.title('Age Distribution')
# plt.show()

# titanic_data['Fare'].plot.hist(bins=20, figsize=(10,5))
# plt.title('Fare Distribution')
# plt.show()

# sns.countplot(x='SibSp', data=titanic_data)
# plt.title('Number of Siblings/Spouses Aboard')
# plt.show()

# # ------------------------------------------------------------
# # 3. Data wrangling (handle missing values)
# # ------------------------------------------------------------
# print("\n--- Data Info Before Cleaning ---")
# titanic_data.info()
# print("\nMissing values per column:")
# print(titanic_data.isnull().sum())

# # Heatmap of missing data
# sns.heatmap(titanic_data.isnull(), yticklabels=False, cbar=False, cmap='viridis')
# plt.title('Missing Data Heatmap')
# plt.show()

# # Boxplot to see Age vs Pclass (used for imputation)
# sns.boxplot(x='Pclass', y='Age', data=titanic_data)
# plt.title('Age Distribution by Passenger Class')
# plt.show()

# # ✅ FIXED: Correct function to impute missing Age
# def impute_age(row):
#     Age = row['Age']
#     Pclass = row['Pclass']
    
#     if pd.isnull(Age):
#         if Pclass == 1:
#             return 37  # median age for 1st class
#         elif Pclass == 2:
#             return 29  # median age for 2nd class
#         else:
#             return 24  # median age for 3rd class
#     else:
#         return Age

# # Apply the imputation (now using column names, not indexes)
# titanic_data['Age'] = titanic_data.apply(impute_age, axis=1)

# # Check again
# sns.heatmap(titanic_data.isnull(), yticklabels=False, cbar=False, cmap='viridis')
# plt.title('Missing Data After Age Imputation')
# plt.show()

# # Drop the Cabin column (too many missing values)
# titanic_data.drop('Cabin', axis=1, inplace=True)

# # Drop any remaining rows with missing values (e.g., Embarked)
# titanic_data.dropna(inplace=True)

# print("\n--- Data Info After Cleaning ---")
# titanic_data.info()

# # Final check for missing values
# print("\nRemaining missing values:")
# print(titanic_data.isnull().sum())

# # ------------------------------------------------------------
# # 4. Prepare data for AI (convert categories to numbers)
# # ------------------------------------------------------------
# # Convert Sex to numeric: 0 = female, 1 = male
# titanic_data['Sex'] = titanic_data['Sex'].map({'female': 0, 'male': 1})

# # Convert Embarked with one-hot encoding (simple version)
# embarked_dummies = pd.get_dummies(titanic_data['Embarked'], prefix='Embarked', drop_first=True)
# titanic_data = pd.concat([titanic_data, embarked_dummies], axis=1)
# titanic_data.drop('Embarked', axis=1, inplace=True)

# # Select features and target
# features = ['Pclass', 'Sex', 'Age', 'SibSp', 'Parch', 'Fare', 'Embarked_Q', 'Embarked_S']
# target = 'Survived'

# X = titanic_data[features]
# y = titanic_data[target]

# print("\nFeatures (X) shape:", X.shape)
# print("Target (y) shape:", y.shape)

# # ------------------------------------------------------------
# # 5. Split into training and testing sets
# # ------------------------------------------------------------
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
# print(f"\nTraining set size: {len(X_train)} passengers")
# print(f"Testing set size:  {len(X_test)} passengers")

# # ------------------------------------------------------------
# # 6. Train an AI model (Logistic Regression)
# # ------------------------------------------------------------
# model = LogisticRegression(max_iter=1000)
# model.fit(X_train, y_train)
# print("\n✅ Model training completed!")

# # ------------------------------------------------------------
# # 7. Evaluate the model on unseen test data
# # ------------------------------------------------------------
# y_pred = model.predict(X_test)
# accuracy = accuracy_score(y_test, y_pred)
# print(f"\nModel accuracy on test data: {accuracy:.2%}")

# # Confusion matrix
# cm = confusion_matrix(y_test, y_pred)
# print("\nConfusion matrix:")
# print("       Predicted 0  Predicted 1")
# print(f"Actual 0     {cm[0,0]}          {cm[0,1]}")
# print(f"Actual 1     {cm[1,0]}          {cm[1,1]}")

# # ------------------------------------------------------------
# # 8. Make a new prediction (example)
# # ------------------------------------------------------------
# # Create a DataFrame with proper column names (removes the warning)
# new_passenger = pd.DataFrame([[1, 1, 30, 0, 0, 50, 0, 1]], 
#                              columns=['Pclass', 'Sex', 'Age', 'SibSp', 'Parch', 'Fare', 'Embarked_Q', 'Embarked_S'])

# prediction = model.predict(new_passenger)[0]
# probability = model.predict_proba(new_passenger)[0][1]

# print("\n--- New passenger prediction ---")
# print("Passenger: Male, 1st class, 30 years, no family, fare $50, embarked from Southampton")
# print(f"Survived? {'Yes' if prediction == 1 else 'No'}")
# print(f"Probability of survival: {probability:.2%}")

# # Different example: Female, 1st class, 25 years
# new_passenger2 = pd.DataFrame([[1, 0, 25, 0, 0, 75, 0, 1]], 
#                               columns=['Pclass', 'Sex', 'Age', 'SibSp', 'Parch', 'Fare', 'Embarked_Q', 'Embarked_S'])

# prediction2 = model.predict(new_passenger2)[0]
# probability2 = model.predict_proba(new_passenger2)[0][1]

# print("\n--- Another example ---")
# print("Passenger: Female, 1st class, 25 years, no family, fare $75, embarked from Southampton")
# print(f"Survived? {'Yes' if prediction2 == 1 else 'No'}")
# print(f"Probability of survival: {probability2:.2%}")

# # ------------------------------------------------------------
# # 9. Simple explanation of how this AI works
# # ------------------------------------------------------------
# print("\n" + "="*70)
# print("HOW THIS AI WORKS (for beginners):")
# print("1. We gave the model many examples of real passengers (training data).")
# print("2. It learned patterns: e.g., women, children, and 1st-class passengers often survived.")
# print("3. We tested it on passengers it had never seen before (test data).")
# print("4. The accuracy score tells us how often it guessed correctly (high is good).")
# print("5. Now we can use it to predict survival for a new passenger.")
# print("="*70)