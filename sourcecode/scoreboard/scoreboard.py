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

    def reset_pen(self):
        self.color("white")
        self.goto(0, -200)

    def update_score(self, amount):
        self.score = self.score + amount
        self.clear()
        self.write(f"Score: {self.score}", align=ALIGNMENT, font=FONT)

    def write_announcement(self, color, message):
        self.penup()
        self.goto(0, 0)
        self.color(color)
        self.write(message, align=ALIGNMENT, font=ANNOUNCEMENT_FONT)
        self.reset_pen()

    def lose(self):
        self.clear()
        self.write_announcement(color="red", message=f"You Lose! Your final score was {self.score}")

    def win(self):
        self.clear()
        self.write_announcement(color="green", message=f"You WIN! Your final score was {self.score}")

    def boss_announcement(self):
        self.write_announcement(color="red", message="Warning! BOSS INCOMING!")
