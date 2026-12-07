# 5월 12일 기계학습 ml
# 파이썬에서 PyTorch(파이토치)라는 라이브러리를 불러오는 명령어
import torch
#
import torch.optim as optim
import torch.nn.functional as F
import torch.nn as nn

# x_data: 6x2
# y_data: 6x1

x_data = [[1,2], [2,3], [3,1], [4, 3], [5, 3], [6, 2]]
y_data = [[0], [0], [0], [1], [1], [1]]
x_train = torch.FloatTensor(x_data)
y_train = torch.FloatTensor(y_data)

# 6x2 matmul (2x1) ==> 6x1 ==> w size: 2,1
# w = torch.randn((2,1), requires_grad=True) # 아래 위 아무거나 써도 상관없음
w = torch.zeros((2,1), requires_grad=True)
b = torch.zeros(1, requires_grad=True)

optimizer = optim.SGD([w, b], lr=1e-6)

nb_epoch = 1000
for epoch in range(nb_epoch+1):
    pass
    # 1. hypothesis(sigmoid) -> 시그모이드 함수
    temp_x = x_train.matmul(w)+ b
    # hx = sigmoid(temp_x.detach().numpy())
    # hx = torch.from_numpy(hx)
    hx = 1 / (1 + torch.exp(-temp_x))
    # 2. cost function (-y(log(h(x)) - (1-y)log(1-h(x))
    loss = -(y_train*torch.log(hx) + (1 -y_train)* torch.log(1-hx).mean())
    # 3. gradiant descent algorithm & update param
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    # 4. cost값이 잘 떨어지고 있는지 확인
    if epoch % 100 == 0:
        print(f'epoch:{epoch}, loss:{loss}')

# 학습된 w, b 출력(모델 파라미터)
print(w, b)

# 학습이 잘 되었으면 w, b값을 sigmoid 함수에 적용하면
# 앞에 3개는 0.5보다 작은 값, 뒤에 3개는 0.5보다 큰값
prediction = torch.sigmoid(x_train.matmul(w)+b)
print(prediction)

pred = []
for i in list(prediction):
    if i > 0.5: pred.append(1)
    else: pred.append(0)
print(pred)

result = prediction >= torch.FloatTensor([0.5])
print(result)