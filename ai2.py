# import numpy as np
# import pandas as pd
# import os 
# os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'
# from sklearn.utils import shuffle
# import matplotlib.pyplot as plt
# # import keras dense dropout
# from keras.models import Sequential
# from keras.layers import Dense, Dropout 

# import matplotlib.pyplot as plt
# import seaborn as sns
# from sklearn.preprocessing import MinMaxScaler

# from sklearn.metrics import accuracy_score, precision_score, recall_score, 
# f1_score, classification_report, confusion_matrix, precision_recall_curve, roc_curve

# # import dataset
# df_full = pd.read_csv('creditcard.csv')
# df_full.head(5)
# # count no. of samples for each class in this case we have 2 classes 
# print(df_full.Class.value_counts())

# # obviosly we have highly unbalance ddatasets
# # its easier to sort datatset by class for startified sampling 
# df_full.sort_values(by='Class', ascending=False , inplace=True)

# # drop whole time col
# df_full.drop('Time', axis=1, inplace=True)
# # assign 1st 3000 samples to new df
# df_sample = df_full.iloc[:3000, :]
# # count no. of samples for each class again in this case we have 2 classes
# print(df_sample.Class.value_counts())
# shuffle_df = shuffle(df_sample,random_state=42)
# # split dataset into 2 dataframes test n train 
# df_train = shuffle_df.iloc[0:2400]
# df_test = shuffle_df.iloc[2400:]
# # split each df into features and labels
# train_feature = np.array(df_train.values[:,0:29])
# train_label = np.array(df_train.values[:,-1])
# test_feature = np.array(df_test.values[:,0:29])
# test_label = np.array(df_test.values[:,-1])

# # print size of train df should be 2400x9
# print(train_feature.shape)
# # print size of test df should be 2400x1
# print(train_label.shape)

# # standardize features col to inc training speed 
# scaler = MinMaxScaler()
# scaler.fit(train_feature)
# train_feature_trans = scaler.transform(train_feature)
# test_feature_trans = scaler.transform(test_feature)

# # a funct to plot learning curves
# def show_train_history(train_history, train, validation):
#     plt.plot(train_history.history[train])
#     plt.plot(train_history.history[validation])
#     plt.title('Train History')
#     plt.ylabel(train)
#     plt.xlabel('Epoch')
#     plt.legend(['train', 'validation'], loc='best')
#     plt.show()

# # constructing cnn and training phase
# # select type of model
# model = Sequential()
# # add 2nd dense layers with 200 neurons units and kelu activation function and uniform weight initialization
# model.add(Dense(units=200,  
#                 input_dim=29 , 
#                 kernel_initializer='uniform', 
#                 activation='relu',))

# # add dropout to prevent overfitting
# model.add(Dropout(0.5))
# # add output layer with 1 neuron unit and sigmoid activation function for binary classification 
# model.add(Dense(units=1, 
#                 kernel_initializer='uniform', 
#                 activation='sigmoid'))

# # print model summary 
# print(model.summary())

# # Configure the learning process by selecting 'Binary crossentropy' as a loss
# # 'Adam' as an optimization function, and to optimize the 'Accuracy metric'
# model.compile(loss='binary crossentropy', optimizer='adam',
#     metrics=['accuracy'])

# # Fit the model by pass using 'train_feature_trans' as input for X, 'train_label' as label
# # number of epochs = 200 and batch size = 500
# train_history = model.fit(x=train_feature_trans, y=train_label,
#                           epochs=200, batch_size=500,
#                           validation_split=0.8, verbose=2)

# # print accuracy curves for training and validation sets 
# show_train_history(train_history, 'acc', 'val_acc')
# # print loss curves for training and validation sets
# show_train_history(train_history, 'loss', 'val_loss')
# # evaluation phase 
# # use testing set to evaluate model performance
# scores = model.evaluate(test_feature_trans , test_label)
# # print accuracy
# print('\n')
# print('accuracy=', scores[1])
# prediction = model.predict_classes(test_feature_trans)


# df_ans = pd.DataFrame({'Real class': test_label})
# df_ans['Prediction'] = prediction
# df_ans['Prediction'].value_counts()
# df_ans['Real class'].value_counts()

# cols = ['Real_class_1', 'Real_class_0']  #gold standard
# rows = ['Predicted_class_1', 'Predicted_class_0']  #(diagnostic tool) our prediction
# # Assuming df_ans has columns 'Prediction' and 'Real Class' (or 'Real Classes')
# # Fixing the inconsistent column names and completing the conditions

# B1P1 = len(df_ans[(df_ans['Prediction'] == df_ans['Real Class']) & (df_ans['Real Class'] == 1)])
# B1P0 = len(df_ans[(df_ans['Prediction'] != df_ans['Real Class']) & (df_ans['Real Class'] == 1)])
# B0P1 = len(df_ans[(df_ans['Prediction'] != df_ans['Real Class']) & (df_ans['Real Class'] == 0)])
# B0P0 = len(df_ans[(df_ans['Prediction'] == df_ans['Real Class']) & (df_ans['Real Class'] == 0)])

# # Create confusion matrix
# conf = np.array([[B1P1, B0P1], [B1P0, B0P0]])

# # Create DataFrame for heatmap
# df_cm = pd.DataFrame(conf, columns=[i for i in cols]  , index=[i for i in rows])

# # Plot heatmap
# f, ax = plt.subplots(figsize=(5, 5))
# sns.heatmap(df_cm, annot=True, ax=ax, fmt='d')
# plt.show()

# # Make x label be on top (common in textbooks)
# ax.xaxis.set_tick_position('top')
# ax.xaxis.set_label_position('top')

# # G = gold standard; P = prediction
# print('G1P1:', conf[0][0])
# print('G0P1:', conf[0][1])
# print('G1P0:', conf[1][0])
# print('G0P0:', conf[1][1])
# print('---')
# print('Sensitivity: ', sen)
# print('Specificity: ', spe)
# print('False positive rate: ', false_positive_rate)
# print('False negative rate: ', false_negative_rate)

# model_efficacy(conf)


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings("ignore")

from sklearn.utils import shuffle
from sklearn.preprocessing import MinMaxScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, log_loss

# =========================
# LOAD DATA
# =========================
df_full = pd.read_csv('creditcard_synthetic.csv')

print("Full dataset class distribution:")
print(df_full.Class.value_counts())

df_full.sort_values(by='Class', ascending=False, inplace=True)

if 'Time' in df_full.columns:
    df_full.drop('Time', axis=1, inplace=True)

# Use all available data (600 rows)
df_sample = df_full.copy()   # Changed: use all data

print("\nSample class distribution:")
print(df_sample.Class.value_counts())

shuffle_df = shuffle(df_sample, random_state=42)

# =========================
# DYNAMIC TRAIN/TEST SPLIT (FIXED)
# =========================
test_size = 120
train_size = len(shuffle_df) - test_size

df_train = shuffle_df.iloc[:train_size]
df_test  = shuffle_df.iloc[train_size:]

X_train = df_train.iloc[:, :-1].values
y_train = df_train.iloc[:, -1].values
X_test  = df_test.iloc[:, :-1].values
y_test  = df_test.iloc[:, -1].values

print(f"Train shape: {X_train.shape}")
print(f"Test shape : {X_test.shape}")

# =========================
# SCALING
# =========================
scaler = MinMaxScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled  = scaler.transform(X_test)

# =========================
# MODEL + HISTORY TRACKING
# =========================
model = MLPClassifier(
    hidden_layer_sizes=(200,),
    activation='relu',
    solver='adam',
    max_iter=1,
    random_state=42,
    warm_start=True,
    verbose=False
)

epochs = 200
train_acc = []
val_acc = []
train_loss = []
val_loss = []

print(f"\nTraining {epochs} epochs...\n")

for epoch in range(epochs):
    model.fit(X_train_scaled, y_train)
    
    train_prob = model.predict_proba(X_train_scaled)
    val_prob = model.predict_proba(X_test_scaled)
    
    train_pred = (train_prob[:, 1] > 0.5).astype(int)
    val_pred = (val_prob[:, 1] > 0.5).astype(int)
    
    t_acc = accuracy_score(y_train, train_pred)
    v_acc = accuracy_score(y_test, val_pred)
    t_loss = log_loss(y_train, train_prob)
    v_loss = log_loss(y_test, val_prob)
    
    train_acc.append(t_acc)
    val_acc.append(v_acc)
    train_loss.append(t_loss)
    val_loss.append(v_loss)
    
    if epoch % 50 == 0 or epoch == epochs-1:
        print(f"Epoch {epoch+1:3d}/{epochs} | "
              f"Train Acc: {t_acc:.4f} | Val Acc: {v_acc:.4f}")

# =========================
# 1. ACCURACY CURVE
# =========================
plt.figure(figsize=(10, 6))
plt.plot(train_acc, label='train', color='blue')
plt.plot(val_acc, label='validation', color='orange')
plt.title('Train History')
plt.ylabel('acc')
plt.xlabel('Epoch')
plt.legend(loc='best')
plt.grid(True, alpha=0.3)
plt.ylim(0.5, 1.05)
plt.show()

# =========================
# 2. LOSS CURVE
# =========================
plt.figure(figsize=(10, 6))
plt.plot(train_loss, label='train', color='blue')
plt.plot(val_loss, label='validation', color='orange')
plt.title('Train History')
plt.ylabel('loss')
plt.xlabel('Epoch')
plt.legend(loc='best')
plt.grid(True, alpha=0.3)
plt.show()

# =========================
# 3. CONFUSION MATRIX
# =========================
final_pred = model.predict(X_test_scaled)
cm = confusion_matrix(y_test, final_pred)

plt.figure(figsize=(6, 5))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
            xticklabels=['Pred 0', 'Pred 1'],
            yticklabels=['Actual 0', 'Actual 1'])
plt.title("Confusion Matrix")
plt.ylabel('Actual')
plt.xlabel('Predicted')
plt.show()

# =========================
# METRICS
# =========================
TN, FP, FN, TP = cm.ravel()
accuracy = accuracy_score(y_test, final_pred)
sensitivity = TP / (TP + FN) if (TP + FN) != 0 else 0
specificity = TN / (TN + FP) if (TN + FP) != 0 else 0

print("\n=== Final Results ===")
print("Confusion Matrix:\n", cm)
print(f"Accuracy     : {accuracy:.4f}")
print(f"Sensitivity  : {sensitivity:.4f}")
print(f"Specificity  : {specificity:.4f}")