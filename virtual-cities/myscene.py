"""
Virtual Cities!

Instructions and Documentation:
https://gist.github.com/mrsharp-milken/21c48a631c51849a83bf6f05ea9c8b86
"""

from Scene3D import Scene3D

def main():
    scene = Scene3D()

    setup_lights(scene)
    setup_cameras(scene)
    add_ground(scene)

    draw_castle(scene, 0, 0)


    # TODO (Task 1): call draw_tree to plant a tree. Remember to pass scene first!

     # DENSE FOREST AROUND NIGHTWING KINGDOM

    import random
    random.seed(12)

    for z in range(-475, 476, 25):
        for x in range(-475, 476, 25):

            # Leave space for the castle and bridge
            if -115 <= x <= 115 and -160 <= z <= 115:
                continue

            # Randomly spread the trees
            if random.random() < 0.85:
                add_treegroup(
                    scene,
                    x + random.randint(-8, 8),
                    z + random.randint(-8, 8),
                    random.randint(9, 14),
                    ry=random.randint(0, 360)
                )

            # Add bushes between the trees
            if random.random() < 0.75:
                add_bush(
                    scene,
                    x + random.randint(-12, 12),
                    z + random.randint(-12, 12)
                )



    add_mountainrange(scene, 450, 0, 0) #mountainrange 1
    add_mountainrange(scene, -450, 100, 0, ry=180) #mountainrange 2
    add_mountainrange(scene, 400, 150, 450,) #mountainrange 3
    add_mountainrange(scene, 400, -450, 0, ry=90) #mountainrange 4
    add_mountainrange(scene, -400, 450, 0, ry=90) #mountainrange 5
    add_mountainrange(scene, -100, 400, 0, ry=90) #mountainrange 5
    add_mountainrange(scene, 150, -400, 0, ry=90) #mountainrange 6
    add_mountainrange(scene, 750, -400, 0, ry=90) #mountainrange 7
    add_mountainrange(scene, -250, -200, -200, ry=90) #mountainrange 8
    add_mountainrange(scene, -450, 300, -200, ry=60) #mountainrange 9


    # add_mountains(scene, -450, 0, 0) #mountain 4
    # add_mountains(scene, -400, 100, 0) #mountain 5
    # add_mountains(scene, -425, 200, 0) #mountain 6
    # add_mountains(scene, -450, 0, 0) #mountain 4 snow top
    # add_mountains(scene, -400, 100, 0) #mountain 5 snow top
    # add_mountains(scene, -425, 200, 0) #mountain 6 snow top

    # add_mountains(scene, 0, 0, -450) #mountain 4
    # add_mountains(scene, 0, 100, -400) #mountain 5
    # add_mountains(scene, 0, 200, -425) #mountain 6
    # add_mountains(scene, 0, 0, -450) #mountain 4 snow top
    # add_mountains(scene, 0, 100, -400) #mountain 5 snow top
    # add_mountains(scene, 0, 200, -425) #mountain 6 snow top



    scene.save_scene("myscene.html", "Nightwing Kingdom")

# Task 1: finish this function (delete "pass" once you add your code)
def add_treegroup(scene, cx, cz, height, ry=0):
    # TODO: draw a brown cylinder for the trunk

    group = scene.add_group(cx, 0, cz, 0, ry, 0)

    group.add_cylinder(0, height/2, 0, 0.5, height, 102, 51, 0) #tree group 1
    group.add_cone(0, 7, 0, 3, 10, 0, 50, 0)
    group.add_cone(0, 9, 0, 2.5, 7, 0, 50, 0)
    group.add_cone(0, 11.25, 0, 2, 7, 0, 50, 0)

    group.add_cylinder(-5, height/2, -5, 0.5, height, 102, 51, 0) #tree group 2
    group.add_cone(-5, 7, -5, 3, 10, 0, 50, 0)
    group.add_cone(-5, 9, -5, 2.5, 7, 0, 50, 0)
    group.add_cone(-5, 11.25, -5, 2, 7, 0, 50, 0)

    group.add_cylinder(7, height/2, 10, 0.5, height, 102, 51, 0) #tree group 3
    group.add_cone(7, 7, 10, 3, 10, 0, 50, 0)
    group.add_cone(7, 9, 10, 2.5, 7, 0, 50, 0)
    group.add_cone(7, 11.25, 10, 2, 7, 0, 50, 0)

    group.add_cylinder(3, height/2, 20, 0.5, height, 102, 51, 0) #tree group 4
    group.add_cone(3, 7, 20, 3, 10, 0, 50, 0)
    group.add_cone(3, 9, 20, 2.5, 7, 0, 50, 0)
    group.add_cone(3, 11.25, 20, 2, 7, 0, 50, 0)

    group.add_cylinder(3, height/2, 15, 0.5, height, 102, 51, 0) #tree group 5
    group.add_cone(3, 7, 15, 3, 10, 0, 50, 0)
    group.add_cone(3, 9, 15, 2.5, 7, 0, 50, 0)
    group.add_cone(3, 11.25, 15, 2, 7, 0, 50, 0)





    # TODO: draw a green ellipsoid for the leaves
    pass

# Task 2 and beyond: define your own functions!



# All functions need "scene" as the first parameter
# cx and cz say where the snowman's center goes

def setup_lights(scene):
    scene.add_point_light(-100, 200, 0, 200, 200, 200, 1.0)
    scene.add_point_light(100, 200, 0, 200, 200, 200, 1.0)
    scene.add_point_light(0, 0, -100, 200, 200, 200, 1.0)
    scene.add_point_light(0, 0, 100, 200, 200, 200, 1.0)

def setup_cameras(scene):
    scene.add_camera(0, 2, 0, 0)
    scene.add_camera(0, 2, -40, 180)
    scene.add_camera(20, 8, 20, 0)

def draw_castle(scene, cx, cz):

    import math

    # Castle colours that I want
    stone = (105, 105, 115)
    dark_stone = (65, 65, 75)
    roof = (35, 35, 50)
    wood = (95, 48, 20)
    gold = (210, 170, 55)
    window = (20, 25, 45)

    # Floor
    scene.add_box(cx, 1, cz, 88, 2, 78, 120, 115, 105)

    # Back Wall
    scene.add_box(cx, 20, cz+42, 100, 40, 6, *stone)

    # Left wall
    scene.add_box(cx-47, 20, cz, 6, 40, 84, *stone)

    # Right wall
    scene.add_box(cx+47, 20, cz, 6, 40, 84, *stone)

    # Front wall
    scene.add_box(cx-32, 20, cz-42, 40, 40, 6, *stone)
    scene.add_box(cx+32, 20, cz-42, 40, 40, 6, *stone)

    # Wall above entrance
    scene.add_box(cx, 36, cz-42, 24, 8, 6, *dark_stone)

    # Front and back wall decor
    for i in range(10):
        x = cx - 45 + i*10

        scene.add_box(x, 44, cz-42, 5, 6, 6, *dark_stone)
        scene.add_box(x, 44, cz+42, 5, 6, 6, *dark_stone)

    # Side wall decor
    for i in range(9):
        z = cz - 35 + i*9

        scene.add_box(cx-47, 44, z, 6, 6, 5, *dark_stone)
        scene.add_box(cx+47, 44, z, 6, 6, 5, *dark_stone)

    # Four towers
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

        # Gold roof decoration
        scene.add_sphere(x, 91, z, 1.5, *gold)

        # Tower decor
        for i in range(8):
            angle = i * math.pi / 4

            bx = x + 9 * math.cos(angle)
            bz = z + 9 * math.sin(angle)

            scene.add_box(bx, 66, bz, 4, 7, 4, *stone)

    # CENTRAL KEEP
    scene.add_box(cx, 24, cz+7, 42, 48, 40, *stone)

    # KEEP ROOF
    scene.add_cone(cx, 59, cz+7, 27, 24, *roof)

    # FRONT WINDOWS
    for x in [-14, -7, 7, 14]:
        scene.add_box(cx+x, 30, cz-13, 3, 8, 1, *window)

    # BACK WINDOWS
    for x in [-14, -7, 7, 14]:
        scene.add_box(cx+x, 30, cz+27, 3, 8, 1, *window)

    # SIDE WINDOWS
    for z in [-5, 7, 19]:
        scene.add_box(cx-21, 30, cz+z, 1, 8, 3, *window)
        scene.add_box(cx+21, 30, cz+z, 1, 8, 3, *window)

    # WOODEN ENTRANCE GATE
    scene.add_box(cx-6, 12, cz-45, 12, 24, 3, *wood)
    scene.add_box(cx+6, 12, cz-45, 12, 24, 3, *wood)

    # GATE SUPPORTS
    for y in [5, 12, 19]:
        scene.add_box(cx, y, cz-47, 24, 2, 1, *dark_stone)

    # GOLD GATE HANDLES
    scene.add_sphere(cx-3, 12, cz-49, 1, *gold)
    scene.add_sphere(cx+3, 12, cz-49, 1, *gold)

    # BRIDGE
    scene.add_box(cx, 1, cz-62, 26, 2, 30, 100, 100, 105)

    # BRIDGE SIDE WALLS
    scene.add_box(cx-14, 3, cz-62, 2, 5, 30, *dark_stone)
    scene.add_box(cx+14, 3, cz-62, 2, 5, 30, *dark_stone)

    # ENTRANCE DECORATIONS
    scene.add_box(cx, 40, cz-47, 28, 3, 4, *dark_stone)

    # GOLD CASTLE EMBLEM
    scene.add_sphere(cx, 42, cz-50, 2, *gold)

def add_bush(scene, cx, cz):

    group = scene.add_group(cx, 0, cz, 0, 0, 0)

    # Dark green bush colours
    green1 = (25, 75, 35)
    green2 = (35, 100, 40)
    green3 = (45, 115, 50)

    # Main bush made from spheres
    group.add_sphere(0, 3, 0, 4, *green1)

    # Smaller overlapping circles
    group.add_sphere(-3, 3, 1, 3, *green2)
    group.add_sphere(3, 3, 1, 3, *green2)
    group.add_sphere(0, 4, -3, 3, *green3)
    group.add_sphere(0, 5, 2, 3, *green3)

    # Small ground-level leaves
    group.add_sphere(-4, 1.5, 0, 2, *green1)
    group.add_sphere(4, 1.5, 0, 2, *green1)



def add_ground(scene):
    # Add a large gray box for the ground
    scene.add_box(0, -25, 0, 1000, 50, 1000, 0, 100, 0) #floor
    scene.add_box(0, 500, 0, 1000, 10, 1000, 4, 4, 38) #celing
    scene.add_box(0, 250, 500, 1000, 500, 10, 4, 4, 38) #wall 1
    scene.add_box(0, -25, -500, 1000, 1050, 10, 4, 4, 38) #wall 2
    scene.add_box(500, -25, 0, 10, 1050, 2000, 4, 4, 38) #wall 3
    scene.add_box(-500, -25, 0, 10, 1050, 2000, 4, 4, 38) #wall 4

def add_mountainrange(scene, cx, cz, height, ry=0):
    group = scene.add_group(cx, 0, cz, 0, ry, 0)

    group.add_cone(0, 150, cz, 100, 300, 30, 30, 30) #mountain 1
    group.add_cone(0, 100, cz-125, 100, 200, 30, 30, 30) #mountain 2
    group.add_cone(0, 125, cz-220, 100, 250, 30, 30, 30) #mountain 3
    group.add_cone(0, 270, cz, 25, 100, 255, 255, 255) #mountain 1 snow top
    group.add_cone(0, 175, cz-125, 35, 100, 255, 255, 255) #mountain 2 snow top
    group.add_cone(0, 200, cz-220, 40, 125, 255, 255, 255) #mountain 3 snow top


def add_meshes(scene):
    scene.add_mesh("meshes/cow.obj", 1, 1, -7, 0, 0, 0, 1, 1, 1, 0, 255, 255)
    scene.add_textured_mesh("meshes/smokestack/medres.obj", "meshes/smokestack/medres.mtl",
                            0, 18, -20, 0, 180, 0, 10, 10, 10, 0)


main()
