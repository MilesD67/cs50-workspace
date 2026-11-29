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

    for i in range(75):
        add_treegroup(scene, -350+20*i, -50, 10, ry=50+20*i) #treegroup 1

    for i in range(75):
        add_treegroup(scene, -350+20*i, -75, 10, ry=50+20*i) #treegroup 1

    for i in range(75):
        add_treegroup(scene, -350+20*i, -100, 10, ry=50+20*i) #treegroup 1

    for i in range(75):
        add_treegroup(scene, -350+20*i, -125, 10, ry=100+20*i) #treegroup 1

    for i in range(75):
        add_treegroup(scene, -350+20*i, -150, 10, ry=100+20*i) #treegroup 1

    for i in range(75):
        add_treegroup(scene, -350+20*i, -175, 10, ry=100+20*i) #treegroup 1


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

def draw_castle(scene, 0, 0) #nightwing kingdom castle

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
