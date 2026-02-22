import random
import numpy
import turtle
import math
import time

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)
turtle.tracer(0, 0)

def fill_rectangle(x, y, w, h):
    pen.up()
    pen.goto((x, y))
    pen.down()
    pen.begin_fill()
    pen.forward(w)
    pen.right(90)
    pen.forward(h)
    pen.right(90)
    pen.forward(w)
    pen.right(90)
    pen.forward(h)
    pen.right(90)
    pen.end_fill()


def snap_tile(n, m=1):
    return math.floor(((n + m - 1) / m) * m)

 
def point_in_circle(radius):
    t = 2 * math.pi * random.random()
    u = random.random() + random.random()
    r = radius * (2 - u if u > 1 else u)
    return [snap_tile(r * math.cos(t)), snap_tile(r * math.sin(t))]


def overlapping_rooms(cell_count, radius):
    rooms = []
    for _ in range(cell_count):
        point = point_in_circle(radius)
        size = snap_tile(numpy.random.normal() * radius)
        rooms.append([point, [size, size]])
    return rooms


def draw_rooms(rooms):
    pen.clear()
    for loc, size in rooms:
        fill_rectangle(*loc, *size)
    turtle.update()


def point_in(point, rect):
    horizontal = rect[0][0] <= point[0] <= rect[0][0] + rect[1][0]
    vertical = rect[0][1] <= point[1] <= rect[0][1] + rect[1][1]
    return horizontal and vertical


def overlapping(roomA, roomB):
    x, y = roomA[0]
    w, h = roomA[1]

    return point_in((x, y), roomB) or point_in((x + w, y), roomB) or \
            point_in((x, y + h), roomB) or point_in((x + w, y + h), roomB)


def overlaps_exist(rooms):
    for room in rooms:
        for room2 in rooms:
            if overlapping(room, room2):
                return True
    return False


def normalize(vel):
    magnitude = (vel[0] ** 2 + vel[1] ** 2) ** 0.5
    return vel[0] / magnitude, vel[1] / magnitude


def separate_rooms(rooms):
    while overlaps_exist(rooms):
        for room in rooms:
            for room2 in rooms:
                if overlapping(room, room2):
                    centerA = room [0][0] + room [1][0] / 2, room [0][1] + room [1][1] / 2
                    centerB = room2[0][0] + room2[1][0] / 2, room2[0][1] + room2[1][1] / 2
                    vel = centerA[0] - centerB[0], centerA[1] - centerB[1]
                    if vel == (0, 0):
                        vel = point_in_circle(1)
                    room[0][0] += vel[0]
                    room[0][1] += vel[1]
        draw_rooms(rooms)
        time.sleep(1)
        print("next")


separate_rooms(overlapping_rooms(10, 15))
