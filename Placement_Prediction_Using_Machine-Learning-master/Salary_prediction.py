
import numpy as np
import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn import preprocessing
df = pd.read_csv('Salary_prediction_data.csv')
df = df.loc[:, ~df.columns.str.contains('^Unnamed')]
df.fillna(0,inplace=True)
x=df.drop(['StudentId','salary'],axis=1)
y = df['salary']
le = preprocessing.LabelEncoder()
x['Internship'] = le.fit_transform(x['Internship'])
x['Hackathon'] = le.fit_transform(x['Hackathon'])
x['PlacementStatus']=le.fit_transform(x['PlacementStatus'])
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size = 0.3, random_state = 100)
classify= RandomForestClassifier(n_estimators= 100, criterion="entropy")
classify.fit(x_train, y_train)
ypred=classify.predict(x_test)
from sklearn.metrics import accuracy_score
a=accuracy_score(ypred,y_test)
print(f"Salary Model Accuracy: {a}")
pickle.dump(classify, open('model1.pkl','wb'))
