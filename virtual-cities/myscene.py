
"""
Virtual Cities - NightWing Kingdom

Instructions and Documentation:
https://gist.github.com/mrsharp-milken/21c48a631c51849a83bf6f05ea9c8b86
"""

from Scene3D import Scene3D
import random
import math


# ==================================================
# MAIN FUNCTION
# ==================================================

def main():
    scene = Scene3D()

    setup_lights(scene)
    setup_cameras(scene)
    add_ground(scene)

    # Build the castle
    draw_castle(scene, 0, 0)

    # ==============================================
    # DENSE FOREST AROUND NIGHTWING KINGDOM
    # ==============================================

    random.seed(12)

    for z in range(-475, 476, 40):
        for x in range(-475, 476, 40):

            # Leave space for the castle and bridge
            if -115 <= x <= 115 and -160 <= z <= 115:
                continue

            # Randomly spread the trees
            if random.random() < 0.65:
                add_treegroup(
                    scene,
                    x + random.randint(-8, 8),
                    z + random.randint(-8, 8),
                    random.randint(9, 14),
                    ry=random.randint(0, 360)
                )

            # Add bushes between trees
            if random.random() < 0.45:
                add_bush(
                    scene,
                    x + random.randint(-12, 12),
                    z + random.randint(-12, 12)
                )

    # ==============================================
    # MOUNTAIN RANGES
    # ==============================================

    add_mountainrange(scene, 450, 0, 0)
    add_mountainrange(scene, -450, 100, 0, ry=180)
    add_mountainrange(scene, 400, 150, 450)
    add_mountainrange(scene, 400, -450, 0, ry=90)
    add_mountainrange(scene, -400, 450, 0, ry=90)
    add_mountainrange(scene, -100, 400, 0, ry=90)
    add_mountainrange(scene, 150, -400, 0, ry=90)
    add_mountainrange(scene, 750, -400, 0, ry=90)
    add_mountainrange(scene, -250, -200, -200, ry=90)
    add_mountainrange(scene, -450, 300, -200, ry=60)

    # ==============================================
    # SAVE THE SCENE
    # ==============================================

    scene.save_scene("myscene.html", "NightWing Kingdom")


# ==================================================
# TREE GROUPS
# ==================================================

def add_treegroup(scene, cx, cz, height, ry=0):

    group = scene.add_group(cx, 0, cz, 0, ry, 0)

    # Tree 1
    group.add_cylinder(0, height/2, 0, 0.5, height, 102, 51, 0)
    group.add_cone(0, 7, 0, 3, 10, 0, 50, 0)
    group.add_cone(0, 9, 0, 2.5, 7, 0, 50, 0)
    group.add_cone(0, 11.25, 0, 2, 7, 0, 50, 0)

    # Tree 2
    group.add_cylinder(-5, height/2, -5, 0.5, height, 102, 51, 0)
    group.add_cone(-5, 7, -5, 3, 10, 0, 50, 0)
    group.add_cone(-5, 9, -5, 2.5, 7, 0, 50, 0)
    group.add_cone(-5, 11.25, -5, 2, 7, 0, 50, 0)

    # Tree 3
    group.add_cylinder(7, height/2, 10, 0.5, height, 102, 51, 0)
    group.add_cone(7, 7, 10, 3, 10, 0, 50, 0)
    group.add_cone(7, 9, 10, 2.5, 7, 0, 50, 0)
    group.add_cone(7, 11.25, 10, 2, 7, 0, 50, 0)

    # Tree 4
    group.add_cylinder(3, height/2, 20, 0.5, height, 102, 51, 0)
    group.add_cone(3, 7, 20, 3, 10, 0, 50, 0)
    group.add_cone(3, 9, 20, 2.5, 7, 0, 50, 0)
    group.add_cone(3, 11.25, 20, 2, 7, 0, 50, 0)

    # Tree 5
    group.add_cylinder(3, height/2, 15, 0.5, height, 102, 51, 0)
    group.add_cone(3, 7, 15, 3, 10, 0, 50, 0)
    group.add_cone(3, 9, 15, 2.5, 7, 0, 50, 0)
    group.add_cone(3, 11.25, 15, 2, 7, 0, 50, 0)


# ==================================================
# BUSHES
# ==================================================

def add_bush(scene, cx, cz):

    group = scene.add_group(cx, 0, cz, 0, 0, 0)

    green1 = (25, 75, 35)
    green2 = (35, 100, 40)
    green3 = (45, 115, 50)

    # Main bush
    group.add_sphere(0, 3, 0, 4, *green1)
    group.add_sphere(-3, 3, 1, 3, *green2)
    group.add_sphere(3, 3, 1, 3, *green2)
    group.add_sphere(0, 4, -3, 3, *green3)
    group.add_sphere(0, 5, 2, 3, *green3)

    # Lower leaves
    group.add_sphere(-4, 1.5, 0, 2, *green1)
    group.add_sphere(4, 1.5, 0, 2, *green1)


# ==================================================
# LIGHTING
# ==================================================

def setup_lights(scene):

    scene.add_point_light(-100, 200, 0, 200, 200, 200, 1.0)
    scene.add_point_light(100, 200, 0, 200, 200, 200, 1.0)
    scene.add_point_light(0, 0, -100, 200, 200, 200, 1.0)
    scene.add_point_light(0, 0, 100, 200, 200, 200, 1.0)


# ==================================================
# CAMERAS
# ==================================================

def setup_cameras(scene):

    scene.add_camera(0, 0, 0, 0)
    scene.add_camera(-6.79, 161.98, 464.70, 0)
    scene.add_camera(1.49, 71.26, 309.97, 0)
    scene.add_camera(-1.43, 76.87, -271.78, 180)
    scene.add_camera(-1.43, 76.87, -271.7, 180)



# ==================================================
# CASTLE
# ==================================================

def draw_castle(scene, cx, cz):

    stone = (105, 105, 115)
    dark_stone = (65, 65, 75)
    roof = (35, 35, 50)
    wood = (95, 48, 20)
    gold = (210, 170, 55)
    window = (20, 25, 45)

    # Floor
    scene.add_box(cx, 1, cz, 88, 2, 78, 120, 115, 105)

    # Back wall
    scene.add_box(cx, 20, cz+42, 100, 40, 6, *stone)

    # Left wall
    scene.add_box(cx-47, 20, cz, 6, 40, 84, *stone)

    # Right wall
    scene.add_box(cx+47, 20, cz, 6, 40, 84, *stone)

    # Front walls
    scene.add_box(cx-32, 20, cz-42, 40, 40, 6, *stone)
    scene.add_box(cx+32, 20, cz-42, 40, 40, 6, *stone)

    # Wall above entrance
    scene.add_box(cx, 36, cz-42, 24, 8, 6, *dark_stone)

    # Front and back wall decorations
    for i in range(10):
        x = cx - 45 + i*10

        scene.add_box(x, 44, cz-42, 5, 6, 6, *dark_stone)
        scene.add_box(x, 44, cz+42, 5, 6, 6, *dark_stone)

    # Side wall decorations
    for i in range(9):
        z = cz - 35 + i*9

        scene.add_box(cx-47, 44, z, 6, 6, 5, *dark_stone)
        scene.add_box(cx+47, 44, z, 6, 6, 5, *dark_stone)

    # Four corner towers
    tower_positions = [
        (cx-47, cz-42),
        (cx+47, cz-42),
        (cx-47, cz+42),
        (cx+47, cz+42)
    ]

    for x, z in tower_positions:

        # Tower body
        scene.add_cylinder(x, 32, z, 9, 64, *dark_stone)

        # Pointed roof
        scene.add_cone(x, 77, z, 12, 26, *roof)

        # Gold decoration
        scene.add_sphere(x, 91, z, 1.5, *gold)

        # Tower details
        for i in range(8):
            angle = i * math.pi / 4

            bx = x + 9 * math.cos(angle)
            bz = z + 9 * math.sin(angle)

            scene.add_box(bx, 66, bz, 4, 7, 4, *stone)

    # Main castle building
    scene.add_box(cx, 24, cz+7, 42, 48, 40, *stone)

    # Main roof
    scene.add_cone(cx, 59, cz+7, 27, 24, *roof)

    # Front windows
    for x in [-14, -7, 7, 14]:
        scene.add_box(cx+x, 30, cz-13, 3, 8, 1, *window)

    # Back windows
    for x in [-14, -7, 7, 14]:
        scene.add_box(cx+x, 30, cz+27, 3, 8, 1, *window)

    # Side windows
    for z in [-5, 7, 19]:
        scene.add_box(cx-21, 30, cz+z, 1, 8, 3, *window)
        scene.add_box(cx+21, 30, cz+z, 1, 8, 3, *window)

    # Gate
    scene.add_box(cx-6, 12, cz-45, 12, 24, 3, *wood)
    scene.add_box(cx+6, 12, cz-45, 12, 24, 3, *wood)

    # Gate supports
    for y in [5, 12, 19]:
        scene.add_box(cx, y, cz-47, 24, 2, 1, *dark_stone)

    # Gold doorknobs
    scene.add_sphere(cx-3, 12, cz-49, 1, *gold)
    scene.add_sphere(cx+3, 12, cz-49, 1, *gold)

    # Bridge
    scene.add_box(cx, 1, cz-62, 26, 2, 30, 100, 100, 105)
    scene.add_box(cx-14, 3, cz-62, 2, 5, 30, *dark_stone)
    scene.add_box(cx+14, 3, cz-62, 2, 5, 30, *dark_stone)

    # Entrance decoration
    scene.add_box(cx, 40, cz-47, 28, 3, 4, *dark_stone)
    scene.add_sphere(cx, 42, cz-50, 2, *gold)


# ==================================================
# GROUND AND ENVIRONMENT
# ==================================================

def add_ground(scene):

    # Ground
    scene.add_box(0, -25, 0, 1000, 50, 1000, 0, 100, 0)

    # Ceiling
    scene.add_box(0, 500, 0, 1000, 10, 1000, 4, 4, 38)

    # Walls
    scene.add_box(0, 250, 500, 1000, 500, 10, 4, 4, 38)
    scene.add_box(0, -25, -500, 1000, 1050, 10, 4, 4, 38)
    scene.add_box(500, -25, 0, 10, 1050, 2000, 4, 4, 38)
    scene.add_box(-500, -25, 0, 10, 1050, 2000, 4, 4, 38)


# ==================================================
# MOUNTAIN RANGES
# ==================================================

def add_mountainrange(scene, cx, cz, height, ry=0):

    group = scene.add_group(cx, 0, cz, 0, ry, 0)

    # Dark mountain peaks
    group.add_cone(0, 150, 0, 100, 300, 30, 30, 30)
    group.add_cone(0, 100, -125, 100, 200, 30, 30, 30)
    group.add_cone(0, 125, -220, 100, 250, 30, 30, 30)

    # Snow caps
    group.add_cone(0, 270, 0, 25, 100, 255, 255, 255)
    group.add_cone(0, 175, -125, 35, 100, 255, 255, 255)
    group.add_cone(0, 200, -220, 40, 125, 255, 255, 255)


# ==================================================
# OPTIONAL MESHES
# ==================================================

def add_meshes(scene):

    scene.add_mesh(
        "meshes/cow.obj",
        1, 1, -7,
        0, 0, 0,
        1, 1, 1,
        0, 255, 255
    )

    scene.add_textured_mesh(
        "meshes/smokestack/medres.obj",
        "meshes/smokestack/medres.mtl",
        0, 18, -20,
        0, 180, 0,
        10, 10, 10,
        0
    )


# ==================================================
# RUN THE PROGRAM
# ==================================================

main()
