# 클래스(대문자로 시작) 만들기- 카멜기법
# 메서드의 이름은 소문자로 시작
class FourCalc:
    # 해당 멤버변수 설정하려고 한거니까 비추
    def setData(self, first, second):
        self.first = first
        self.second = second

    # .생성자( 객체 생성시 수행되는 메서드) - 생성자 일반적으로는 생성자로 만들어냄
    def __init__(self, first=1, second=2):
            self.first = first
            self.second = second
    def add(self):
            return self.first + self.second
    def sub(self):
            return self.first - self.second
    def mul(self):
            return self.first * self.second
    def div(self):
            return self.first / self.second


calc_0 = FourCalc(3,4)
calc_1 = FourCalc(1,2)
print(calc_0.add())
print(calc_0.sub())
print(calc_0.mul())

class MoreCalc(FourCalc):
    def __init__(self, first=1, second=1, third=2):
        # 상속받은거랑 같아서 super를 씀 - self.first = first self.second = second
        super().__init__(first, second)
        self.third = third
    # can add new method and modify method 없는 메서드 추가 수정 가능
    def pow(self):
        # 몇번 거듭제곱할거냐
        return self.first ** self.second
    def add(self):
        # 리턴할 때 얘도 super를 쓸 수 있음 위에 있는 녀석의 add를 쓸거야 상속받은 메서드를 사용하고자 할 때 super
        return super().add() + self.third
    # 얘는 0으로 나누면 안되어서 변경을 하는데 재정의하고자?
    def div(self):
        if self.second == 0:
            return 0
        else:
            return super.div()

# MoreCalc 클래스로부터 객체 생성, 메서드 호출 등 해보기.
# mul 메서드 재정의 등


