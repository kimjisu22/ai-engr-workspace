import pandas as pd

#1. Read CSV
file_path = "Data/read_csv_sample.csv" #내 파일 기준으로 상대경로 찾아 들어감
                                    #절대 경로는 풀경로를 다 적어주는 것
#path = "./Data/read_csv_sample.csv" #./ <- 현재 나의 위치에 있는...
#path = "/Data/read_csv_sample.csv" # / <- 제일? 상위 폴더 <- 리눅스라 여기서 쓰기엔 에바임
                                    # ../ <- 상위의 폴더  ../../ <- 두 단계 상위

df1 = pd.read_csv(file_path, header=0) #header라는 옵션이 있는데, 이건 0가 디폴트임.
print(df1)

#header = None option: row, col index를 자동으로 생성
df2 = pd.read_csv(file_path, header=None)
#df2 = pd.read_csv(file_path, header=1)
print(df2)

df3 = pd.read_csv(file_path, index_col=None)
print(df3)
df4 = pd.read_csv(file_path, index_col='c0' )
print(df4)



#2. Read Excel

#option(header, index_col,...,...): read_csv와 거의 동일
df5 = pd.read_excel("Data/남북한발전전력량.xlsx") #header=0
print(df5.head())