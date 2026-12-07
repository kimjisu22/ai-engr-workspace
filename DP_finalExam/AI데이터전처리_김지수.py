import pandas as pd
import seaborn as sns
import math

# df = pd.read_csv("D:/ai-engr-workspace/finalExam/pokemon/Pokemon.csv")
# print(df.head())
# print(df.info())

# 1. Attack컬럼의 값을 기준으로 내림차순정렬 했을 때 상위 400위까지 포켓몬들과
# 401~800위 까지의 포켓몬들에서 전설포켓몬(Legendary컬럼)의 숫자 차이를 구하시오.
# attack = df.sort_values(by='Attack', ascending=False)
# attack_sort = attack[:400]
# # print(attack_sort)
#
# legend = attack[401:801]
# # print(legend)
#
# result = attack_sort - legend
# print(result)

# # 2. Type1 컬럼의 속성이 Fire인 포켓몬들의 Attack의 평균 이상인 Water속성의 포켓몬 수를 구하시오.
# water= df.groupby('Type 1')['Total'].mean().sort_values(ascending=False).index[2]
# print(len(water))

# 3. 마케팅 응답 고객들의 나이를 10살 단위로 변환했을 때, 가장 많은 인원을 가진 "나이대와 인원 수"를 도출하시오.
# (10살 단위 변환 예: (0~9: 0, 10~19: 10, 20~29: 20))

df = pd.read_csv("D:/ai-engr-workspace/finalExam/bank/bank.csv")
# 나이대
# ages = (df.age//10 *10).value_counts().index[0]
# print("가장 많은 인원을 가진 나이대: ",ages)
# len_ages = (df.age//10 * 10).value_counts().values[0]
# print("가장 많은 인원을 가진 나이대의 인원수",len_ages)

# 4. 나이가 25살 이상 29살 미만인 응답 고객들 중 housing컬럼의 값이 yes인 고객의 수는 몇 명?
# housing_yes = len(df[(df['age']>=25) & (df['age']<29) & (df['housing']=='yes')])
# print(housing_yes)

# 5. balance 컬럼값들의 평균값 이상을 가지는 데이터를 index값을 기준으로 내림차순 정렬했을 때 상위 100개 데이터의 balance 값의 평균
# balance_mean = df[df.balance >= df.balance.mean()].sort_index(ascending=False).head(100).balance.mean()
# print(balance_mean)

# 6. 가장 많이 마케팅(전화)을 집행했던 날짜는 언제인가? (데이터 그대로 일(숫자),달(영문)으로 표기)
# concat 컬럼의 값이 "telephone"이거나 "cellular"인 데이터에서 추출할 것
# df[['day','month']].value_counts()
# max_marketing = df[['day','month']].value_counts().index[0]
# print(max_marketing)

# 7. age와 balance 컬럼 간의 상관계수를 구하시오.
rs_age = df['age'].corr(df['age'])
rs_bal = df['balance'].corr(df['balance'])
rs_age_bal = df['age'].corr(df['balance'])
print(rs_age)
print(rs_bal)
print(rs_age_bal)

# 8~10번 stroke.csv파일 사용
# 8. 성별이 Male인 환자들의 age 평균 값을 구하시오.
df = pd.read_csv("D:/ai-engr-workspace/finalExam/stroke/healthcare-dataset-stroke-data.csv")
# age_mean = (df['gender'] == 'Male').mean()
# print(age_mean)

# 9.bmi컬럼의 결측치를 bmi컬럼의 결측치를 제외한 나머지 값들의 평균값으로 채웠을 경우 bmi 컬럼의 평균값을 구하시오.
# fill = df['bmi'].fillna(df['bmi'].mean())
# bmi_mean = fill.mean()
# print(fill)
# print("bmi평균값",bmi_mean)

# 10. bmi컬럼의 각 결측치들을 결측치를 가진 환자 나이대(10단위)의 평균 bmi값으로 대체한 후 대체된 bmi 컬럼의 평균 값을 구하시오.
# (10살 단위 변환 예:(0~9: 0, 10~19: 10, 20~29: 20))

