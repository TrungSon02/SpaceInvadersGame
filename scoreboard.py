from turtle import Turtle

ALIGNMENT = "center"
FONT = ('Courier', 14, 'normal')
ANNOUNCEMENT_FONT = ('Courier', 20, 'bold')
class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.color("white")
        self.goto(0,-200)
        self.score = 0
        self.pendown()

    def update_score(self, amount):
        self.score = self.score + amount
        self.clear()
        self.write(f"Score: {self.score}", align=ALIGNMENT, font=FONT)

    def lose(self):
        self.penup()
        self.goto(0, 0)
        self.color("red")
        self.write(f"You Lose! Your final score was {self.score}", align=ALIGNMENT, font=ANNOUNCEMENT_FONT)

    def win(self):
        self.penup()
        self.goto(0,0)
        self.color("green")
        self.write(f"You WIN! Your final score was {self.score}", align=ALIGNMENT, font=ANNOUNCEMENT_FONT)