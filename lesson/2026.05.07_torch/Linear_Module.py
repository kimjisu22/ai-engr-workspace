import torch
import torch.nn as nn
import torch.optim as optim
import torch.nn.functional as F

# Dataset, Dataloader 사용
from torch.utils.data import Dataset, DataLoader, TensorDataset

# simple data
# 3번의 평가 점수를 통한 최종 성적 예측
# example: 3번의 평가 점수와 공부시간 + 휴대폰 시간
x_train = torch.FloatTensor([
    [73, 80, 75, 3],
    [90, 85, 95, 5],
    [89, 90, 95, 10],
    [96, 100, 100, 1]
])

y_train = torch.FloatTensor([
    [152],
    [185],
    [186],
    [198]
])

# dataset
dataset = TensorDataset(x_train, y_train)
"""
pytorch에서 데이터 셋을 만들어야 데이터 로더 클래스의 메서드 사용 가능
batch_size는 통상적으로 2의 지수를 사용 (2, 4, 8, 16..)
shuffle: 데이터를 섞어서 가지고 오는 역할(일반적으로 True로 셋팅)
"""
# dataloader
dataloader = DataLoader(dataset, batch_size=2, shuffle=True)

# 모델정의
# wx+b를 수행한다.
model = nn.Linear(4,1)
# w1, w2 -> model.parameters
optimizer = optim.SGD(model.parameters(), lr=1e-6)

nb_epoch = 5
# for문
for epoch in range(nb_epoch+1):
    # for batch_idx, (data, target) in enumerate(dataloader):
    # samples == data, target
    for batch_idx, (samples) in enumerate(dataloader):
        print(samples)
        x_train, y_train = samples
    #  H(x) ==> wx+b(4x3 matmul 3x1 + bias)
    prediction = model(x_train)
#     loss 계산
    loss = F.mse_loss(prediction, y_train)

    optimizer.zero_grad() # 누적 미분으로 반드시 해줘야 함.
    loss.backward() #w1, w2, w3, b 각각 미분
    optimizer.step() # w1 ~w3, b업데이트(w1 = w1-lr(미분값))

    print(f'Epoch{epoch} | Batch{batch_idx} | Loss{loss.item()}')

# 학습된  결과 확인(파라미터 값 확인)
# 파라미터: w1~w3, b
for param in model.parameters():
    print("----------")
    print(param.data) # [w1, w2, w3] ==> b

