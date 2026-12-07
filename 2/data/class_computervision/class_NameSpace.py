# NameSpace 파이썬은 컴파일 오류를 잘 안 밷어내서 주의해야 하는게 NameSpace
# 변수 이름을 명확하게 정의해야하고 주의있게 봐야한다.
# 클래스와 멤버변수 이름을 정의할 때 주의해야함

# 예시 클래스변수와 이걸 잘못가져다 쓰는 예
# 클래스변수
# strength=4 이렇게 쓰면 안됨?
class GameChar:
    strength = 10
    energy = 100

    def __init__(self, id, alias):
        self.id = id
        self.alias = alias

    # 멤버변수
    def training(self):
        self.strength += 2          # self.strength = self.strength + 2랑 같은건데

user1 = GameChar("user1", "user1")
user2 = GameChar("user2", "user2")
print(user1. __dict__)
print(user2. __dict__)

user1.training()
print(user1.__dict__)
print(user1.__dict__)

print(user1.strength, user2.strength)