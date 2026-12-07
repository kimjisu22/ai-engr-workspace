import torch.nn as nn
# 클래스 만들기
# nn.Module로 부터 상속 받는 클래스 만들기
class BinaryClassification(nn.Module):
    # 생성자
    def __init__(self, in_dim, out_dim):
        # 부모생성자에서 함수를 가져다 쓰는
        super().__init__()
        # 객체가 던져주는 나만의 객체가 생성된다.
        self.in_dim = in_dim
        self.out_dim = out_dim
        # 멤버변수
        self.linear  =nn.Linear(in_dim, out_dim)
        self.sigmoid =nn.Sigmoid()

    """
    model = BinaryClassification(2,1)
    hx = model(x) : forward method로 수행됨.
    """
    # 메서든
    def forward(self, x):
        return self.sigmoid(self.linear(x))
