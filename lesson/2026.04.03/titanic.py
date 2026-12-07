import pandas as pd
import seaborn as sns #matploylib(시각화할때) #t_data = sns.load_dataset('titanic') 이거랑 짝꿍 sns는 별명

from check_setting_env import df

pd.set_option('display.max_columns', None) #... 다 펼치고 싶을 때 안보이는 컬럼 보려고 # 'display.max_columns'->보여줄 최대행수 # None->최대행수를 조절 None이면 무제한 숫자를 넣으면 최대행수 조절이 가능
t_data = sns.load_dataset('titanic') # import seaborn as sns 이거랑 짝꿍 # seaborn(sns)에 있는 titanic 데이터를 불러와서 t_data에 저장 # load_dataset으로 데이터를 불러오기
# print(type(t_data))
print(t_data.head()) # 상위 5개 행만 출력해줘 괄호안에 비워놓으면 디폴트값이 5라서 5개 행
print(t_data.info()) # 파일 그러니까 데이터에 대한 전반적인 정보를 출력해줘(행과 열의 크기, 컬럼명, 컬럼을 구성하는 값의 자료 등)
# exit() # 에러발생하면 이걸로 디버깅하기 위에까지만 실행하고 실행하지 않겠다
# one-hot을 만들 때 pd.get_dummies 사용하면 됨.

# 원핫인코딩
# -> 순서나 크기 비교가 불가능한 범주형(Categorical) 데이터를 컴퓨터가 계산할 수 있도록 숫자로 바꿔주는 아주 대표적인 방법
# 컴퓨터가 숫자로 오해하지 못하게 연속적인 데이터가 아니라는것을 확실히 하기 위해 원핫인코딩을 사용한다? 왜냐하면 컴퓨터는 숫자가 커지면 더 중요하다 아니면 더 커진다라고 오해해서 성별을 수학적으로는 크기 비교가 불가능하니까
# 원핫인코딩은 두가지 방법으로 가능하다
# 사이킷런의 OneHotEncoder 클래스 사용
# pandas 패키지의 get_dummies() 사용

pclass_one_hot = pd.get_dummies(t_data.pclass) # # 객실등급 pclass는 숫자로 보이지만 가짜숫자로 이름이어서 더미로 바꾸기 생존에 중요했던거라 get_dummies를 사용함
print(pclass_one_hot.head())

# Boolean Indexing <-- 중요합니다. 꼭 이해도 하시고 여러 조건을 걸어서 결과 확인해보세요.
# 설명만 했네요.(실습)
# df(대괄호안에 조건을 넣으면 됩니다)
df_0 = t_data[(t_data['survived']==0)] # 살아남지 못했나요?
df_1 = t_data[(t_data['survived']==1)] # 살아남았나요?
# survived == 1 and age >= 30
df_2 = t_data[(t_data['survived']==1)& (t_data['age']>=30)]
print(len(df_0), len(df_1), len(df_2)) # 각각 몇명인지 세어보자

# concat : data frame 끼리 붙이기
# axis 0/1 차이점 확인해볼것
df = pd.concat([t_data, pclass_one_hot], axis=1)
print(df.tail())
df=t_data.drop(['deck','age','embark_town','alive', 'class'],axis=1) #불필요 중복되는 컬럼 [컬럼 아니면 로우 이름] 삭제하자 행방향으로 삭제 컬럼방향으로 삭제하겠다(axis=1)
# df=t_data.drop(['deck','age','embark_town','alive', 'class'],axis=1, inplace=True) # inplace는 키데이터로부터 자기자신한테 넣는다
# df의 embarked(선박위치) 가 null 인거 필터링
print(df[(df['embarked'].isnull())]) # 61, 829 2개의 데이터 누락이라 넣자
# 최빈도 (embarked: S,Q,C)의 클래스를 비어있는 61, 829 번에 입력
print(len(df[(df['embarked']=='S')]), len(df[(df['embarked']=='Q')]),
      len(df[(df['embarked']=='C')]))

# 데이터 값을 바꿀 때 df.loc[]='' -> df.loc[행, 열] = 바꿀 값 =>이거 내가 구글링 지피티한테 물음
# 여기서는 61번째 행, 829번째 행을 선택하고 embarked 열을 선택해서 S라는 값으로 바꾼다 => 이거 내가 구글링 지피티한테 물음
df.loc[[61, 829], 'embarked'] = 'S' # 명확하게 어디 위치에 데이터가 들어간다 loc
print(df[(df['embarked'].isnull())]) # None 빈배열로 반환


# 여러분이 나중에 sex, who 컬럼의 값에 따라 str ==> int로 변경
"""
for idx, val in enumerate(df['who']): 
    if val == 'man': df['who_int'] = 0
    if val == 'woman': df['who_int'] = 1
    if val == 'child': df['who_int'] = 2
"""
# 데이터 날리기
df.drop(['sex', 'who', 'embarked'], axis=1, inplace=True) #
print(df.head())

# exit()
# embarked <-- 카테고리니깐 원-핫으로 변경해서 입력 데이터로 사용해 볼 것
# 학습 데이터 준비 #==> 우리는 지금 지도학습으로 생존여부를 판단하고자 함. 그래서 x와 y로 구분지어놓음
# GT -> 정답값

x = df.loc[:, 'pclass':'alone'] #입력데이터 loc사용
y = df['survived'] #출력데이터

# 과제1
# 1.데이터 split을 함수로 구현(기존에 랜덤하게 70%는 train, 30%는 test)
# - tarin_test_split 메서드 처럼 함수의 인자로 몇 %를 테스트 데이터로 할 지 받아서 처리할 것

# 학습 및 평가를 위해 데이터 셋 분리(과제수행함)
from sklearn.model_selection import train_test_split #이거 원래 상단에 있는게 맞긴 함
# pip install scikit-learn 이걸 터미널에서 설치하기
x_train, x_test,y_train,  y_test = train_test_split(x, y, test_size=0.3, random_state=42) #(괄호안 - 입력데이터와, 30%, 실행할때마다 동일한 결과를 가지고 오겠다)
# random state: 42 ==> 0,1,2,3,4,5,7 test:6,8,9 로 주겠다 실행할때마다 결과가 바뀌기 때문에 지정해놓고 사용하는게 낫다
# random state: 77 ==> 1,2,3,4,5,6,7 test:0,8,9
# random seed ==> random state 랜덤값을 고정해서 사용하기 위한 하나의 방법이다
# 모델 선정 및 파라미터 셋팅
from sklearn.svm import SVC #

# 과제
# 2. SVC 커널 변경, C, gamma값 변경 등을 통해 성능 향상 시키기(2-1, 2-2: 필수 345는 옵션)
# 2-1) 입력 데이터 다양화(예: 성별, who 컬럼 등 포함해서 사용해보기)
# 2-2) svm 파라미터 변경
# 2-3) 그래도 잘 안 나온다.. ==> 구글링 해보시기 바랍니다.
# 2-4) kaggle 순위 높은 방법론들 찾아서 github에서 한 번 확인해보고 정리해보기


# 모델 선정 및 파라미터 셋팅
svm_model = SVC(kernel='rbf', C=100, gamma=100.0) #객체생성을위해 생성자를 만드는거 svc모델인자를 만들기위해 기본인자를 셋팅
# 인공지능 모델 학습
svm_model.fit(x_train, y_train) # hyperplane: 도출 생존여부를 잘 판단할 수 있는 경계선을 찾았음

# 과제
# 3. svm_model.predic 결과르 활용하여
# - metrics.confusion_matrix 메서드 직접 구현해보기.
# - metrics.confusion_report 메서드 직접 구현.
# print(x_pred[0:10[) #[0,0,1,0,1]
# print(y_pred[0:10[) #[1,0,1,1,1]

# 학습된 모델 파라미터로 추론 및 10개 데이터 확인
y_pred = svm_model.predict(x_test)
# print(y_pred[0:10]) #[0,0,0...0]으로 예측 (잘맞추었는지 10개를 맞춰보자고 예측 00이면 tp 01이면 fp)
# print(y_test[0:10]) #[1,0,0,1,1...0]으로 예측

# 22페이지에 보면 성능평가
from sklearn import metrics #matics구하고 import한거
svm_matrix = metrics.confusion_matrix(y_test, y_pred)
print(svm_matrix)
print(metrics.classification_report(y_test, y_pred))


