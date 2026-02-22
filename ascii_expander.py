import random

class Room:
    def __init__(self, x, y, w, h):
        self.x = x
        self.y = y
        self.w = w
        self.h = h

    def get_piece(self, x, y):
        char = " "

        left = self.x == x
        right = self.x + self.w - 1 == x
        up = self.y == y
        down = self.y + self.h - 1 == y
        if left:
            if up:
                char = "┌"
            elif down:
                char = "└"
            else:
                char = "│"
        elif right:
            if up:
                char = "┐"
            elif down:
                char = "┘"
            else:
                char = "│"
        elif up or down:
            char = "─"

        return RoomPiece(self, char)


class RoomPiece:
    def __init__(self, parent, char):
        self.parent = parent
        self.char = char

    def __repr__(self):
        return self.char


class Hallway:
    def __init__(self, x, y, parent):
        self.x = x
        self.y = y
        self.depth = 0 if parent is None else parent.depth + 1
        self.parent = parent

    def __repr__(self):
        return '╳'

    def expansion_chance(self):
        return 0.5 ** self.depth


class Dungeon:
    def __init__(self):
        self.points = {}
        self.width = 0
        self.height = 0

    def put(self, x, y, object):
        self.width = max(self.width, x + 1)
        self.height = max(self.height, y + 1)
        self.points[(x, y)] = object

    def empty(self, x, y):
        return (x, y) not in self.points

    def place_room(self, x, y, w, h):
        for i in range(x, x + w):
            for j in range(y, y + h):
                if not self.empty(i, j):
                    return False
        room = Room(x, y, w, h)
        for i in range(x, x + w):
            for j in range(y, y + h):
                self.put(i, j, room.get_piece(i, j))
        return True

    def __repr__(self):
        s = ""
        for y in range(0, self.height):
            for x in range(0, self.width):
                s += str(self.points.get((x, y), " "))
            s += "\n"
        return s


class DungeonGenerator:
    EXPAND_DOWN = 1 << 1
    EXPAND_RIGHT = 1 << 2
    
    def __init__(self, min_rooms):
        self.min_rooms = min_rooms
        self.hallways = []
        self.rooms = 0
        self.dungeon = Dungeon()

    def build_room(self, x, y, w, h, from_left=False):
        while w >= 3 and h >= 3:
            if self.dungeon.place_room(x - w * from_left, y, w, h):
                self.rooms += 1
                hallway_chance = self.rooms / (4 * self.min_rooms)
                if self.rooms < self.min_rooms or random.random() > hallway_chance:
                   self.expand_hallway((x + w, y + round(h / 2)), (x + round(w / 2), y + h))
                return True
            w -= 1
            h -= 1
        return False

    def expand_hallway(self, right, down, parent=None):
        down_empty = self.dungeon.empty(*down)
        right_empty = self.dungeon.empty(*right)
        if not right_empty and not down_empty:
            return
        direction = random.random()
        if direction <= 0.2 and down_empty:
            direction = DungeonGenerator.EXPAND_DOWN
        elif direction <= 0.4 and right_empty:
            direction = DungeonGenerator.EXPAND_RIGHT
        else:
            direction = DungeonGenerator.EXPAND_DOWN | DungeonGenerator.EXPAND_RIGHT

        if direction & DungeonGenerator.EXPAND_DOWN and down_empty:
            hallway = Hallway(*down, parent)
            self.hallways.append(hallway)
            self.dungeon.put(*down, hallway)
        if direction & DungeonGenerator.EXPAND_RIGHT and right_empty:
            hallway = Hallway(*right, parent)
            self.hallways.append(hallway)
            self.dungeon.put(*right, hallway)

    def expand(self):
        old_hallways, self.hallways = self.hallways, []
        for hallway in old_hallways:
            right = hallway.x + 1, hallway.y
            down = hallway.x, hallway.y + 1
            if random.random() < hallway.expansion_chance():
                self.expand_hallway(right, down, parent=hallway)
            else:
                room_w = random.randint(5, 7)
                room_h = random.randint(5, 7)
                direction = random.random()
                down_empty = self.dungeon.empty(*down)
                right_empty = self.dungeon.empty(*right)
                if direction <= 0.5 and down_empty:
                    direction = DungeonGenerator.EXPAND_DOWN
                elif right_empty:
                    direction = DungeonGenerator.EXPAND_RIGHT
                else:
                    continue
                position = down if direction & DungeonGenerator.EXPAND_DOWN else right
                self.build_room(*position, room_w, room_h)

generator = DungeonGenerator(30)
generator.build_room(0, 0, 3, 3)
while generator.hallways:
    generator.expand()
print(generator.dungeon)
