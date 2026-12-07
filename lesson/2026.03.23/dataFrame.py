from operator import index

import pandas as pd
from matplotlib.pyplot import axis

# 데이터프레임 만들기
dict_data = {
    'c0':[1,2,3],
    'c1':[4,5,6],
    'c2':[7,8,9],
    'c3':[10,11,12],
    'c4':[13,14,15],
}
df = pd.DataFrame(dict_data)
print(type(df))
print(df)

# 행인덱스/열 이름 설정
df = pd.DataFrame(
    [
        [23,'남', '서울'],
        [24,'여', '대구'],
        [22,'여','대전'],
    ],
    columns=['name', 'age', 'gender'],
    index=['홍길동','신수민','신수아']
)
print(type(df))
print(df)
print(df.loc['신수아','gender'])
df.index = ['학생1','학생2','학생3'] # 변경
df.columns = ['나이','성별','지역'] # 변경 물론 영어로 하는걸 권장
# print(df)
df.rename(columns={'나이':'age', '성별':'gender'},inplace=True)
df_new_cols = df.rename(columns={'나이':'age', '성별':'gender'})
# 실습 시간에 해보세요
# df_new_idx = df.rename(columns={'나이':'age', '성별':'gender'})
print((df.columns))

# drop 메서드 실습
exam_data = {'AI': [90, 100, 95], 'Data_Structure': [80,80,90],
             'JAVA': [100,95,85], 'ML':[90,80,100]}
df = pd.DataFrame(exam_data, index=['학생1', '학생2', '학생3']) #인덱스 이름을 바꿔보자
print(df)
# df.drop(['학생1'], inplace=True) # 이 방식보다는
df_1 = df.drop(['학생1'],axis=0) #이 방식이 원본은 놔두고 작업하는 방법이라서 이 방법을 추천 # axis = 0: default --> 표기하지 않으셔도 됨
print(df_1)
df_2 = df.drop(['학생1', '학생2'])
print(df_2)
# df_1 = df.drop(['학생1'])

# exam_Data를 데이터프레임 만들때 인덱스를 지정하지 않고 생성 후
# drop 시 인덱스 번호를 이용해서 삭제해보세요.(실습시간)
# ex: df.drop([0,1])
# df_3 = df.drop([])
# df_3 = df.drop(['AI','Data_Structure'],axis=1) # 컬럼단위 삭제는 반드시 명시(axios=1)
# print(df_3)

# 내가 만들어보기? 오류나ㅠㅠ 왜지?ㅠㅠ
# df_new = pd.DataFrame(
#         [
#         '10','둘리','서울'
#         '9','도우너','깐따삐아'
#         '8','또치','라스베가스'
#     ],
#     columns=['name', 'age', 'gender'],
#     index=['둘리','7','남자']
# )
# print(df_new)

# drop 시 슬라이싱으로 삭제도 해보세요.
# ex: df.drop([0:2])
# df_ndf = df.drop(df.index[0:2])
# ex: df.drop(['AI':'JAVA'])
# df_ndf = df.drop(df.columns[0:2],axis=1)
# print(df)
# --> 20분동안 실습해보세요.

# loc,iloc19페이지
# 한개의 컬럼(Data_Structure만 가지고 오겠다)
# data_structure = df['Data_Structure']
# print(type(data_structure))
# print(data_structure)

# 위와 같은 방법인데 .을 붙여서 하는 방법
# data_structure = df.Data_Structure
# print(type(data_structure))
# print(data_structure)

# 두개를 가지고 오는 방법
# data_structure = df['Data_Structure']
# ai_ml = df['AI','ML']
# print(ai_ml)

# 이것도 두개 가지고 오는 방법 point
# point_std1_ml = df.loc['학생1', 'ML']
# print(point_std1_ml)

# 학생1 가지고 오는거 이것도 다른 방법
# point_std1_ml = df.loc['학생1', 'ML']
# print(point_std1_ml)
# points_std1 = df.iloc[0,[2, 3]]

# 행과 열을 두개씩 가져오는거니까 데이터 프레임이 된다?
# point_std1_ml = df.loc['학생1', 'ML']
# print(point_std1_ml)
# points_std1 = df.iloc[0,[2, 3]]
# points = df.loc['학생1', '학생3'],['JAVA','ML']
# points1 = df.loc['학생1','AI':'JAVA']
# print(points)
# print(type(points1))
# # iloc, loc --> 실습을 좀 하시구요. 여기도 슬라이싱 적용해볼 것.
# # 익숙해지도록 연습하는거 추천..
#
# # 열추가
df['WEB'] = [80,90,95] # df['열이름']
print(df)

df.loc['학생4'] = 0 # 학생 4번 0으로 추가
print(df)
df.loc['학생5'] = [100, 95, 85, 90, 90]
print(df)

# 행 추가
df.iloc[3, 0] = 80 # 데이터 값을 바꿀거야. 원소 접근은 iloc, loc but, 추가할 때는 loc
print(df)
df.loc['학생6'] = df.loc['학생4'] # 학생 4의 데이터를 학생 6에 그대로 넣음
print(df)
df['Eng'] = (df['AI']+df['Data_Structure'] + df['JAVA'] + df['ML'])/4 #원하는 컬럼 가공?
print(df)

# 원소 값 변경
df.iloc[3, 0] = 80
df.iloc[5, [1 ,2 ,3]] = [80, 90, 87]
# slicing 으로 데이터 변경(실습)
# df.iloc[3,2:] = []
# df.loc['학생4',:] = []
print(df)
