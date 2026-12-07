import torch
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
# #
# # m1 = 1x2(행수 늘려야하고), m2 = 2x1(열수 늘려야하고) --> 덧셈 수행하면 mxn
# # m1+m2 --> 2x2
# m1 = torch.FloatTensor([[1,2]]) #1x2
# m2 = torch.FloatTensor([[3], [4]]) #2x1
# print(m1 + m2)
#
# m1 = torch.FloatTensor([1, 2]) #1차원 배열
# m2 = torch.FloatTensor([1, 2]) #2차원 배열
# # result = m1+m2
# # result = torch.add(m1,m2)
# print(m1+2, m1) #두개를 한꺼번에 출력한다 2-> [2 2] m1->[1 2] -> [3 4]
# # # _<-- inplace옵션으로 사용하는 코드가 있음
# # # 여러분들은 익숙하기 전까지는 사용x(단, 코드리뷰할 때 보일 수 있으니.. 참고할 것)
# print(m1.add_(2), m1) #--> +2를 해준다 m1자체의 값이 바뀐다
# #
# # 1) Matrix Multiplication
# # 2) Element_Wise곱(Multiplication: 같은 위치에 있는 것끼리 계산)
# m1 = torch.FloatTensor([1, 2], [3, 4]) #2x2행렬
# m2 = torch.FloatTensor([1, 2], [3, 4]) #2xn 행렬 (2x3)
# m3 = m1.matmul(m2)
# m4 = m1 * m2 #m1.mul(m2) # Element_Wise곱 같은위치끼리곱함
# print(m3)
# print(m4)
# print(m3.shape)
# print(m4.shape)

# 다음 시간에 gpu에서 20000x20000 에 매트릭스 연산하는 것과
# cpu에서 20000x20000 에 매트릭스 연산하는 것에 대한 처리 시간 체크
# 한 번 해보기.



