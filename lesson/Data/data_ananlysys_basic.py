# 판다스 라이브러리 불러오기
import pandas as pd
# 판다스의 기본 설정을 변경하겠다는 함수.
# - pd.set_option(’display.max_columns’, n(최대 열 수 조절할 값))
# - 디스플레이 옵션을 설정할 수 있는 함수. 최대 열 수를 조절하는 세팅 None을 입력하면 무제한으로 원하는 숫자를 입력하면 그 숫자만큼 최대 열 수를 조절할 수 있다.
# 최대 열 수를 무제한으로 조절하겠다.
pd.set_option('display.max_columns', None)
# - pd.set_option(’display.max_rows’, n(최대 행 수 조절할 값))
# - 디스플레이 옵션을 설정할 수 있는 함수. 최대 행 수를 조절하는 세팅 None을 입력하면 무제한으로 원하는 숫자를 입력하면 그 숫자만큼 최대 행 수를 조절할 수 있다.
# 최대 행수를 무제한으로 조절하겠다.
pd.set_option('display.max_rows', None)

# 판다스 라이브러리 불러오기. 데이터를 시각화할 때 사용하는 라이브러리 Seaborn
import seaborn as sns
# 데이터를 불러오는 함수
# seaborn에서 제공하는 'mpg'데이터 불러오기 # seaborn에서 제공하는 mpg데이터셋은 자동차연비 정보를 담고 있다.
df = sns.load_dataset('mpg')
# df의 5개 행만 출력
print(df.head())
# 이건 아마 주석인 거 같은데...?
# mpg: 연비, cylinders: 실린더 수, displacement: 배기량, horsepower: 출력, weight: 차중
# mpg cylinders displacement horsepower weight
# acceleration: 가속능력, model_year: 출시년도, orgin: 제조국, name: 모델명
# acceleration model_year origin name

# mpg.csv 파일 불러오기
# csv파일은 comma-separated values의 약자로 데이터 값을 쉼표로 구분하는 텍스트 파일 판다스의 read_csv()함수를 사용하면 데이터프레임 형식으로 쉽게 불러 올 수 있음
# header=None
# - 판다스는 기본적으로 csv파일의 첫 줄은 무조건 제목일거라고 가정한다.
# - 그러나 header=None옵션을 넣으면 컴퓨터가 알아서 자동으로 열 이름을 숫자로 부여한다.(이름표가 없기 때문에)
# - 특정 행을 열 이름으로 사용하고 싶다면 header = (이름표를 붙이고 싶은)열 이름으로 사용하고 싶은 행의 인덱스 번호
df = pd.read_csv('D:/ai-engr-workspace/Data/auto-mpg.csv', header=None)
# df의 5개 행만 출력
print(df.head())

# 컬럼 이름표 붙이기
df.columns = ['mpg','cylinders', 'displacement',  'horsepower', 'weight',
              'acceleration', 'model_year', 'origin', 'name']
print(df.head())
# print(df.tail(3))
print(df.shape) #연비를 예측하는 Linear Regression 모델 만들어 보세요. //
# nn.Linear(8, 1) ==> 연비는 정답 값(mpg->gt) ==> (398x8) ==> (398x8) matmul (8x1)
df.info()
# 2. 데이터 요약 정보 확인하기
# 데이터프레임의 기술 통계 정보 요약 describe()
# 산술데이터를갖는열에대한주요기술통계정보(평균,표준편차, 최소/최대/중간값등)를요약해서 출력한다.
# 산술데이터가 아닌 열에 대한 정보도 보고 싶을 때 include='all'
print(df.describe(include='all')) # include: all, number, str

# 3. count, value_counts
# print(df['mpg'].count())
# 데이터프레임내 특정 열에 데이터가 몇 개 들어있는지 확인
# -> 딕셔너리 구조에서 값을 꺼내오는 것과 비슷
# -> 컬럼 이름에 공백이나 특수문자가 있어도 에러가 나지 않음
# df.mpg.count()
# -> 객체의 속성에 접근하는 방식
# -> 럴럼 이름에 공백이 있으면 사용할 수 없음
print(df['mpg'].count(), df.mpg.count())
# 마침표를 사용하는 속성접근 방식
# - value_counts()에서 따로 적어주지 않으면 기본값으로 동작한다.
# - **의미:** "비어있는 값은 무시하고, **값이 있는 것들만** 세어라."
print(df['origin'].value_counts()) # value counts => dropna 옵션
# uci 에서는 누락 데이터 없음

# 데이터 시각화 라이브러리 seaborn 불러오기
import seaborn as sns
# 데이터를 불러오는 함수
titanic = sns.load_dataset('titanic')
# titanic데이터 셋의 전반적인 요약 정보를 불러오기(열의 크기, 컬럼명, 결측치, 데이터타입, 메모리사용량)
print(titanic.info())
# print(데이터셋명['선택한 컬럼명'].value_counts()) .value_counts()-> .각 항목이 몇번 등장했는지 세어서 내림차순으로 보여준다.
# 데이터 프레임내 특정 열에 데이터가 몇 개 들어있는지 확인
# deck컬럼이 비어있는 경우가 많아서 중요하기 때문에
print(titanic['deck'].value_counts()) #dropna=True default
# 데이터가 비어있는 것도 개수를 세어라(dropna=True)
# 만약 dropna=True이면 비어있는 값은 무시하고 값이 있는 것들만 세어라
print(titanic['deck'].value_counts(dropna=False))

# value counts group화 느낌. --> 남자, 여자 생존 여부 그룹
# - survived 와 sex컬럼을 한꺼번에 묶어서 카운트 하는 코드
# - 생존여부와 성별 컬럼의 개수를 세는데 비어있는 곳도 개수를 세라
# - `value_counts(dropna=False):`비어있는것도 개수를 세라
print(titanic[['survived', 'sex']].value_counts(dropna=False))
# Boolean Filtering에서 한번 더 언급

# 4.통계함수(mean, median, etc.)
# print(df.mean(include='number'))
# 연비(mpg)와 차의 무게(weight)의 각각의 평균값 출력
print(df[['mpg', 'weight']].mean())
# 연비(mpg)와 차의 무게(weight)의 각각의 중간값 출력
print(df[['mpg', 'weight']].median())

# median filter / selected sort algorithm 구현해보기.

# 선택정렬 구현하기 위해 함수를 정의
# pip install opencv-python 설치하기
def select_sort(in_data):
    pass
# - 메디안 필터를 처리하는 함수
# - 3x3으로 영역을 잘라와서 방금 위에 만든 함수(def select_sort)에 집어넣어 처리하라
def median_filter(in_img):
    select_sort(in_img[0:3, 0:3])
    pass
# **OpenCV**(Open Source Computer Vision Library)
# - **이미지 처리 라이브러리**를 파이썬으로 불러오는 명령어
# - 이미지를 단순한 그림 파일이 아니라, 숫자로 이루어진 행렬(Matrix)로 다루기 위해서
# - 이미지 읽기(cv2.imread): 배열로 가지고 온다
# - 색상변환**(cv2.cvtColor)**: 컬러 사진을 흑백(GrayScale)으로 바꾼다.
# - 이미지 보여주기(cv2.imshow): 필터를 적용한 결과가 어떻게 변했는지 화면에 창을 띄워 확인
# - 패딩처리(cv2.copyMakeBorder): 가장자리 비어있는 공간'을 0이나 주변 값으로 채워주는 기능을 제공

import cv2
# - 이미지 읽어오는 코드
# - 이미지를 읽어서 담을 변수명 =cv.imread(”이미지가 있는 경로”)
noise_img = cv2.imread("D:/ai-engr-workspace/Data/saltandpepperlena-300x300.jpg")

# - 읽어온 이미지 타입과 크기를 출력
# - type을 찍어보면
#     - <class 'numpy.ndarray'>
#     - 이건 넘파이 행렬
# - shape: 세로높이(행), 가로너비(열), 이미지의 색상 채널 수(3이어서 BGR)
#     - BGR인 이유
#         - OpenCV가 BGR순서로 읽어오기 때문에
#         - 300x300 크기의 숫자 판이 **3장 겹쳐져 있는 셈(3개 층)**
print(type(noise_img), noise_img.shape)
# - 컬러이미지를 흑백이미지로 변환하는 코드
# - 흑백으로 변환된 결과를 담을 변수 = 이미지의 색상 공간(Color Space)을 변경하는 함수(변환할 원본 이미지, BGR 컬러 체계를 GRAY(흑백) 체계로 바꿔라"라는 구체적인 명령 옵션)
# - 흑백으로 바꾸는 이유
#     - 데이터가 단순화되지 않고(숫자가 b,g,r로 한 묶음, 흑백은 0~255사이의 숫자 1개로 표현됨)
#     - 연산속도가 훨씬 빠름(300x300크기의 사진일 때 흑백은 300x300만 계산하면 되나 컬러는 300x300x3의 숫자를 계산해야함
#     - 노이즈 제거 효율
#         - 솔트 앤 페퍼 노이즈는 색상보다는 밝기변화의 문제이므로 흑백 상태에서 중간값을 찾아야함
#
# 변환 후에 shape 차이는 변환전에는 3개의 층이 있었다면 변환 후에는 층이 하나로 합쳐짐
#
# - **변환 전 (`noise_img.shape`)**: `(300, 300, 3)` ➔ 3개의 층이 있음.
# - **변환 후 (`input_img.shape`)**: `(300, 300)` ➔ 층이 하나로 합쳐짐.
input_img = cv2.cvtColor(noise_img, cv2.COLOR_BGR2GRAY)

# - **`cv2.imshow()`**: **im**age **show**의 약자로, 이미지를 화면에 표시하라
# - **`"noise_img"`**: 이미지가 나타날 **윈도우 창의 제목**
# - **`noise_img`**: 화면에 보여줄 이미지 데이터(변수)
# 사용하는 이유
# - 흑백 변환이 잘 되었는지 확인
# - 필터를 적용하기 전과 후의 결과를 비교하려고
filter_img = median_filter(input_img)

# - 흑백으로 변환된 이미지의 **세로 크기와 가로 크기**를 출력하라는 명령
# - 출력 결과
#     - **컬러 이미지 (`noise_img`)**: `(300, 300, 3)` ➔ 세로, 가로, **색상 채널(BGR)**
#     - **흑백 이미지 (`input_img`)**: `(300, 300)` ➔ 세로, 가로
#     - `cv2.cvtColor`를 통해 3장(B, G, R)의 색상 판을 1장(Gray)의 밝기 판으로 합쳤기 때문에, 마지막에 있던 '3'이라는 숫자가 사라진 것
print(input_img.shape)

# - **`cv2.imshow()`**: **im**age **show**의 약자로, 이미지를 화면에 표시하라
# - **`"noise_img"`**: 이미지가 나타날 **윈도우 창의 제목**
# - **`noise_img`**: 화면에 보여줄 이미지 데이터(변수)
#
# 사용하는 이유
#
# - 흑백 변환이 잘 되었는지 확인
# - 필터를 적용하기 전과 후의 결과를 비교하려고
cv2.imshow("noise_img", noise_img)

# - 사용자가 키보드의 아무키나 누를 때까지 화면을 유지하는 코드
# - 괄호안이 비어있으므로 사용자가 키를 누를 때까지 **무한정** 기다림
# - 괄호안에 숫자를 넣으면 그 시간만큼 기다렸다가 자동으로 다음 코드로 넘어간다
#     - 1000=1초
# - 항상 cv2.imshow 바로 다음에 위치 해야 함
# - 노이즈가 잘 제거됐는지 확인하려고 사용
cv2.waitKey()

# 05.12
# 연비의 표준편차를 출력
print(df['mpg'].std())
# 지금부터 나오는 내용은 연비(mpg)와 무게(weight) 사이의 상관관계야"라고 미리 제목을 달아주기 위해
print("correlation between mpg and weight")
# 데이터 프레임 중에서 연비(mpg)와 차의 무게(weight)열만 가지고 와서 뽑아낸 데이터들끼리 서로 얼마나 관련이 있는지 계산하는데 상관관계를 계산하는 여러 수학적 방법 중 '켄달(Kendall) 방식'을 사용하라
print(df[['mpg', 'weight']].corr(method='kendall'))
# 지금부터 나오는 내용은 무게(weight)와 배기량(displacement)사이의 상관관계야"라고 미리 제목을 달아주기 위해
print("correlation between weight and displacement")
# - 괄호안에 아무것도 적지 않으면 피어슨 상관계수를 사용한다는 의미
# - 피어슨 상관계수
#     - 직선(Linear) 형태로 얼마나 밀접하게 붙어있는가
#     - 예시로 **무게가 10% 늘 때 배기량도 똑같이 10% 늘어나는가?** 처럼 숫자 값의 비례 관계를 직접 계산
#     - 자동차 공학적으로 무게(weight)와 배기량(displacement)은 거의 정비례 관계(직선 모양)이기 때문에, 굳이 순위를 따지는 켄달을 쓰지 않고 기본형인 피어슨만 써도 결과가 아주 명확하게 나오기 때문에 이번에는 kendall이 아닌 피어슨을 사용함
#     - kendall은 순위, 피어슨은 직선(정비례)
print(df[['weight', 'displacement']].corr())
# horsepower, name 열을 지워라(axis=1) inplace=True(원본 데이터프레임을 즉시 수정해라)
df.drop(['horsepower','name'],axis=1, inplace=True)
# 연비(mpg)와 모든 항목(all features) 사이의 상관관계
print('correlation between mpg and all features')
# 연비와 가장 관련이 깊은 것을 pearson방식으로 점수를 매겨라
print(df.corrwith(df['mpg'], method='pearson'))

