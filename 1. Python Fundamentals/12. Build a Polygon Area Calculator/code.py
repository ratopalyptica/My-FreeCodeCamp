class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def width(self):
        return self._width
    @width.setter
    def width(self, new_width):
        if type(new_width) is not int:
            raise TypeError("Dimension must be an integer.")
        if new_width <= 0:
            raise ValueError("Dimension must be positive.")
        self._width = new_width
    
    @property
    def height(self):
        return self._height
    @height.setter
    def height(self, new_height):
        if type(new_height) is not int:
            raise TypeError("Dimension must be an integer.")
        if new_height <= 0:
            raise ValueError("Dimension must be positive.")
        self._height = new_height

    @property
    def area(self):
        return self.width * self.height

    @property
    def perimeter(self):
        return 2*(self.width + self.height)

    @property
    def diagonal(self):
        return pow((pow(self._width, 2) + pow(self._height, 2)), 0.5)

    @property
    def picture(self):
        if self._width > 50 or self._height > 50:
            return "Too big for picture."
        output = ""
        for line in range(self._height):
            output += ("*"*self.width) + "\n"
        return output

    def amount_inside(self, shape):
        return (self._width//shape.width)*(self._height//shape.height)

    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height})"

    def __repr__(self):
        return f"Rectangle({self.width}, {self.height})"

class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)

    @property
    def side(self):
        return self._height
    @side.setter
    def side(self, side):
        if type(side) is not int:
            raise TypeError("Dimension must be an integer.")
        if side <= 0:
            raise ValueError("Dimension must be positive.")
        self._height = side
        self._width = side

    @property
    def height(self):
        return self._height
    @height.setter
    def height(self, side):
        if type(side) is not int:
            raise TypeError("Dimension must be an integer.")
        if side <= 0:
            raise ValueError("Dimension must be positive.")
        self._height = side
        self._width = side

    @property
    def width(self):
        return self._height
    @width.setter
    def width(self, side):
        if type(side) is not int:
            raise TypeError("Dimension must be an integer.")
        if side <= 0:
            raise ValueError("Dimension must be positive.")
        self._height = side
        self._width = side

    def __str__(self):
        return f"Square(side={self.height})"

    def __repr__(self):
        return f"Square({self.side})"

    
