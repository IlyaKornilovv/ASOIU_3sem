class FigureColor:
    def __init__(self, color):
        if not isinstance(color, str) or not color.strip():
            raise ValueError("Цвет должен быть непустой строкой")
        self.color = color
