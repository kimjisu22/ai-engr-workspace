# 제출파일 이름: {name}_modified_jsonFile.json
# 1. class가 Dontcare인 데이터는 삭제
# 2. level이 0이 아닌 데이터는 1로 변경
# 3. Class가 car인거는 Vehicle로 변경
# 4. class가 Truck이고(and) box2d의 넓이가 20000 이상이면 Bus로 변경
# 5. x2, y2 ==>에 width, height 값으로 변경
# 공유폴더 AI폴더에 data폴더에 AIDAtaPreProcessing폴더에 과제 제출하기? 꼭 해야하는건 아니지만 그래도 해봐요
# 이거랑 원래 타이타닉 과제 두개 4시 25분 부터 하기

import pandas as pd
file_path = "D:/ai-engr-workspace/Data/read_csv_sample.csv"
df1 = pd.read_csv(file_path, header=0)
print(df1)