import pandas as pd
import matplotlib.pyplot as plt
plt.rc('font', family='Malgun Gothic')
plt.rcParams['axes.unicode_minus'] = False
from matplotlib.lines import lineStyles

# df = pd.read_csv("D:/ai-engr-workspace/2026.05.18_plot/sell_bike.csv", encoding='cp949', index_col='자전거매장')
df = pd.read_csv("D:/ai-engr-workspace/2026.05.18_plot/sell_bike_inc_kinds.csv", encoding='cp949', index_col='자전거매장')
# print(df)
# # x축: 자전거매장, y축:Data, 범례: 컬럼(1월~6월)
# # 일단 나오게는 한 그래프이긴 하나 불필요한 시각화자료...
# df.plot(kind='bar')
# plt.show()

#
# index = [1, 2, 3, 4, 5, 6]
# # 런던 요크 data만 가지고 오기 현재 인덱스가 자전거매장이라
# London = list(df.loc['런던'].values)
# York = list(df.loc['요크'].values)
# print(London)
# L_450 = []
# for val in London:
#     if val >= 450:
#         L_450.append(val)
#     else:
#         L_450.append(0)
#
# # 요크는 list 중첩으로 한 번 구현..
# Y_450 = [val if val >= 450 else 0 for val in York ]
# print(Y_450)
#
# # subplot 행 2개 1개 컬럼 그 중에 첫번째꺼 # 4개로 나뉘었을 때 subplot(2,2,1) # 2개로 나뉘었을 때 plt.subplot(2,1,2)
# plt.subplot(2,1,1)
# plt.bar(index, London, color='brown')
# plt.bar(index, L_450, color='orange')
#
# # 덮어쓰기전에
# plt.subplot(2,1,2)
# plt.bar(index, York, color='brown')
# plt.bar(index, Y_450, color='orange')
# # 범례 , best하면 알아서 범례를 갖다놓는다.
# plt.legend(['No','Yes'], loc='best')
# plt.axhline(y=450, xmin=0, xmax=1, color='blue', linestyle='dashed') # min, max: 0, 1 (0~1 사이 비율로 작성)
# # y라벨에 런던이랑 0에서 1200
# plt.ylabel('London')
# plt.ylim(0,1200)
#
# plt.subplot(2,1,2)
# plt.bar(index, York, color='brown')
# plt.bar(index, Y_450, color='orange')
# plt.axhline(y=450, xmin=0, xmax=1, color='blue') # min, max: 0, 1 (0~1 사이 비율로 작성)
# # y라벨에 런던이랑 0에서 1200
# plt.ylabel('York')
# plt.ylim(0,1200)
#
# plt.show()

# 데이터 살펴보기 강의자료 21페이지 오른쪽 그래프 그려보기...
# index = ['yes', 'no']
# # 불리언 인덱싱 하려고 df[]넣어주기, count한걸 sum()
# # print(df[df >= 450].count().sum()) -> 17개
# # print(df[df < 450].count().sum()) -> 13개
# yes_cnt = df[df >=450].count().sum()
# no_cnt = df[df < 450].count().sum()
# print(yes_cnt, no_cnt)
# y_data = [yes_cnt, 0]
# plt.barh(index, y_data, color='orange', height=0.6)
# y_data= [0, no_cnt]
# plt.barh(index, y_data, color='brown')
# plt.show()

# 데이터 살펴보기 강의자료 23페이지 그래프 그려보기...
# print(df)

# df_sum = df.sum(axis=1)
# # df_sum.plot(kind='barh')
# df_sum.plot.barh() # df_sum.plot(kind='barh')이거랑 같은거. 결과가 같게 나온다.
# plt.show()

# 데이터 살펴보기 강의자료 24페이지 그래프 그려보기...
# df_sum = df.sum(axis=1)
# # print(df_sum)
# df_sum.sort_values(axis=0, inplace=True)
# df_sum.plot(kind='barh', grid=True)
# # df_sum.plot.barh() # df_sum.plot(kind='barh')이거랑 같은거. 결과가 같게 나온다.
# # xlim -> x축 제한 걸기
# plt.xlim(2200, 3500)
# # 100단위로 끊어지게 하는게 xticks
# plt.xticks( list(range(2200, 3500, 100)) )
# plt.show()

# sell_bike_inc_kinds.csv파일 불러와서 강의자료 25페이지 보기
# 자전거가 3종류라 리스트로 안에 컬러들을 넣어주기
# 0으로 갈수록 블랙 255로 갈수록 화이트
# #00(R) AA(G) FF(B). FF를 16진수로 바꾸면 1111 1111
# df.plot.barh(color=["#000000", "#555555", "#AAAAAA"], stacked)
# plt.show()

# 왼쪽에서 오른쪽 그래프로 만들려면 trans(트랜스포즈)하면 됨
# df_trans = df.T
# print(df_trans)
# df_trans.plot(kind='barh', color=["#000000", "#AAAAAA"])
# plt.show()

# df.plot.barh(color=["#000000", "#555555", "#AAAAAA"])
# plt.show()

# subplot사용해서 26페이지 그래프 그리기
df_trans = df.T
axes = plt.subplot(2,1,1)
df.plt.barh(ax=ax, color=["#000000","#555555","AAAAAA"], stacked=True)
ax = plt.subplot(2,1,2)
df_trans.plot(ax=ax, kind='barh', color=["#000000", "#AAAAAA"], stacked=True)
plt.show()

fig, axes = plt.subplots(nrows=2, ncols=1)
df.plot.barh(ax=axes[0], color=["#000000", "#AAAAAA"], stacked=True)
df_trans.plot
plt.show()







