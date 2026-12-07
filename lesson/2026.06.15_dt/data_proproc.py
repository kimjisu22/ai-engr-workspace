# 데이터 전처리실습 pandas_데이터전처리_0.pdf
import pandas as pd
import seaborn as sns

df = sns.load_dataset('titanic')
"""
1. 결측치 확인 및 조치(ffill/bfill), drop
"""

# df.info()

# p.3 누락데이터 처리
# print(df['deck'].value_counts(dropna=False)) # dropna=True가 원래 기본값
# 모든 열이 Null 인 행이 있으면 True 반환
# ex) survived 열의 모든 값이 null 이면 True
# print(df.head(10).isnull().all())
# print(df.head(10).isnull().any())

# print(df.isnull.sum(axis=0)) # 하나의 열에 Null이 몇 개 있는지 체크 # isnull: 누락데이터면 True를 반환하고 유효한 데이터가 존재하면 False 를 반환
# print(df.isnull.sum(axis=1)) # 한 행에 Null이 몇 개 있는지 체크
print(len(df) - df.count())

# p.4
# drop, dropna, dropna(thresh).. -> 행, 열 삭제
# 기본적으로 null값이 채울 수 없을만큼 많은 경우는 반드시 삭제
# df_drop = df.drop(columns='deck')
# df_drop.info()
# axis는 기본적으로 0
# 결측치(NaN)가 아닌 유효한 데이터가 500개 미만인 열(column)을 삭제
# df_thresh = df.dropna(axis=1, thresh=500)
# 온도 데이터가 20개 들어오는 케이스 23,23.2, 23.4, .... 30.1
# Null이 5개 이상 만들어오는 케이스는 뭔가 문제가 있는거..
# 결측치(NaN)가 아닌 유효한 데이터가 5개 미만인 행(row)을 삭제
# df.dropna(axis=0, thresh=5)
# print(df_thresh.head())
# print(df[df['embarked'].isnull()])
# print(df[df['embark_town'].isnull()])
# df_ffill = df['embark_town']
# print(df_ffill[825:])
"""
# bfill 도 한 번 해보세요.
"""
df_bfill = df['embark']
"""
2. 중복 데이터 처리(duplicated)/drop
"""
df =sns.load_dataset('penguins')
print(df.head())
df.info()
# null인 객체 얼마나 있는지 알려고
print(df.isnull().sum())

# 어떤 행에 null이 있는지 확인하기(drop하려고) => 3번째 339번째 행에 NaN이 존재
print(df.isnull().any(axis=1))
print(df[df.isnull().any(axis=1)])

df_pg = df.drop(index=[3,339], columns='sex')
print(df_pg[df_pg.isnull().any(axis=1)]) # NaN 모두 삭제했으므로 Empty 결과 도출

# p.5 중복 데이터 처리: duplicated()
print(df_pg[df_pg.duplicated()])

print(df_pg[df_pg['body_mass_g'] == df_pg['body_mass_g'].max()])
print(df_pg.tail(2))

# 344번째에 넣기
df_pg.loc[344] = df_pg.loc[237]
print(df_pg.tail(2))
print(df_pg[df_pg.duplicated()])

# drop_duplicate 사용해서 중복 데이터 삭제
df_pg.drop_duplicates(inplace=True)
print(df_pg[df_pg['body_mass_g'] == df_pg['body_mass_g'].max()])

"""
3. 이상치 데이터 확인 및 처리
추가적으로 box plot을 통해서 점검하는것도 좋음
# z-score + box plot 을 통해서 이상치 제거.
"""
# z-score
# 2-sigma 이상/이하인 데이터는 삭제
import numpy as np
print(np.mean(df_pg['body_mass_g']))
print(np.std(df_pg['body_mass_g']))
# mean: 4201.754385964912
# std: 800.781229238452
# 3400~5000 정도의 데이터가 일반적인 데이터로 보면 됨.
def outlier(df, col, z):
    return df[abs((df[col]-np.mean(df_pg[col]))/np.std(df_pg[col])) > z].index

print(df_pg.loc[outlier(df_pg, 'body_mass_g',2)])

"""
4. 단위통일/단위변환, 데이터 타입 결정,
카테고리 변수 필요시 원-핫 인코딩(get-dummies).
정규화
# 
추가적으로 box plot을 통해서 점검하는것도 좋음
# z-score + box plot 을 통해서 이상치 제거.
"""
#
df = pd.read_csv('D:/ai-engr-workspace/Data/auto-mpg.csv', header=None)
# df의 5개 행만 출력
print(df.head())

# 컬럼 이름표 붙이기
df.columns = ['mpg','cylinders', 'displacement',  'horsepower', 'weight',
              'acceleration', 'model_year', 'origin', 'name']

# 단위환산
# mpg(mile per gallon) to kpl(km per liter)
# 1마일 (슬라이드 p.9 참고)
# mpg to kpl = mpg * (1.69../3.78..)
mpg_to_kpl = 1.60934 / 3.78541
df['kpl'] = df['mpg'] * mpg_to_kpl
print(df.head())

# 자료형 확정 - 슬라이드 p.10
print(np.where(df['horsepower']=='?')) # np를 활용하는 방법
df['horsepower'] = df['horsepower'].replace('?', np.nan)
# df.replace({'horsepower':'?'}np.nan, inplace=True) #현재 버전 추천
# df = df.dropna(subset=['horsepower'],axis=0)
# print(df[df['horsepower']=='?')
# df['horsepower']=df['horsepower'].astype('float')
# df.info()
# exit()

# 범주화, 카테고리 원핫, 정규화
# 유인물 코드로 실습해보고 정리할 것

