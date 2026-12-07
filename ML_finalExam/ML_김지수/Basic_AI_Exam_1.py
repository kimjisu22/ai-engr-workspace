# Logistic Regression(Binary Classification) 방법을 통하여 스팸메일 여부 판단,
# 시험통과 여부 판단 등과 같은 이진 분류문제를 풀 수 있다.
# 따라서 Logistic Regression 방법을 이용하여 "타이타닉 생존자 여부 판단" 모델을 만들고자 한다.
# 모델 생성 및 평가 코드 작성 후 "Basic_AI_Exam_1.py로 저장하여 제출하시오.

# - training 및 test dataset 분리는 train_test_split이용
# - 타이타닉 데이터 셋: seaborn load_dataset('titanic')이용
# - random_state=42 로 고정하고, 테스트 데이터 셋에 대한 평가 결과(Accuracy)를 적으시오.
import pandas as pd
import seaborn as sns
import torch
import torch.nn as nn
import torch.optim as optim
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
#데이터셋 로드
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
titanic = sns.load_dataset('titanic')
# titanic.to_excel('t_data.xlsx', index=False)

titanic.drop(['deck'], axis=1, inplace=True)
titanic['age'] = titanic['age'].fillna(titanic['age'].mean())

# titanic.to_excel('t_data_age.xlsx', index=False)
# 61 829
titanic.loc[[61, 829], 'embark_town'] = 'Queenstown'
# titanic.to_excel('t_data.xlsx', index=False)

titanic.drop(['embarked','fare','sibsp','parch','alive','class'], axis=1, inplace=True)
print(titanic.head())
print(titanic.info())

# x = titanic.loc[:, 'pclass':'alone'] #입력데이터 loc사용 #첫번째줄부터 마지막줄까지 몽땅가져와(:)(세로줄 전체) #pclass라는 칸부터 alone이라는 칸까지 사이에 있는것들만 쏙 골라내
# y = titanic['survived'] #출력데이터 # survived라고 붙은 열만 쏙 골라서 뽑아와

# 원핫인코딩
sex_one_hot = pd.get_dummies(titanic.sex)
print(sex_one_hot.head())

titanic = pd.get_dummies(titanic, columns = ['sex','pclass','who','embark_town'])
print(titanic.head())
x_train, x_test, y_train, y_test = train_test_split(titanic.drop('survived',axis=1),titanic.survived,test_size=0.2, random_state=42)
print(y_test.head())
from sklearn.svm import SVC
svm_model = SVC(kernel='rbf', C=100, gamma=100.0)
svm_model.fit(x_train, y_train)
y_pred = svm_model.predict(x_test)

from sklearn import metrics #matics구하고 import한거
svm_matrix = metrics.confusion_matrix(y_test, y_pred)
print(svm_matrix)
print(metrics.classification_report(y_test, y_pred))

all = sum(sum(svm_matrix))
print(all)

correct = svm_matrix[0][0] + svm_matrix[1][1]
accuracy = correct / all
print(f'Accuracy:{accuracy:.4f}')