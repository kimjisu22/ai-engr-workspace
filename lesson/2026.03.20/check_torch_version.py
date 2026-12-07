import torch
# print(torch.__version__)
# # Vector --> 1D(Dimensional) Tensor
# # 금주의 평균 온도
# temp = torch.FloatTensor([17.4, 20, 13.7, 17.4, 20, 13.7, 20])
# print(temp.size())
# print(temp.dim())
# print(type(temp))
# # type이 텐서라고 하더라도 리스트와 같이 인덱스, 슬라이싱 모두 가능
# print(f'월, 화 평균온도는:{temp[0]}, {temp[1]} 입니다')
# # 슬라이싱으로 화~목 까지의 온도를 출력하세요.
# print(f'화, 목 평균온도는:{temp[1]}, {temp[3]} 입니다')
#
# # 2D Tensor == Matrix
# # 4 X 3 matrix
# m = torch.FloatTensor(
#     [
#         [1, 2, 3],
#         [4, 5, 6],
#         [7, 8, 9],
#         [10, 11, 12]])
# print(m.size())
# print(m.dim())
# # 슬라이싱, 인덱싱 등 실습해보세요.
# # 첫 번째 차원의 모든 것(모든 로우와, 두번째 차원(col)의 두번째 값들만..)
# print(m[:, 1])
# # 첫 번째 차원의 3번째 요소들과 두 번째 차원의 모든 것
# # [[5, 6], [8, 9]] <-- 이렇게 한 번 가지고 와보세요.
# print()
# # 이게 제일 깔끔한 방법
# t = [1, 2, 3, 4, 5]
# for i in range(len(t)):
#     print(t[i])
#
# # 데이터 가지고 오기
# from sklearn.datasets import fetch_california_housing
# housing = fetch_california_housing()
# print(type(housing))
# print(type(housing.data))
# print(housing.data.shape) #numpy type, m x n matrix
# cal_tensor = torch.FloatTensor(housing.data)
# cal_tensor1 = torch.from_numpy(housing.data)
#
# # 데이터셋에서 70%를 가지고 오는 문제를 풀어라?
# print(cal_tensor.size())
# print(cal_tensor.dim())
# a = cal_tensor[: , :]
# b = cal_tensor1[:, : , :]
#
# # 전체 데이터의 70%를 학습 데이터 셋으로 활용하고
# # 30%를 테스트 데이터셋으로 구성하여 평가를 진행하고자 한다.
# # 위 내용을 반영하여 데이터 셋 구축을 하세요.
# train_len = int(len(cal_tensor)*0.7)
# print(train_len)
# train_x = cal_tensor[:train_len, :7] # 0번째 행부터 train_len-1번째 행까지 (-->random하게 70%로 가지고 오고 싶었던것)
# train_y = cal_tensor[:train_len, 7:]  # 이거 하거나
# # train_y = cal_tensor[:train_len, -1] #아니면 이걸하면 되는데
# test_x = cal_tensor[train_len:, :7]
# test_y = cal_tensor[train_len:, 7]
# print(train_x.shape,train_y.shape)
# print(test_x.shape,test_y.shape)
# rand_list = [1, 3, 7] # 중복되지 않은 행을 랜덤하게 가지고 왔어요...
# train_x_rand = cal_tensor[rand_list, :7]
# print(train_x_rand.shape)

# 3D Tensor
# 대표적인 예가 컬러 이미지
# w,h,c(width, height, channel)
# 1920 x 1080 X 3(r,g,b)

# from PIL import Image
# import numpy as np
# #./: 현재 디렉터리를 표현
# img = np.array(Image.open('./cat.1.jpg').resize((100, 100)))  # np.array()형변환
# # img = Image.open("dataset/training_set/cats/cat.10.jpg')
# img_tensor = torch.from_numpy(img) #0~255 형변환 전이라서?
# print(img_tensor.size())
# print(img_tensor.shape)
# print(img_tensor.dim())
#
# import matplotlib.pyplot as plt
# plt.imshow(img)
# plt.show()
#
# # 4-dimensional tensor
# # 폴더에 있는 여러 이미지를 텐서에 담으면 4d
# # 64x100x100x3
# datapath = "dataset/trainning_set/cats"
# # 경로에 있는 파일명들을 리스트에 넣기
# # [datapath + cat1.jpg, datapath + cat2.jpg......]
# from glob import glob
# # *.*.py 모든 확장자 + 모든 파일, test1.py
# cats = glob(datapath + "*") #cats = "dataset/training_set/cats/*"
# print(cats[:2])
# img_list = []
# for cat in cats:
#     img_list.append(np.array(Image.open(cat).resize((100, 100))))

#  ==> 리스트 중첩..으로 한 번 해보세요..

# [ [img-3d array], [img2-3d array].....,[img-n-3d array] ]
# cat_arr = [np.array(Image.open(cat).resize((100, 100))) for cat in cats[:20]] #파이썬 중첩 이런 방식으로?
# cat_tensor = torch.from_numpy(np.array(img_list))
# print(cat_tensor.size())
# print(cat_tensor.shape)
# print(cat_tensor.dim())
# 1초 짜리 동영상은 30장의 이미지로 구성되어 있으며
# 30fps (frames per second)
# 5(초)x30x100x100x3 ==> 5 Dimensional tensor

# Tensor의 개념, 사용법 등 확인했음

# 2026.04.13 수업
# 많이 사용되어지는 연산 종류..
# 뻔하지만 헷갈릴 수 있을 법한거 위주로 정리.
# 브로드캐스팅(파이토치 개념) --> 자동으로 스스로 확장해서 계산하는 방법
# 행렬 A, B가 있습니다. 두 행렬에 대해 덧셈, 뺄셈을 할 경우
# 두 행렬의 shape은 같아야 한다? yes ==> 달라도 알아서 계산 --> BroadCasting
# 사용 시 주의해서 사용할 것
# m1 = torch.FloatTensor([[ 3, 3 ]]) #1x2행렬
# # m2 = torch.FloatTensor([[ 2, 2 ]]) #1x2행렬
# m2 = torch.FloatTensor([[2]]) #1x1 벡터
# print(m1.shape, m2.shape) #브로드캐스팅에 의해서 [[2,2]]로 자동으로 확장후 연산
# print(m1 + m2)
#
# # m1 = 1x2(행수 늘려야하고), m2 = 2x1(열수 늘려야하고) --> 덧셈 수행하면 mxn
# # m1+m2 --> 2x2
# m1 = torch.FloatTensor([[1,2]]) #1x2
# m2 = torch.FloatTensor([[3], [4]]) #2x1
# print(m1 + m2)

# m1 = torch.FloatTensor([1, 2])
# m2 = torch.FloatTensor([1, 2])
# # result = m1+m2
# # result = torch.add(m1,m2)
# print(m1+2, m1)
# # _<-- inplace옵션으로 사용하는 코드가 있음
# # 여러분들은 익숙하기 전까지는 사용x(단, 코드리뷰할 때 보일 수 있으니.. 참고할 것)
# print(m1.add_(2), m1)

# 1) Matrix Multiplication
# 2) Element_Wise곱(Multiplication: 같은 위치에 있는 것끼리 계산)
m1 = torch.FloatTensor([1, 2], [3, 4]) #2x2행렬
m2 = torch.FloatTensor([1, 2], [3, 4]) #2xn 행렬 (2x3)
m3 = m1.matmul(m2)
m4 = m1 * m2 #m1.mul(m2) # Element_Wise곱
# print(m3)
print(m4)
print(m3.shape)
print(m4.shape)

# 다음 시간에 gpu에서 20000x20000 에 매트릭스 연산하는 것과
# cpu에서 20000x20000 에 매트릭스 연산하는 것에 대한 처리 시간 체크
# 한 번 해보기.
