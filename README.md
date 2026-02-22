# Dungeon Drawers

I was working on a roguelike dungeon crawler, and needed some algorithm to generate dungeons. I designed a few, and then made them visually output so that I could view the results. 

The [ASCII Expander](./ascii_expander.py) generates rooms, and then grows down and to the right, before outputting an ASCII dungeon drawing to the command line. 

The [Turtle Drawer](./turtle_drawer.py) randomly expands outwards given a circular radius, and checks for overlap, before drawing with turtle.

These are simple, but ended up pretty cool and functional. Satisfying to run over and over!
