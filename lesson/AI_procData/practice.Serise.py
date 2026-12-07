import pandas as pd
dict_data = {'a': 1, 'b': 2, 'c':3}

sr = pd.Series(dict_data)
# print(type(dict_data))
# print(type(sr))

dict_data = {'name': '춘봉이', 'cat_num': 67038, 'gender': 'female', 'phone_number':'010-1234-5678'}
print(type(dict_data))
print(type(sr))

list_data = ['2025-12-27', 80, 0.5, 'dev', False]
sr = pd.Series(list_data)
print(sr)
idx = sr.index
data = sr.values
print(idx)
print(data)

tup_data = ('홍길동', 2000-12-30, 40, False)
sr = pd.Series(tup_data, index=['name', 'birth', 'age', '학생여부'])
print(sr)

print(sr['name'])

print(sr.iloc[0])
print(sr.iloc[[0,3]])
print(type(sr))
