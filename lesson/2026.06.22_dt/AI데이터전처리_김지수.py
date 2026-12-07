import pandas as pd
import seaborn as sns


# 1. Attack컬럼의 값을 기준으로 내림차순정렬 했을 때 상위 400위까지 포켓몬들과
# 401~800위 까지의 포켓몬들에서 전설포켓몬(Legendary컬럼)의 숫자 차이를 구하시오.
# dataframe.sort_values(by='column name', ascending=True/False)

# 2. Type1 컬럼의 속성이 Fire인 포켓몬들의 Attack의 평균 이상인 Water속성의
# 포켓몬 수를 구하시오.

# 3~9 bank.csv사용 데이터는 포르투갈 은행기관의 직접 마케팅 캠페인(전화통화)과 관련된것
# 3. 마케팅 응답 고객들의 나이를 10살 단위로 변환해
# (10살 단위 변환 예: (0~9:0, 10~19: 10, 20~29:20))

# 4. 나이가 25살 이상 29살 미만인 응답 고객들 중 housing컬럼의 값이 yes인 고객의 수는 몇명?

# 5. balance 컬럼값들의 평균값 이상을 가지는 데이터를 ID값을 기준으로 내림차순 정렬했을 때 상위 100개 데이터의 balance값의 평균은 얼마?

# 6. 가장 많이 마케팅(전화)을 집행했던 날짜는 언제인가?(데이터 그대로 일(숫자), 달(영문)으로 표기)
# concat 컬럼의 값이 "telephone"이거나 "callular"인 데이터에서 추출할것

# 7. age와 balance컬럼간의 상관계수를 구하시오.

# 8. (8~10. stroke.csv사용)
# 성별이 male인 환자들의 age평균 값을 구하시오.

# 9. bmi컬럼의 결측치를 bml컬럼의 결측치를 제외한 나머지 값들의 평균값으로 채웠을 경우 bmi컬럼의 평균값을 구하시오.
# 10. bmi컬럼의 각 결측치들을 결측치를 가지 ㄴ환자 나이대(10단위)의 평균 값으로 대체한 후 대체된 bmi 컬럼의 평균값을 구하시오.
# (10살 단위 변환 예 : (0~9: 0, 10~19:10, 20~29:20))

df = pd.read_csv("D:/ai-engr-workspace/finalExam/pokemon/Pokemon.csv")
# print(df.head())
# print(df.info())

# df.loc[df['순위'] <= 10]
attack = df.sort_values(by='Attack', ascending=False)
attack_sort = attack[:400]
print(attack_sort)


legend = attack[401:801]
print(legend)

