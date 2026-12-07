# 09.28 월 수업 - 1
# 상속, 다형성
"""
다형성,
- 오버라이딩.(고객 등급별 계산이 상이함)
- sk는 sliver,gold 등급이 있어서
    계산할 때
    def calculate_grade(custom_grade):
    if custom_grade == 'silver';
        discount = 0
        bonus = 0.05
    elif custom_grade == 'gold';
        discount = 0.1
        bonus = 0.3
    ==> 추가적인 등급 발생 시 메서드를 변경해야함.
    --> 기본 customer class 상속 받아서
    계산하는 메서드만 수정해서 사용
"""
# customer상속 받아서 그대로 적용한다 -> 오버라이딩
class Customer:
    def __init__(self, id, name):
        self.id = id
        self.name = name
        self.bonus_points = 0
        self.grade = 'SILVER'
        self.bonus_ratio = 0.05

    def calc_price(self, price):
        self.bonus_points += (price * self.bonus_ratio)
        return self.bonus_points

# customer그대로 상속
class GoldCustomer(Customer):
    def __init__(self, id, name):
        super().__init__(id, name)
        self.grade = 'GOLD'
        self.bonus_ratio = 0.1
        self.discount_ratio = 0.05

    # 다형성(동일한 메서드 이름에 매개변수의 개수를 임의적으로 변경불가능)
    def calc_price(self, price):
        self.bonus_points += (price * self.bonus_ratio)
        price = price - (price * self.discount_ratio)
        return price, self.bonus_points

## class 만들어보기 --> vip, agent_Id
class VipCustomer(Customer):
    def __init__(self, id, name):
        super().__init__(id, name)
        self.grade = 'VIP'
        self.bonus_points = 1
        self.discount_ratio = 1
    def calc_price(self, price):
        self.bonus_points += (price * self.bonus_ratio)
        price = price - (price * self.discount_ratio)
        return price, self.bonus_points

# class Agent_id(Customer):
#     def __init(self, id, name):
#         super().__init__(id, name)
#         self.



## main문 작성해서 확인 해볼 것
# 사용하는 이유: 언제든지 얘를 호출해서 사용이 가능하도록 클래스 정의 메소드 정의 테스트할 때는 반드시 이걸 적어야 이상한 코드가 안 나온다.
if __name__ == '__main__':
    customer_silver = Customer(100, 'kim')
    customer_gold = GoldCustomer(200, 'lee')
    customer_silver.calc_price(100)

    customer_vip = Customer(200, 'park')
    customer_vip.calc_price(200)

# 실행
vip = VipCustomer(200,'park')
print(vip)
# 그 다음 오버로딩(overloading_ex)




