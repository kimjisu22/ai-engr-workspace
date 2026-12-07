# 판다스 라이브러리 불러오기
import pandas as pd

# seaborn -> 파이썬의 대표적인 시각화 도구
# Matplotlib을 기반으로 구축되었고 통계 그래프 생성을 단순화하는것을 목표로 함. 복잡한 시각화를 쉽게 생성이 가능
import seaborn as sns #matploylib(시각화할때) #t_data = sns.load_dataset('titanic') 이거랑 짝꿍 sns는 별명

# 판다스의 기본 설정을 변경하겠다는 함수
# pd.set_option(’display.max_columns’, n(최대 열 수 조절할 값))
# 디스플레이 옵션을 설정할 수 있는 함수. 최대 열 수를 조절하는 세팅 None을 입력하면 무제한으로 원하는 숫자를 입력하면 그 숫자만큼 최대 열 수를 조절할 수 있다.
pd.set_option('display.max_columns', None)

# seaborn라이브러리에서 제공하는 titanic데이터 불러오기
# t_data(불러온 파일을 담을 변수) = sns.load_dataset('불러올 파일')
t_data = sns.load_dataset('titanic')

# 엑셀 파일 저장하는 함수 df.to_excel(’파일명’, 인덱스저장여부)
# t_data(불러온 파일을 담을 변수)엑셀파일을 't_data.xlsx'의 이름으로 저장하는데 인덱스는 제외하고 저장한다.
# df.to_excel(’output.xlsx, index=False) → 인덱스 제외하고 저장
# df.to_excel(’output.xlsx, index=True) → 인덱스 포함해서 저장
t_data.to_excel('t_data.xlsx', index=False)

# print(type(출력할 변수명))
# 변수의 자료형을 출력
# t_data 변수의 자료형을 출력한다.
# print(type(t_data))

# t_data의 상위 5개 행만 출력
# 불러온 데이터에서 앞부분의 데이터를 보여줌
# 괄호안에 숫자를 넣으면 숫자만큼의 줄의 정보를 보여준다.
print(t_data.head())

# 데이터에 대한 전반적인 정보를 출력(행과 열의 크기, 컬럼명, 컬럼을 구성하는 값의 자료 등)
print(t_data.info())
# exit() # 위 줄까지만 실행하고 실행하지 않음

# one-hot을 만들 때 pd.get_dummies 사용하면 됨.
# 원핫인코딩
#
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
df_2 = t_data[(t_data['survived']==1)& (t_data['age']>=30)] # 나이가 30살 이상이고 살아남은 사람
print(len(df_0), len(df_1), len(df_2))

# concat : data frame 끼리 붙이기
# axis 0/1 차이점 확인해볼것
df = pd.concat([t_data, pclass_one_hot], axis=1) # pd.concat 합치기. 옆으로 합치기 axis=1이니까 열을 기준으로 합쳐라
print(df.tail())
df=t_data.drop(['deck','age','embark_town','alive', 'class'],axis=1) #불필요 중복되는 컬럼 [컬럼 아니면 로우 이름] 삭제하자 행방향으로 삭제 컬럼방향으로 삭제하겠다(axis=1)
# df=t_data.drop(['deck','age','embark_town','alive', 'class'],axis=1, inplace=True) # inplace는 키데이터로부터 자기자신한테 넣는다 #복사본따위는 만들지 않고 직접수정하겠다(inplace=True) # 원본은 그대로 두고 복사본을 하나 만들어서 데이터프레임을 만들어서 수정하겠다?
# df의 embarked(선박위치) 가 null 인거 필터링
print(df[(df['embarked'].isnull())]) # 61, 829 2개의 데이터 누락이라 넣자 #결측치 확인
# 최빈도 (embarked: S,Q,C)의 클래스를 비어있는 61, 829 번에 입력
print(len(df[(df['embarked']=='S')]), len(df[(df['embarked']=='Q')]), # 결측치 채우기 하려고 # S항구에서 탄 사람이 몇 명인지? Q항구에서 탄 사람이 몇 명인지? C항구에서 탄 사람이 몇 명인지?
      len(df[(df['embarked']=='C')]))

df.loc[[61, 829], 'embarked'] = 'S' # 명확하게 어디 위치에 데이터가 들어간다 loc # 61번째행과 829번째행, embarked열을 s로 바꾸겠다
print(df[(df['embarked'].isnull())]) # None 빈배열로 반환  # 결측치가 잘 메꾸어졌는지 확인-> 빈배열인걸 확인되면 잘 메꾸어진거야


# 여러분이 나중에 sex, who 컬럼의 값에 따라 str ==> int로 변경
"""
for idx, val in enumerate(df['who']): 
    if val == 'man': df['who_int'] = 0
    if val == 'woman': df['who_int'] = 1
    if val == 'child': df['who_int'] = 2
"""
# 데이터 날리기
df.drop(['sex', 'who', 'embarked'], axis=1, inplace=True) # 직접수정할거야(inplace=True) 열기준으로(axis=1) 삭제할거야(df.drop)
print(df.head()) #맨위에 5줄만 볼거야

# exit()
# embarked <-- 카테고리니깐 원-핫으로 변경해서 입력 데이터로 사용해 볼 것
# 학습 데이터 준비 #==> 우리는 지금 지도학습으로 생존여부를 판단하고자 함. 그래서 x와 y로 구분지어놓음
# GT -> 정답값

x = df.loc[:, 'pclass':'alone'] #입력데이터 loc사용 #첫번째줄부터 마지막줄까지 몽땅가져와(:)(세로줄 전체) #pclass라는 칸부터 alone이라는 칸까지 사이에 있는것들만 쏙 골라내
y = df['survived'] #출력데이터 # survived라고 붙은 열만 쏙 골라서 뽑아와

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
# print(x_pred[0:10[]) #[0,0,1,0,1]
# print(y_pred[0:10[]) #[1,0,1,1,1]

# 학습된 모델 파라미터로 추론 및 10개 데이터 확인
y_pred = svm_model.predict(x_test)
# print(y_pred[0:10]) #[0,0,0...0]으로 예측 (잘맞추었는지 10개를 맞춰보자고 예측 00이면 tp 01이면 fp)
# print(y_test[0:10]) #[1,0,0,1,1...0]으로 예측

# 22페이지에 보면 성능평가
from sklearn import metrics #matics구하고 import한거
svm_matrix = metrics.confusion_matrix(y_test, y_pred)
print(svm_matrix)
print(metrics.classification_report(y_test, y_pred))


# 데이터
# df.loc[:, 'sex'] : 결과가 Series(한 줄짜리 데이터)로 나옵니다.
# df.loc[:, ['sex']] : 결과가 DataFrame(표 형태)으로 나옵니다.
# df.loc[:, ['sex', 'class']] : 여러 개를 가져올 땐 반드시 **목록(리스트)**으로 묶어줘야 "이게 내가 가져올 열들의 리스트야!"라고 컴퓨터가 알아듣거든요.