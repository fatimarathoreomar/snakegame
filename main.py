import turtle
import time
import random

#global varibales
food_shape = None
food_color = None
window = None
snake = []
head = None
delay_time = 0.1
direction = 'down'
WIDTH = 600
HEIGHT = 600
TURTLE_SIZE = 20
food = None
colors = ["#FF69B4", "#FF1493", "#FFB6C1", "#E75480","#FF6EB4","#DB7093"]
xcor_food = None
ycor_food = None
shapes = {
    0: 'circle',
    1: 'square',
    2: 'triangle',
}
X_RANGE = 0
Y_RANGE = 0

pen = None
score = 0
high_score = 0
#function to set mian screen
def set_screen():
    """"sets main screen"""
    global window
    window = turtle.Screen()
    # Half-width and half-height = movement boundary

    window.title("Hands_On Snake")
    window.bgcolor("white smoke")
    window.setup(width=WIDTH, height=HEIGHT)
    window.tracer(0)

#function to listen to screen events
def listen_events():
    window.listen()
    window.onkeypress(set_up_direction, 'Up')
    window.onkeypress(set_down_direction, 'Down')
    window.onkeypress(set_left_direction, 'Left')
    window.onkeypress(set_right_direction, 'Right')

#keyboard functions
def set_up_direction():
    global direction
    if direction!='down':
       direction ='up'

def set_down_direction():
    global direction
    if direction!="up":
      direction = 'down'

def set_left_direction():
    global direction
    if direction!='right':
       direction = 'left'

def set_right_direction():
    global direction
    if direction!='left':
       direction = 'right'
    #create the head
def create_head(is_initial=True):
    """Creates the snake head"""
    global head, snake
    #create the head
    head = turtle.Turtle()
    head.shape(shapes[1]) #20x20
    head.color('pink')
    head.speed(0)
    head.penup()
    if is_initial:
        head.goto(0,200)
    else:
        head.goto(0, 0)
    snake.append(head)

def move(x,y):
    if window._RUNNING:
        if direction != "stop":
            #stop
            # move segments
            move_segments()
            #move head
            move_head(x,y)




#to move head
def move_head(x,y):
    if direction == 'up':
        head.sety(y + TURTLE_SIZE)
    elif direction == 'down':
        head.sety(y - TURTLE_SIZE)
    elif direction == 'left':
        head.setx(x - TURTLE_SIZE)
    elif direction == 'right':
        head.setx(x + TURTLE_SIZE)


def move_segments():
    #move eavh segment in reverse order -> from last segment
    #move each segment to previous
    for i in range(len(snake)-1,0,-1):
        x = snake[i-1].xcor()
        y = snake[i-1].ycor()
        snake[i].goto(x,y)




def delay(delay_time):
    time.sleep(delay_time)

def get_color():
    global food_color
    index = random.randint(0, len(colors) - 1)
    food_color=colors[index]
    return food_color

def add_food():
    if window._RUNNING:
        global food
        #singlrton pattern
        if food == None:
            food = turtle.Turtle()
            move_food()



def check_body_collisions():
    #checks if the snake collides with its own body
    # if distance between head and any of the segments is less than turtle size
    #it means collisions
    for i,j in enumerate(snake):
        if i>0:
            if head.distance(j) < TURTLE_SIZE -1:
                #stop immediatly
                global direction
                direction = 'stop'
                delay(1)
                reset()


def eat_food():
    #check distance between head and food
    global food
    global head
    if head.distance(food)< TURTLE_SIZE-1:
        grow_snake()
        move_food()
        update_score(10)

# get random shape
def move_food():
    width = window.window_width()
    height = window.window_height()
    global food
    food.shape(get_shape())
    food.color(get_color())
    food.turtlesize(stretch_wid=0.5, stretch_len=0.5, outline=1)
    # spawn food at random location
    global xcor_food
    xcor_food = random.randint(-width // 2 + 20, width // 2 - 20)
    global ycor_food
    ycor_food = random.randint(-height // 2 + 20, height // 2 - 20)
    food.penup()
    food.goto(xcor_food, ycor_food)

def get_shape():
    global food_shape
    index = random.randint(0,len(shapes)-1)
    food_shape=shapes[index]
    return food_shape
def grow_snake():
    """Adds a new body segment"""
    new_segment = turtle.Turtle()
    new_segment.speed(0)
    new_segment.shape(food_shape)
    new_segment.color(food_color)  # lighter body color
    new_segment.penup()
    x, y = get_last_segment_position()
    new_segment.goto(x,y)
    snake.append(new_segment)

def get_last_segment_position():
    #last element of snake snake[-1]
    x = snake[-1].xcor()
    y = snake[-1].ycor()

    #direction
    if direction == 'up':
        y = y - TURTLE_SIZE
    elif direction == 'down':
        y = y + TURTLE_SIZE
    elif direction == 'right':
        x = x - TURTLE_SIZE
    elif direction == 'left':
        x = x + TURTLE_SIZE
    return  (x,y)


def check_collisions():
    #if head position x,y  is out of range (X_RANGE,Y_RANGE) meaning collision
    x = head.xcor()
    y = head.ycor()
    if x <= -300 or x >=300 or y <= -300 or y >= 300:
        #set direction
        global direction
        direction = 'stop'

        #reset screen
        delay(1)
        reset()

def reset():
    #hide all snake segmenst
    for t in snake:
        t.goto(40000,4000)
        #clear the snake
    snake.clear()
    #create new head
    create_head(is_initial=False)
    update_score(0,is_reset=True)

#create score
def create_score():
    global pen
    pen = turtle.Turtle()
    pen.penup()
    pen.hideturtle()
    pen.goto(0,220+Y_RANGE + 2 * TURTLE_SIZE)
    pen.color('pink')
    update_score(0)

#function for updating score
def update_score(s, is_reset=False):
    global score, high_score
    if is_reset:
        score=0
    else:
        score += s
    if score > high_score:
        high_score = score
    pen.clear()
    pen.write("Score: {0} | HighScore: {1}".format(score,high_score),
              align='center',
              font=('Arial',16,'normal'))

def update_screen():
    while window._RUNNING:
        #handle side collisions
        check_body_collisions()
        check_collisions()
        # get current coordinate
        x = head.xcor()
        y = head.ycor()
        # move head
        move(x,y)
        #checak if head touches food
        add_food()
        eat_food()
        #delay time
        delay(delay_time)
        #create food
        add_food()



        #get rid of update error
        window.update()







set_screen()
#listen to events
listen_events()
create_head()
create_score()
update_screen()
window.mainloop()
