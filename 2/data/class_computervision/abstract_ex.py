"""
abstract class: 추상화 클래스
구현 코드 없이 메서드의 선언만 있는 추상 메서드를 포함한 클래스
선언(declaration): 반환타입, 메서드의 이름, 매개변수만 있는 것
정의(definition):메서드 (선언부를 포함해서 구현이 되어 있는 것)
int add(int x, int y); //declaration말 그대로 선언만 하는거
int add(int x, int y) { } //definition
# 이 두가지를 구분을 해봐라

# 추상화 클래스
추상화 메서드 또는 클래스에 "abstract" 예약어 사용 (으로 선언)
* 중요한게 일단 자바 보면

# abstract(추상). 클래스는 객체로 만들 수 있다? 아니 없다.
abstract붙은건 객체 생성이 불가능 상속을 받아서 선언만 되어 있어서 구현부를 만들어서 객체화 할 수 있다!
* abstract로 선언된 클래스로 객체를 생성할 수 없음'
* 추상 클래스의 추상 메서드는 하위 클래스가 상속해서 구현해야 함

public abstract class Computer {
    abstract void display();
    abstract void typing();
    public void turnOn() {
        System.out.println("전원을 켭니다");
    }
    public void turnOff() {
        System.out.println("전원을 끕니다");
    }
}

public class Desktop extends Computer {
    @Override
    public void display() {}
    @Override
    public void typing() {}
    @Override
    public void turnOn() {System.out.println("Turn On the Desktop");}

# 그대로 파이썬에서 구현이 가능하다.
"""
# 추상이 파이썬에서는 abc 그래서 이름을 abc를 사용하면 안됨
from abc import * # 파일명 또는 폴더명에 abc는 사용 금지


class Computer(metaclass=ABCMeta): # metaclass=ABCMeta 파이썬에서 추상클래스를 만들기 위해 사용하는 메타클래스
    @abstractmethod
    def display(self):
        pass
    @abstractmethod
    def typing(self):
        pass
    def turnOn(self):
        print("Turn On a Computer")

    def trunOff(self):
        print("Turn Off a Computer")

class Desktop(Computer):
    def display(self):
        print('Desktop display')

    def typing(self):
        print('Desktop typing')

    def turnOn(self):
        print('Turn On the Desktop')

# Notebook클래스
# computer 추상화 클래스 상속받아서
class Notebook(Computer):
    # 메서드 오버라이딩
    def display(self):
        print("Notebook display")

    def typing(self):
        print("Notebook typing")

    def turnOn(self):
        print("Notebook turnOn")

    def turnOff(self):
        print("Notebook turnOff")

if __name__ == '__main__':
    desktop = Desktop()
    desktop.display()
    desktop.typing()
    desktop.turnOn()
    Notebook.display()
    Notebook.typing()
    Notebook.turnOn()
    Notebook.trunOff()


    # 다중상속(상속 --> 상속 코드도 확인해볼것)
    # 20분 동안 Notebook 클래스를 컴퓨터 추상화 클래스를 상속 받아
    # 메서드 정의 및 메서드 오버라이딩 해서 테스트 해보세요








