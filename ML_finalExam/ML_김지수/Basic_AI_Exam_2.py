# 우체국에서 편지의 우편번호 인식을 위해 만들어진 MNIST데이터셋을 이용하여 Hand-Write된 숫자(0~9)를
# 인식하고자 한다.DNN, CNN등 다양한 방법으로 숫자를 인식할 수 있지만, Softmax Regression(Multinomial Classification)
# 방법을 이용하여 숫자 인식 모델을 만들려고 한다. 모델 생성 및 평가 코드 작성 후 "Basic_AI_Exam2.py 및
# mnist_softmax.pth"로 저장하여 제출하시오.("MNIST 데이터셋이 없다면 자동으로 다운받아지도록 코드 작성되어 있음")
# 그리고 테스트 데이터 셋에서 랜덤으로 이미지를 한 개 가지고 와서 모델을 inference 시키는 코드를 작성해보시오.(optional).

import torch
import matplotlib.pyplot as plt
from torch import nn
from torch import optim
import torchvision.datasets as dsets
import torchvision.transforms as transforms
import torch.nn.functional as F

device = 'cuda' if torch.cuda.is_available() else 'cpu'

mnist_train = dsets.MNIST(root='MNIST_data/', # 다운로드 경로 지정
                          train=True, #True를 지정하면 훈련 데이터로 다운로드
                          transform = transforms.ToTensor(), #텐서로 변환
                          download=True)
mnist_test = dsets.MNIST(root='MNIST_data/', #다운로드 경로 지정
                         train=False, #False를 지정하면 테스트 데이터로 다운로드
                         transform=transforms.ToTensor(), #텐서로 변환
                         download=True)

data_loader = torch.utils.data.DataLoader(mnist_train,
                                          batch_size=100, shuffle=True)
f_data_loader = torch.utils.data.DataLoader(mnist_train,
                                            batch_size=100, shuffle=True)
transform = transforms.ToPILImage()

# model = nn.Sequential()
# model.add_module('fc1', nn.Linear(28*28, 512)) # fulluy Connected Layer
# model.add_module('relu1', nn.ReLU())
# model.add_module('fc2', nn.Linear(28*28, 256)) # fulluy Connected Layer
# model.add_module('relu2', nn.ReLU())
# model.add_module('fc3', nn.Linear(256, 10)) # fulluy Connected Layer
# model.add_module('relu3', nn.ReLU())
# model.add_module('fc4', nn.Linear(256, 10)) # fulluy Connected Layer
# model.add_module('relu4', nn.ReLU())
# model.add_module('fc5', nn.Linear(256, 10)) # fulluy Connected Layer
#
# model = nn.Linear(28*28, 10)
#
# model = model.to(device)
# loss_fn = nn.CrossEntropyLoss() # softmax(wx+b)
# optimizer = optim.Adam(model.parameters(), lr=0.001)
#
# def train(epoch):
#     for data, gt in data_loader:
#         # data shape: 28x28 --> nn.Linear의 입력값과 동일하게 맞춰줘야 함.
#         data = data.view(-1, 28*28)
#         data = data.to(device)
#         gt = gt.to(device)
#         optimizer.zero_grad()
#         y_hat = model(data)
#         loss = loss_fn(y_hat, gt)
#         loss.backward()
#         optimizer.step()
#     print(f'epoch {epoch}, loss: {loss.item()}')
#
# train(50)
# torch.save(model, 'mnis_softmax.pth')

# 모델 로드 후 평가 코드
model = torch.load('mnis_softmax.pth', weights_only=False)

# for i in range(10):
    # img = transform(mnist_test[i][0])
    # print(mnist_test[i][1])
    # plt.imshow(img, cmap='gray')
    # # plt.show()
    #
    # x_test = mnist_test[i][0]
    # print(x_test.shape, x_test.dim, type(x_test))
    #
    # x_test = x_test.view(-1, 784)
    # prediction = model(x_test).to(device)
    # print(prediction)  #
    # prob = F.softmax(prediction, dim=1)
    # print(prob)
    # print(torch.argmax(prob, dim=1))  # list에서 가장 큰 값이 있는 인덱스를 반환하는 메서드
    # print()

correct = 0
print(len(mnist_test))
for i in range(len(mnist_test)):
    x_test = mnist_test[i][0]
    x_test = x_test.view(-1, 784).to(device)

    prediction = model(x_test)
    prob = F.softmax(prediction, dim=1)
    gt = mnist_test[i][1]
    if torch.argmax(prob, dim=1) == gt:
        correct += 1

print(f'Accuracy: {(correct/len(mnist_test))*100}%')