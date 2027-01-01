#Snake Game
import time
from turtle import Screen, Turtle
import random
screen= Screen()
screen.setup(600,600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)
starting_position= [(0,0),(-20,0),(-40,0)]
move_distance=20

up=90
down=270
right=0
left=180

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score=0
        self.high_score=0
        self.color("white")
        self.penup()
        self.goto(0,270)
        self.hideturtle()
        self.update_scoreboard()
    
    def update_scoreboard(self):
        self.clear()
        self.write(f"Score: {self.score} Hight Score: {self.high_score}",align="center",font=("Courier",16, "bold"))
    
    def resetL(self):
        if self.score > self.high_score:
            self.high_score=self.score
        self.score=0
        self.update_scoreboard()
    # def game_over(self):
    #     self.goto(0,0)
    #     self.write("Game Over!",False,align="center",font=("Courier",16, "bold"))
    
    def increase_score(self):
        self.score+=1
        self.update_scoreboard()
        
        

class Food(Turtle):
    def __init__ (self):
        super().__init__()
        self.shape("circle")
        self.penup()
        self.shapesize(0.5,0.5)
        self.color("green")
        self.speed("fastest")
        self.refreash()

    def refreash(self):
        random_x= random.randint(-200,200)
        random_y= random.randint(-200,200)
        self.goto(random_x, random_y)        


class Snake():
    def __init__(self):
        self.snakes=[]
        self.create_snake()
        self.head= self.snakes[0]
        
    def create_snake(self):
        for position in starting_position:
            self.add_snake(position) 
                   
    def add_snake(self,position):
        snake=Turtle("square")
        snake.color("white")
        snake.penup()
        snake.speed("slowest")
        snake.goto(position)
        self.snakes.append(snake)
        
    def reset(self):
        for snoke in self.snakes:
            snoke.goto(1000,1000)
        self.snakes.clear()
        self.create_snake()
        self.head= self.snakes[0]
        
    def extend(self):
        self.add_snake(self.snakes[-1].position())
    
    def move(self):
        for seg_num in range(len(self.snakes)-1,0,-1):
            new_x=self.snakes[seg_num-1].xcor()
            new_y=self.snakes[seg_num-1].ycor()
            self.snakes[seg_num].goto(new_x, new_y)
        self.head.forward(move_distance)
        
    
    def up(self):    
        if self.head.heading() != down:
            self.head.setheading(up)
        
    def down(self):
        if self.head.heading() != up:
            self.head.setheading(down)
        
    def right(self):
        if self.head.heading() != left:
            self.head.setheading(right)
                    
    def left(self):
        if self.head.heading() != right:
            self.head.setheading(left)
        
        
    
        



snake= Snake()
food= Food()
scoreboard= Scoreboard()
screen.listen()

screen.onkey(snake.up,"Up")
screen.onkey(snake.down,"Down")
screen.onkey(snake.right,"Right")
screen.onkey(snake.left,"Left")



game_is_on= True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move()
    
    #Detect collision with food
    if snake.head.distance(food) < 15:
        food.refreash()
        snake.extend()
        scoreboard.increase_score()
        
   #detect collision with walls 
    if snake.head.xcor()> 300 or snake.head.xcor()<-300 or snake.head.ycor()>300 or snake.head.ycor()<-300:
        scoreboard.reset()
        
    #detect collision with tail
    for s in snake.snakes[1:]:
        if snake.head.distance(s) < 10:
            scoreboard.reset()
            snake.reset()