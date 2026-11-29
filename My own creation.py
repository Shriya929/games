
import pgzrun
import random

WIDTH = 500
HEIGHT = 600

fruits = []
remove_fruits = []

fruit_names = [
    "apple", "banana", "blueberry",
    "grape", "orange", "pineapple"
]

score = 0
Time_up = False
time_left = 60


def create_fruit():
    if not Time_up:
        name = random.choice(fruit_names)

        f = Actor(name)
        f.x = random.randint(50, 450)
        f.y = -50

        fruits.append(f)


def draw():
    screen.fill("black")

    if not Time_up:
        screen.draw.text(
            "FRUIT PUNCH GAME!",
            center=(250, 30),
            fontsize=35,
            color="white"
        )

        for f in fruits:
            f.draw()

        screen.draw.text(
            "Score = " + str(score),
            (20, 70),
            fontsize=25,
            color="white"
        )

        screen.draw.text(
            "Time = " + str(time_left),
            (350, 70),
            fontsize=25,
            color="white"
        )

    if Time_up:
        screen.fill("green")

        screen.draw.text(
            "Time's up!",
            center=(250, 200),
            fontsize=45,
            color="white"
        )

        screen.draw.text(
            "Your final score is " + str(score),
            center=(250, 280),
            fontsize=30,
            color="white"
        )

        screen.draw.text(
            "Press SPACE to restart",
            center=(250, 350),
            fontsize=25,
            color="white"
        )


def update():
    if not Time_up:
        for f in fruits:
            f.y = f.y + 3

            if f.top > HEIGHT:
                remove_fruits.append(f)

        for f in remove_fruits:
            if f in fruits:
                fruits.remove(f)

        remove_fruits.clear()


def on_mouse_down(pos, button):
    global score

    if not Time_up and button == mouse.LEFT:
        for f in fruits:
            if f.collidepoint(pos):
                score = score + 10
                remove_fruits.append(f)
                break

        for f in remove_fruits:
            if f in fruits:
                fruits.remove(f)

        remove_fruits.clear()


def countdown():
    global time_left, Time_up

    if not Time_up:
        time_left = time_left - 1

        if time_left <= 0:
            Time_up = True


def restart_game():
    global score, time_left, Time_up

    score = 0
    time_left = 60
    Time_up = False

    fruits.clear()
    remove_fruits.clear()


def on_key_down(key):
    if key == keys.SPACE and Time_up:
        restart_game()


clock.schedule_interval(create_fruit, 0.8)
clock.schedule_interval(countdown, 1)

pgzrun.go()
