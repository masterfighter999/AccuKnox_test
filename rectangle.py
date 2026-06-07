class Rectangle:
    def __init__(self, length: int, width: int):
        self.length = length
        self.width = width

    def __iter__(self):
        yield {'length': self.length}
        yield {'width': self.width}


# Quick manual check
if __name__ == '__main__':
    rect = Rectangle(10, 5)
    for item in rect:
        print(item)
    # Expected output:
    # {'length': 10}
    # {'width': 5}
