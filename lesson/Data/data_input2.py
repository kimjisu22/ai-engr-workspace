import pandas as pd

#1.Read CSV
file_path = "D:/ai-engr-workspace/Data/read_csv_sample.csv" # 절대경로
# file_path = "Data/read_csv_sample.csv" # 상대경로
# path = "./Data/read_csv_sample.csv" #.은 내가 현재 있는 폴더 상대경로
# path = "/Data/read_csv_sample.csv"

df1 = pd.read_csv(file_path, header=0) # file_path 읽어올 파일이 컴퓨터 어디에 있는지 적어주는 주소 header=0 파일의 **첫 번째 줄(0번 인덱스)을 컬럼 이름(열 제목)**으로 쓰겠다는 뜻 보통 CSV 파일의 맨 윗줄이 제목이기 때문에 기본값으로 많이 설정함
print(df1)

# header = None option: row, col index를 자동으로 생성
df2 = pd.read_csv(file_path, header=None)
# df2 = pd.read_csv(file_path, header=1)
print(df2)

df3 = pd.read_csv(file_path, index_col=None)
print(df3)
df4 = pd.read_csv(file_path, index_col='c0')
print(df4)

# 이거는 내가 적은건데 맞을까??
# df2 = pd.read_csv(file_path, header=1)
# print(df2)
# df = pd.read_csv(file_path, index_col='c0')
# print(df)

# 2. Read Excel
# option (header, index_col,...,) : read_csv와 거의 동일
# df5 = pd.read_excel("D:/ai-engr-workspace/Data/남북한발전전력량.xlsx") # header=0 header=None이냐 이걸 한번 보는게 좋을듯 오류 해결하기ㅠㅠ
# print(df5.head())
#  pip install openpyxl터미널에서 설치하기
# header=None, 1,....

# 이렇게 부르는 방법이 있고
# df = pd.read_json("Data/read_json_sample.json") #데이터 프레임 형태
# print(df)

# 파이선 기본 라이브러리 활용
import json
f = open("D:/ai-engr-workspace/Data/000000.json")
data = json.load(f)
print(data)
# data의 Object부분만 가지고 올거야
print(data['Object'])
# data프레임만 가지고 오기
df = pd.DataFrame(data['Object']) #
print(df.head())
# Cyclist level가지고 와서 작업을 하면 되고????
# class == 'Dontcare' 이거나 level !=0 이 아닌 데이터는 삭제
# class가 Truck 이거나 car이면 Vehicle로 변경
# ==> boolean indexing, Filtering으로 하면 좀 더 용이하게 작업을 할 수 있다
# Dontcare인거지 df[원하는조건] 데이터프레임에 클래스가 dontcare이거나 0과 같지 않으면 2,4,5번이 나온다

# df[(df['class'] == 'Dontcare') | (df['level'] != 0)]
# print(df1)
# 삭제하기 drop
# df.drop(df[(df['class']== 'Dontcare') | (df['level']!= 0)].index, inplace=True)
# # class가 Truck 이거나 car이면 Vehicle로 변경 ==> 여러분이 직접 해보세요
# 내가 한거 이게 맞을까?
# df.loc[(df['class'] == 'Truck') | (df['class'] == 'car'), 'class'] = 'vehicle'
# dict_data = df.to_dict(orient='records') # Object 형태로 저장 ==> [{},{}]
# data['Object'] = dict_data
# f.close() # 이걸 꼭 해야함 위에 f를 닫는거

# 지금은 with를 사용함 위에랑 같은거
with open("D:/ai-engr-workspace/Data/000000.json") as f:
    data = json.load(f)
    df = pd.DataFrame(data['Object'])

    df.drop(df[(df['class']=='Dontcare' ) | (df['level']!= 0)].index, inplace=True)

    dict_data = df.to_dict(orient='records') # Object형태로 저장 ==> [{},{}]
    data['Object'] = dict_data

with open("D:/ai-engr-workspace/Data/000000.json", 'w') as f:
    json.dump(data, f, indent=4) # 옵션 없을 경우 결과 확인해볼것
# 000000.json파일에서 indentation이거는 2칸 이런거 확인??

# 제출파일 이름: {name}_modified_jsonFile.json
# 1. class가 Dontcare인 데이터는 삭제
# 2. level이 0이 아닌 데이터는 1로 변경
# 3. Class가 car인거는 Vehicle로 변경
# 4. class가 Truck이고(and) box2d의 넓이가 20000 이상이면 Bus로 변경
# 5. x2, y2 ==>에 width, height 값으로 변경
# 공유폴더 AI폴더에 data폴더에 AIDAtaPreProcessing폴더에 과제 제출하기? 꼭 해야하는건 아니지만 그래도 해봐요
# 이거랑 원래 타이타닉 과제 두개 4시 25분 부터 하기
# 이건 내가 구글링한거임 loc[행조건, 열이름]

# 05.11
data1 = {
    'name': ['Jerry', 'Riah',' Paul'],
    'algo': ['A','A+', 'B'],
    'c++': ['A','A+', 'B']
}
data2 = {
    'c0' : [1,2,3],
    'c1' : [4,5,6],
    'c2' : [7,8,9]
}
df = pd.DataFrame(data1)
# print(df)
# df.to_csv('data.csv')
df2 = pd.DataFrame(data2)

exc_writer = pd.ExcelWriter('df_excel_writer.xlsx')
df1.to_excel(exc_writer, index=False, header=False, sheet_name='Sheet1')
df2.to_excel(exc_writer, index=False, header=False, sheet_name='Sheet2')
exc_writer._save()
exc_writer.close()


