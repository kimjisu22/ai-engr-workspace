import pandas as pd
dict_data = {'c0':[1,2,3],
             'c1':[5,4,6],
             'c2':[7,8,9]}
df = pd.DataFrame(dict_data)
# df = pd.DataFrame.from_dict(dict_data)
print(df)

# sort 정렬
sorted_df = df.sort_values(by='c1', ascending=False)
sorted_df = df.sort_values(by='c1', ascending=False)
print(sorted_df)

# 산술연산
# 시리즈 + 숫자 연산
# 이름이 맞으면 계산하고 이름이 맞지 않으면 NaN으로 사칙연산을 한다
std1 = pd.Series({'kor':100, 'eng':80, 'math':90})
std2 = pd.Series({'eng':90, 'math':80, 'kor':90})
# print(std1)
# print(std2)

# addition = std1 + std2
addition = std1.add(std2, fill_value=0)
print(addition)
fill_val = 10
subtraction = std1.subtract(std2,fill_value=fill_val)
multiplication = std1 * std2
# zero division 방지하기 위해서 입실론(굉장히 작은 값을 셋팅해서 사용 - 입실론이 변수??)
division = std1.divide(std2, fill_value=0) #std1 / std2 # 나누기 연산은 결과가 뭘까요?
# result = pd.Series([addition, subtraction, multiplication, division],
#                    index=['addition', 'subtraction', 'multiplication', 'division'])

result = pd.DataFrame([addition, subtraction, multiplication, division],
                   index=['addition', 'subtraction', 'multiplication', 'division'])
print(result)

# 유인물에 6페이지 한번 해보기?

# 타이타닉