import pandas as pds
import seaborn as sns

from check_setting_env import df

pds.set_option('display.max_columns', None)#... 다 펼치고 싶을 때 안보이는 컬럼 보려고 # 'display.max_columns'->보여줄 최대행수 # None->최대행수를 조절 None이면 무제한 숫자를 넣으면 최대행수 조절이 가능
t_data = sns.load_dataset('titanic') # import seaborn as sns 이거랑 짝꿍 # seaborn(sns)에 있는 titanic 데이터를 불러와서 t_data에 저장 # load_dataset으로 데이터를 불러오기
t_data.to_excel('t_data.xlsx', index=False)
print(t_data.head())
print(t_data.info())

sex_one_hot = pds.get_dummies(t_data.sex)

print(sex_one_hot.head())
df1 = pds.concat([t_data, sex_one_hot], axis=0)
print(df.tail())