from turtle import Turtle
starting_position= [(0,0),(-20,0),(-40,0)]
move_distance=20
up=90
down=270
right=0
left=180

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