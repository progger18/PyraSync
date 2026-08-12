import matplotlib.pyplot as plt

class Renderer:
    def draw_line(self, line):
        plt.plot(
            [
             line.start.x,
             line.end.x
             ],
            [
             line.start.y,
             line.end.y
            ]
        )

    def show(self):
        plt.axis("equal")
        plt.show()