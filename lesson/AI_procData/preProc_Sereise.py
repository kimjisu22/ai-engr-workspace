import pandas as pd
dict_data = {'a': 1, 'b':2, 'c':3}
# 판다스의 시리즈 메서드로 딕셔너리 타입을 시리즈 타입으로 변경
sr = pd.Series(dict_data)
print(type(dict_data))
print(type(sr))
print(sr)

dict_data = {'name': '권오성', 'std_num': 26001, 'phone_number': '010-1234-5678'}
print(type(dict_data))
print(type(sr))
print(sr)

list_data = ['2026-3-17', 3.14, 30, 'ABC', True]
sr = pd.Series(list_data)
print(sr)
idx = sr.index
data = sr.values
print(idx)
print(data)

# 튜플로 동일한 작업 한 번 해보기
tup_data = ('홍길동', 2001-10-10, 30, True)
sr = pd.Series(tup_data, index=['name', 'birth', 'age' , '학생여부'])
print(sr)

# 변수명[인덱스번호 또는 이름]
# 인덱스가 존재할 때는 반드시 인덱스 이름으로 해당 데이터를 가지고 와야함.
print(sr['name'])
# 인덱스 번호 접근하고 싶을 경우, series.iloc[index num]
print(sr.iloc[0]) # sr[0]
print(sr.iloc[[1,3]])
print(sr[1:4])

