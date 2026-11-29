"""
Virtual Cities!

Instructions and Documentation:
https://gist.github.com/mrsharp-milken/21c48a631c51849a83bf6f05ea9c8b86
"""

from Scene3D import Scene3D


from Scene3D import Scene3D
import math
import random


# ============================================================
# THE OLD NIGHT KINGDOM
# An ancient NightWing city built into enormous ravines.
# ============================================================

def main():
    scene = Scene3D()

    setup_lights(scene)
    setup_cameras(scene)

    draw_terrain(scene)
    draw_canyon_walls(scene)
    draw_stars_and_moon(scene)

    # The ancient city
    draw_lower_city(scene)
    draw_upper_city(scene)
    draw_bridges(scene)

    # Important buildings
    draw_royal_palace(scene, 0, -175)
    draw_grand_library(scene, -105, -65)
    draw_knowledge_hall(scene, 110, -65)

    # Details throughout the kingdom
    draw_plaza(scene, 0, 45)
    draw_statues(scene)
    draw_towers(scene)
    draw_cave_lights(scene)

    scene.save_scene("old_night_kingdom.html", "The Old Night Kingdom")


# ============================================================
# LIGHTING AND CAMERAS
# ============================================================

def setup_lights(scene):
    scene.add_point_light(0, 220, 0, 100, 90, 150, 1.0)
    scene.add_point_light(-180, 100, -100, 100, 70, 160, 0.8)
    scene.add_point_light(180, 100, -100, 100, 70, 160, 0.8)
    scene.add_point_light(0, 80, 180, 100, 80, 150, 0.7)


def setup_cameras(scene):
    # Main view looking into the ancient city
    scene.add_camera(0, 18, 330, 180)

    # View from inside the kingdom
    scene.add_camera(0, 35, 100, 180)

    # View of the palace and upper city
    scene.add_camera(0, 100, -30, 180)


# ============================================================
# COLORS
# ============================================================

BLACK_STONE = (22, 20, 35)
DARK_STONE = (38, 32, 55)
PURPLE_STONE = (55, 42, 78)
LIGHT_STONE = (85, 75, 105)
SILVER = (150, 145, 180)
DARK_PURPLE = (45, 20, 75)
WINDOW_COLOR = (15, 8, 35)
GLOW_PURPLE = (125, 65, 190)
GOLD = (190, 155, 75)


# ============================================================
# TERRAIN
# ============================================================

def draw_terrain(scene):
    # Huge dark stone floor
    scene.add_box(0, -5, 0, 650, 10, 650,
                  *BLACK_STONE)

    # Raised stone pathways
    scene.add_box(0, 1, 70, 300, 2, 35,
                  *DARK_STONE)

    scene.add_box(0, 1, -80, 280, 2, 30,
                  *DARK_STONE)

    # Rocky platforms at the bottom of the ravine
    for x in [-170, -110, 110, 170]:
        scene.add_box(x, 3, 0, 45, 6, 180,
                      *DARK_STONE)


def draw_canyon_walls(scene):
    # The enormous walls surrounding the kingdom
    scene.add_box(-275, 110, 0, 70, 230, 650,
                  *BLACK_STONE)

    scene.add_box(275, 110, 0, 70, 230, 650,
                  *BLACK_STONE)

    # Back wall
    scene.add_box(0, 110, -300, 600, 230, 70,
                  *BLACK_STONE)

    # Jagged rocky peaks above the city
    for x in range(-250, 251, 65):
        height = random.randint(35, 100)

        scene.add_cone(x, 225 + height / 2, -270,
                       35, height, *DARK_STONE)

        scene.add_cone(x + 20, 215 + height / 2, 285,
                       40, height, *DARK_STONE)

    # High ledges carved into the canyon walls
    for y in [35, 75, 115, 155]:
        scene.add_box(-230, y, 0, 45, 8, 570,
                      *PURPLE_STONE)

        scene.add_box(230, y, 0, 45, 8, 570,
                      *PURPLE_STONE)


# ============================================================
# THE MOON AND STARS
# ============================================================

def draw_stars_and_moon(scene):
    # Large bright moon above the kingdom
    scene.add_sphere(0, 285, -260, 35,
                     220, 220, 240)

    # A darker outline behind the moon
    scene.add_sphere(0, 285, -265, 38,
                     55, 45, 75)

    # Stars scattered through the sky
    random.seed(12)

    for i in range(150):
        x = random.randint(-290, 290)
        y = random.randint(190, 310)
        z = random.randint(-240, 240)

        size = random.uniform(0.8, 2.2)

        scene.add_sphere(x, y, z, size,
                         200, 195, 230)


# ============================================================
# BUILDINGS AND HOMES
# ============================================================

def draw_nightwing_house(scene, cx, cy, cz, size=1):
    # A home carved into the canyon walls
    width = 18 * size
    height = 15 * size
    depth = 15 * size

    scene.add_box(cx, cy, cz,
                  width, height, depth,
                  *DARK_STONE)

    # Roof
    scene.add_cone(cx, cy + height / 2 + 4 * size, cz,
                   13 * size, 10 * size,
                   *PURPLE_STONE)

    # Entrance
    scene.add_box(cx, cy - 2 * size,
                  cz - depth / 2 - 0.5,
                  4 * size, 7 * size, 1,
                  *WINDOW_COLOR)

    # Glowing windows
    for offset in [-5, 5]:
        scene.add_box(cx + offset * size,
                      cy + 2 * size,
                      cz - depth / 2 - 0.6,
                      2 * size, 4 * size, 1,
                      *GLOW_PURPLE)


def draw_lower_city(scene):
    # Homes and small buildings at the bottom of the ravine
    for x in range(-165, 166, 45):
        for z in range(-25, 150, 55):
            if abs(x) < 35 and z < 100:
                continue

            draw_nightwing_house(
                scene, x, 16, z, 0.8
            )

    # Lower-level market and gathering buildings
    for x in [-120, -60, 60, 120]:
        scene.add_box(x, 12, 115,
                      28, 24, 25,
                      *PURPLE_STONE)

        scene.add_box(x, 26, 115,
                      32, 4, 29,
                      *DARK_STONE)


def draw_upper_city(scene):
    # Wealthier homes high up on the canyon walls
    for z in range(-210, 211, 65):
        draw_nightwing_house(scene, -230, 50, z, 1.1)
        draw_nightwing_house(scene, 230, 50, z, 1.1)

    # Grand homes closer to the moon
    for z in [-190, -100, 0, 100, 190]:
        draw_nightwing_house(scene, -225, 95, z, 1.35)
        draw_nightwing_house(scene, 225, 95, z, 1.35)

    # Highest royal residences
    for x in [-200, -100, 100, 200]:
        draw_nightwing_house(scene, x, 145, -235, 1.5)


# ============================================================
# BRIDGES
# ============================================================

def draw_bridges(scene):
    # Bridges connecting the two sides of the ravine
    for z in [-190, -90, 10, 110, 210]:
        scene.add_box(0, 38, z,
                      470, 5, 12,
                      *LIGHT_STONE)

        # Bridge railings
        scene.add_box(0, 44, z - 6,
                      470, 7, 3,
                      *DARK_STONE)

        scene.add_box(0, 44, z + 6,
                      470, 7, 3,
                      *DARK_STONE)

        # Small decorative pillars
        for x in range(-210, 211, 70):
            scene.add_box(x, 49, z - 6,
                          5, 10, 5,
                          *PURPLE_STONE)

            scene.add_box(x, 49, z + 6,
                          5, 10, 5,
                          *PURPLE_STONE)


# ============================================================
# ROYAL PALACE
# ============================================================

def draw_royal_palace(scene, cx, cz):
    # Large raised palace platform
    scene.add_box(cx, 8, cz,
                  150, 16, 105,
                  *LIGHT_STONE)

    # Main palace structure
    scene.add_box(cx, 42, cz,
                  105, 55, 75,
                  *DARK_STONE)

    # Raised central section
    scene.add_box(cx, 76, cz - 5,
                  65, 18, 55,
                  *PURPLE_STONE)

    # Main roof
    scene.add_cone(cx, 100, cz - 5,
                   48, 30, *DARK_PURPLE)

    # Side towers
    for x in [-65, 65]:
        for z in [-42, 42]:
            scene.add_cylinder(cx + x, 45, cz + z,
                               12, 75, *LIGHT_STONE)

            scene.add_cone(cx + x, 91, cz + z,
                           15, 25, *DARK_PURPLE)

            scene.add_sphere(cx + x, 106, cz + z,
                             3, *SILVER)

    # Tall central tower
    scene.add_cylinder(cx, 83, cz - 5,
                       13, 75, *PURPLE_STONE)

    scene.add_cone(cx, 130, cz - 5,
                   19, 35, *DARK_PURPLE)

    scene.add_sphere(cx, 149, cz - 5,
                     4, *SILVER)

    # Palace windows
    for x in [-35, -15, 15, 35]:
        scene.add_box(cx + x, 43, cz - 38,
                      5, 13, 2,
                      *GLOW_PURPLE)

    # Main entrance
    scene.add_box(cx, 27, cz - 39,
                  18, 30, 3,
                  *WINDOW_COLOR)

    # Grand staircase
    for i in range(8):
        scene.add_box(cx, 2 + i * 2, cz - 65 + i * 4,
                      55 - i * 3, 4, 8,
                      *LIGHT_STONE)

    # Palace banners
    for x in [-45, 45]:
        scene.add_cylinder(cx + x, 67, cz - 40,
                           1, 30, *SILVER)

        scene.add_box(cx + x, 55, cz - 40,
                      8, 18, 1,
                      *DARK_PURPLE)


# ============================================================
# THE GRAND LIBRARY
# ============================================================

def draw_grand_library(scene, cx, cz):
    # Library building
    scene.add_box(cx, 24, cz,
                  75, 48, 65,
                  *PURPLE_STONE)

    # Roof
    scene.add_cone(cx, 56, cz,
                   45, 22, *DARK_PURPLE)

    # Tall entrance
    scene.add_box(cx, 17, cz - 33,
                  12, 25, 2,
                  *WINDOW_COLOR)

    # Glowing windows
    for x in [-25, -10, 10, 25]:
        scene.add_box(cx + x, 28, cz - 34,
                      4, 12, 2,
                      *GLOW_PURPLE)

    # Decorative library columns
    for x in [-30, 30]:
        for z in [-20, 20]:
            scene.add_cylinder(cx + x, 25, cz + z,
                               3, 50, *LIGHT_STONE)

    # Shelves visible through the front
    for y in [12, 20, 28, 36]:
        scene.add_box(cx, y, cz - 29,
                      50, 2, 2,
                      *BLACK_STONE)


# ============================================================
# GREAT HALL OF KNOWLEDGE
# ============================================================

def draw_knowledge_hall(scene, cx, cz):
    scene.add_box(cx, 26, cz,
                  75, 52, 65,
                  *DARK_STONE)

    # Tall roof
    scene.add_cone(cx, 65, cz,
                   48, 28, *PURPLE_STONE)

    # Front pillars
    for x in [-28, -14, 14, 28]:
        scene.add_cylinder(cx + x, 25, cz - 34,
                           3, 50, *SILVER)

    # Windows
    for x in [-23, 0, 23]:
        scene.add_box(cx + x, 32, cz - 34,
                      7, 16, 2,
                      *GLOW_PURPLE)

    # Symbol above the entrance
    scene.add_sphere(cx, 55, cz - 37,
                     5, *SILVER)


# ============================================================
# CENTRAL PLAZA
# ============================================================

def draw_plaza(scene, cx, cz):
    # Large circular-looking plaza made from overlapping shapes
    scene.add_cylinder(cx, 2, cz,
                       65, 4, *LIGHT_STONE)

    scene.add_cylinder(cx, 4.5, cz,
                       48, 1, *DARK_STONE)

    # Central moon monument
    scene.add_cylinder(cx, 13, cz,
                       5, 18, *PURPLE_STONE)

    scene.add_sphere(cx, 25, cz,
                     11, *SILVER)

    # Decorative stone pillars around the plaza
    for i in range(12):
        angle = i * math.pi / 6

        x = cx + 53 * math.cos(angle)
        z = cz + 53 * math.sin(angle)

        scene.add_cylinder(x, 9, z,
                           3, 18, *PURPLE_STONE)

        scene.add_sphere(x, 20, z,
                         3, *GLOW_PURPLE)


# ============================================================
# STATUES
# ============================================================

def draw_statues(scene):
    # Ancient NightWing statues around the city
    positions = [
        (-150, 70, -150),
        (150, 70, -150),
        (-150, 15, 120),
        (150, 15, 120)
    ]

    for x, y, z in positions:
        # Pedestal
        scene.add_box(x, y, z,
                      12, 20, 12,
                      *DARK_STONE)

        # Dragon-like statue body
        scene.add_sphere(x, y + 17, z,
                         7, *LIGHT_STONE)

        # Wings
        scene.add_ellipsoid(x - 8, y + 20, z,
                            7, 2, 5, *PURPLE_STONE)

        scene.add_ellipsoid(x + 8, y + 20, z,
                            7, 2, 5, *PURPLE_STONE)

        # Head
        scene.add_sphere(x, y + 27, z,
                         4, *SILVER)


# ============================================================
# WATCHTOWERS
# ============================================================

def draw_towers(scene):
    positions = [
        (-235, -250),
        (235, -250),
        (-235, 250),
        (235, 250)
    ]

    for x, z in positions:
        scene.add_cylinder(x, 65, z,
                           13, 130, *DARK_STONE)

        scene.add_cone(x, 145, z,
                       18, 35, *DARK_PURPLE)

        scene.add_sphere(x, 164, z,
                         3, *SILVER)

        # Glowing tower windows
        for y in [35, 65, 95]:
            scene.add_box(x, y, z - 13,
                          4, 12, 2,
                          *GLOW_PURPLE)


# ============================================================
# CAVE LIGHTS
# ============================================================

def draw_cave_lights(scene):
    # Purple lights inside the canyon walls
    for y in [20, 55, 90, 125]:
        for z in range(-230, 231, 75):
            scene.add_sphere(-247, y, z,
                             3, *GLOW_PURPLE)

            scene.add_sphere(247, y, z,
                             3, *GLOW_PURPLE)

    # Lights along the main pathways
    for z in range(-100, 181, 40):
        scene.add_sphere(-130, 5, z,
                         2, *GLOW_PURPLE)

        scene.add_sphere(130, 5, z,
                         2, *GLOW_PURPLE)


# ============================================================
# RUN THE SCENE
# ============================================================

main()
