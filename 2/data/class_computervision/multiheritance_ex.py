# 다중상속/상속-->상속
class Rect:
    def __init__(self,w,h):
        self.w = w
        self.h = h

    def area(self):
        return self.w * self.h
    def perimeter(self):
        return 2 * self.w + 2*self.h
    def area_tmp(self):
        print("inh-->inh: 다중상속/상속 -> 상속")
        return self.w * self.h

class Square:
    def __init__(self,w):
        self.w = w
    def area(self):
        return self.w ** 2
    def perimeter(self):
        return 4 * self.w

class SquareInh(Rect):
    def __init__(self,w):
        super().__init__(w,w)
    def area_tmp(self):
        print("inh:상속")
        return self.w * self.w

class Cube(SquareInh):
    def surface_area(self):
        # surf_area = super()바로 위에 호출
        # surf_area = super(SquareInh, self).area_tmp() 이거는 바로 위가 아니라 더 위에 있는거 호출할 때 사용 (상속받은거 녀석의 위에 할아버지꺼를 사용함)
        surf_area = super(SquareInh, self).area_tmp() # Rect.area_tmp가 되고
        return surf_area * 6

    def volume(self):
        vol = super().area_tmp() # SquareInh.area_tmp()가 된다.
        return vol * self.w

if __name__ == '__main__':
    rect = Rect(2,4)
    print(rect.area(), rect.perimeter())
    square = Square(4)
    print(square.area(), square.perimeter())

    square_inh = SquareInh(4)
    print(square_inh.area(), square_inh.perimeter())

    cube = Cube(4)
    print(cube.surface_area(), cube.volume())



