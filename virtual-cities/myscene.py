"""
Virtual Cities!

Instructions and Documentation:
https://gist.github.com/mrsharp-milken/21c48a631c51849a83bf6f05ea9c8b86
"""


from Scene3D import Scene3D
import math
import random

random.seed(24)

# ============================================================
# THE OVERGROWN RUINS
# The Old Night Kingdom, two thousand years later.
# ============================================================

# Colors
BLACK = (17, 17, 25)
DARK_STONE = (35, 32, 43)
STONE = (65, 62, 75)
CRACKED_STONE = (85, 80, 91)
PALE_STONE = (125, 120, 135)

SEA = (15, 45, 75)
DEEP_SEA = (8, 25, 48)
WAVE = (35, 85, 115)

VINE = (30, 65, 35)
DARK_VINE = (18, 45, 25)
LEAF = (45, 90, 40)
LIGHT_LEAF = (75, 115, 50)
MOSS = (55, 85, 45)

PURPLE = (65, 40, 85)
GLOW = (125, 90, 175)
MOONLIGHT = (175, 185, 220)


def main():
    scene = Scene3D()

    setup_lights(scene)
    setup_cameras(scene)

    draw_ground(scene)
    draw_darkstalkers_teeth(scene)
    draw_ocean(scene)

    # The abandoned city
    draw_city_walls(scene)
    draw_ruined_buildings(scene)
    draw_broken_bridges(scene)

    # The palace and old royal district
    draw_ruined_palace(scene, 0, -100)

    # The abandoned public spaces
    draw_courtyard(scene)
    draw_fallen_statues(scene)

    # Nature reclaiming the kingdom
    draw_overgrown_ruins(scene)
    draw_dead_trees(scene)
    draw_water_plants(scene)

    # Atmosphere
    draw_moon_and_stars(scene)

    scene.save_scene("overgrown_ruins.html", "The Overgrown Ruins")


# ============================================================
# LIGHTING AND CAMERAS
# ============================================================

def setup_lights(scene):
    scene.add_point_light(0, 220, 0, 120, 130, 180, 1.0)
    scene.add_point_light(-180, 100, 0, 75, 90, 140, 0.7)
    scene.add_point_light(180, 100, -100, 75, 90, 140, 0.7)
    scene.add_point_light(0, 50, 200, 50, 100, 160, 0.6)


def setup_cameras(scene):
    # Main view across the drowned city
    scene.add_camera(0, 45, 430, 180)

    # View of the ruined palace
    scene.add_camera(0, 35, 130, 180)

    # View from the mountains
    scene.add_camera(250, 120, 250, 225)


# ============================================================
# GROUND
# ============================================================

def draw_ground(scene):
    # Dark rocky ground beneath the ruins
    scene.add_box(0, -8, 0, 700, 16, 700, *BLACK)

    # Broken stone platforms
    for x in range(-200, 201, 80):
        for z in range(-180, 121, 80):
            scene.add_box(
                x, 1, z,
                random.randint(25, 55), 3,
                random.randint(25, 55),
                *DARK_STONE
            )


# ============================================================
# DARKSTALKER'S TEETH
# ============================================================

def draw_darkstalkers_teeth(scene):
    # Jagged mountain range behind the city
    for x in range(-330, 331, 65):
        height = random.randint(100, 220)
        width = random.randint(35, 65)

        scene.add_cone(
            x, height / 2, -320,
            width, height,
            *DARK_STONE
        )

        # Broken rocky peaks
        scene.add_cone(
            x + 15, height + 20, -325,
            width * 0.45, 55,
            *BLACK
        )

    # Smaller mountain teeth on the sides
    for z in range(-250, 251, 75):
        height = random.randint(75, 160)

        scene.add_cone(
            -330, height / 2, z,
            45, height,
            *DARK_STONE
        )

        scene.add_cone(
            330, height / 2, z,
            45, height,
            *DARK_STONE
        )

    # Rocky ledges
    for y in [35, 75, 115]:
        scene.add_box(-310, y, 0, 35, 8, 500, *STONE)
        scene.add_box(310, y, 0, 35, 8, 500, *STONE)


# ============================================================
# THE OCEAN
# ============================================================

def draw_ocean(scene):
    # Large ocean covering the front of the old city
    scene.add_box(
        0, 5, 255,
        720, 10, 300,
        *SEA
    )

    # Deeper water beyond the city
    scene.add_box(
        0, -8, 390,
        720, 16, 180,
        *DEEP_SEA
    )

    # Scattered waves
    for i in range(100):
        x = random.randint(-340, 340)
        z = random.randint(115, 400)
        size = random.randint(3, 9)

        scene.add_sphere(
            x, 12, z,
            size,
            *WAVE
        )

    # Rocks poking out of the ocean
    for i in range(35):
        x = random.randint(-300, 300)
        z = random.randint(120, 350)

        scene.add_cone(
            x, 12, z,
            random.randint(4, 10),
            random.randint(8, 22),
            *STONE
        )


# ============================================================
# RUINED CITY WALLS
# ============================================================

def draw_city_walls(scene):
    # Broken outer walls
    for x in [-220, 220]:
        scene.add_box(x, 20, -70, 12, 40, 240, *DARK_STONE)

        # Missing sections and broken wall tops
        for z in range(-180, 51, 55):
            scene.add_box(
                x, random.randint(40, 55), z,
                15, random.randint(8, 25), 25,
                *STONE
            )

    # Ruined rear wall
    scene.add_box(0, 18, -235, 420, 36, 10, *DARK_STONE)

    # Broken pillars
    for x in range(-190, 191, 55):
        height = random.randint(10, 55)

        scene.add_cylinder(
            x, height / 2, -235,
            5, height,
            *CRACKED_STONE
        )


# ============================================================
# RUINED BUILDINGS
# ============================================================

def draw_ruined_buildings(scene):
    positions = [
        (-165, -170), (-95, -210),
        (100, -200), (175, -140),
        (-180, -30), (180, 10),
        (-115, 65), (115, 75),
        (-45, 20), (65, -35)
    ]

    for x, z in positions:
        width = random.randint(22, 38)
        height = random.randint(25, 65)
        depth = random.randint(22, 38)

        # Main ruined building
        scene.add_box(
            x, height / 2, z,
            width, height, depth,
            *DARK_STONE
        )

        # Broken roof
        scene.add_box(
            x, height + 2, z,
            width + 5, 4, depth + 5,
            *STONE
        )

        # Empty windows
        for offset in [-width / 4, width / 4]:
            scene.add_box(
                x + offset, height / 2, z - depth / 2 - 1,
                5, 12, 2,
                *BLACK
            )

        # Collapsed roof pieces
        scene.add_box(
            x + random.randint(-10, 10),
            height + 6,
            z + random.randint(-10, 10),
            15, 4, 12,
            *CRACKED_STONE
        )

        # Broken corner tower
        scene.add_cylinder(
            x + width / 2, height / 2, z + depth / 2,
            5, height,
            *STONE
        )


# ============================================================
# THE CRUMBLING PALACE
# ============================================================

def draw_ruined_palace(scene, cx, cz):
    # Huge cracked palace foundation
    scene.add_box(cx, 3, cz, 155, 6, 115, *CRACKED_STONE)

    # Cracked mosaic floor
    for x in range(-65, 66, 22):
        for z in range(-45, 46, 22):
            scene.add_box(
                cx + x, 7, cz + z,
                19, 1, 19,
                *random.choice([STONE, PALE_STONE, DARK_STONE])
            )

    # Shattered palace walls
    scene.add_box(cx - 70, 25, cz, 8, 50, 105, *DARK_STONE)
    scene.add_box(cx + 70, 17, cz, 8, 34, 105, *DARK_STONE)

    # Broken back wall
    scene.add_box(cx, 20, cz + 52, 145, 40, 8, *DARK_STONE)

    # Remaining front wall fragments
    scene.add_box(cx - 40, 19, cz - 52, 55, 38, 8, *STONE)
    scene.add_box(cx + 55, 13, cz - 52, 30, 26, 8, *STONE)

    # Empty window frames
    for x in [-40, 0, 40]:
        scene.add_box(cx + x, 35, cz - 57, 3, 25, 3, *PALE_STONE)
        scene.add_box(cx + x, 48, cz - 57, 14, 3, 3, *PALE_STONE)

    # Shattered central tower
    scene.add_cylinder(cx, 43, cz + 15, 15, 86, *DARK_STONE)

    # Missing upper section represented by broken pieces
    scene.add_box(cx - 8, 88, cz + 15, 15, 5, 15, *STONE)
    scene.add_box(cx + 10, 72, cz + 15, 12, 5, 13, *CRACKED_STONE)

    # Broken side towers
    for x, height in [(-65, 55), (65, 38)]:
        scene.add_cylinder(
            cx + x, height / 2, cz - 42,
            9, height,
            *STONE
        )

        scene.add_cone(
            cx + x, height + 8, cz - 42,
            10, 15,
            *BLACK
        )

    # Fallen stone blocks around the palace
    for i in range(18):
        x = cx + random.randint(-85, 85)
        z = cz + random.randint(-70, 70)

        scene.add_box(
            x, random.randint(2, 6), z,
            random.randint(8, 20), 5,
            random.randint(8, 20),
            *CRACKED_STONE
        )


# ============================================================
# BROKEN BRIDGES
# ============================================================

def draw_broken_bridges(scene):
    # Bridges that once connected the city
    for z in [-175, -65, 45]:
        scene.add_box(-75, 35, z, 120, 5, 10, *STONE)
        scene.add_box(75, 35, z, 120, 5, 10, *STONE)

        # Broken sections
        scene.add_box(-10, 27, z, 18, 4, 10, *DARK_STONE)
        scene.add_box(20, 20, z, 14, 4, 10, *STONE)

        # Remaining railings
        scene.add_box(-100, 42, z - 6, 55, 8, 3, *DARK_STONE)
        scene.add_box(100, 42, z + 6, 55, 8, 3, *DARK_STONE)


# ============================================================
# ABANDONED COURTYARD
# ============================================================

def draw_courtyard(scene):
    # Old central plaza
    scene.add_cylinder(0, 2, 20, 65, 4, *CRACKED_STONE)

    # Cracked central monument
    scene.add_cylinder(0, 13, 20, 6, 22, *STONE)
    scene.add_sphere(0, 28, 20, 10, *PALE_STONE)

    # Broken pillars around the plaza
    for i in range(10):
        angle = i * math.pi / 5
        x = 55 * math.cos(angle)
        z = 20 + 55 * math.sin(angle)

        height = random.randint(8, 25)

        scene.add_cylinder(
            x, height / 2, z,
            3, height,
            *CRACKED_STONE
        )

    # Weeds growing through the old plaza
    for i in range(45):
        x = random.randint(-60, 60)
        z = random.randint(-40, 80)

        scene.add_cone(
            x, 5, z,
            random.uniform(1, 3),
            random.randint(4, 9),
            *MOSS
        )


# ============================================================
# FALLEN DRAGON STATUES
# ============================================================

def draw_fallen_statues(scene):
    positions = [
        (-155, 20, -90),
        (155, 20, -90),
        (-175, 5, 85),
        (175, 5, 85)
    ]

    for x, y, z in positions:
        # Fallen pedestal
        scene.add_box(x, y, z, 18, 5, 18, *STONE)

        # Broken statue body
        scene.add_sphere(x, y + 5, z, 8, *CRACKED_STONE)

        # Fallen wings
        scene.add_box(x - 12, y + 3, z + 2, 20, 3, 8, *DARK_STONE)
        scene.add_box(x + 12, y + 3, z - 2, 20, 3, 8, *DARK_STONE)

        # Dragon head
        scene.add_sphere(x, y + 12, z - 8, 5, *PALE_STONE)

        # Broken horn
        scene.add_cone(x + 4, y + 17, z - 8, 2, 8, *STONE)


# ============================================================
# OVERGROWTH AND VINES
# ============================================================

def add_vines(scene, x, y, z, amount=8):
    # Hanging vines down the walls
    for i in range(amount):
        offset = random.randint(-12, 12)
        length = random.randint(8, 30)

        scene.add_box(
            x + offset, y - length / 2, z,
            random.uniform(0.8, 2), length, 1,
            *random.choice([VINE, DARK_VINE, MOSS])
        )

        # Leaves along the vines
        for j in range(3):
            scene.add_sphere(
                x + offset + random.randint(-2, 2),
                y - random.randint(2, length),
                z - 1,
                random.uniform(1.5, 3),
                *LEAF
            )


def add_bush(scene, x, z):
    # Round clusters of overgrown leaves
    scene.add_sphere(x, 4, z, 6, *VINE)
    scene.add_sphere(x - 4, 4, z + 2, 4, *LEAF)
    scene.add_sphere(x + 4, 5, z - 2, 5, *LIGHT_LEAF)
    scene.add_sphere(x, 7, z + 3, 4, *MOSS)
    scene.add_sphere(x - 2, 8, z - 3, 3, *LEAF)


def draw_overgrown_ruins(scene):
    # Vines covering the palace
    add_vines(scene, -70, 50, -45, 12)
    add_vines(scene, 70, 40, -45, 10)
    add_vines(scene, 0, 85, -85, 14)

    # Vines covering the abandoned buildings
    for x, z in [
        (-165, -170), (-95, -210),
        (100, -200), (175, -140),
        (-180, -30), (180, 10),
        (-115, 65), (115, 75)
    ]:
        add_vines(scene, x, 35, z, 7)

    # Bushes throughout the old city
    for i in range(100):
        x = random.randint(-205, 205)
        z = random.randint(-220, 110)

        add_bush(scene, x, z)


# ============================================================
# DEAD AND OVERGROWN TREES
# ============================================================

def draw_dead_trees(scene):
    for i in range(35):
        x = random.randint(-230, 230)
        z = random.randint(-220, 110)

        height = random.randint(12, 27)

        # Dark, twisted-looking trunks
        scene.add_cylinder(
            x, height / 2, z,
            1.5, height,
            *DARK_STONE
        )

        # Branches
        scene.add_box(
            x - 4, height * 0.65, z,
            9, 2, 2,
            *STONE
        )

        scene.add_box(
            x + 3, height * 0.8, z,
            8, 2, 2,
            *DARK_STONE
        )

        # Some trees still have leaves
        if random.random() < 0.4:
            scene.add_sphere(
                x, height + 2, z,
                random.randint(4, 7),
                *VINE
            )


# ============================================================
# WATER PLANTS
# ============================================================

def draw_water_plants(scene):
    # Reeds along the flooded shoreline
    for i in range(60):
        x = random.randint(-310, 310)
        z = random.randint(100, 180)

        height = random.randint(5, 14)

        scene.add_cylinder(
            x, height / 2, z,
            0.7, height,
            *VINE
        )

        scene.add_sphere(
            x, height, z,
            2,
            *LEAF
        )

    # Small islands of vegetation
    for x, z in [
        (-240, 180), (-150, 205),
        (100, 190), (240, 165)
    ]:
        add_bush(scene, x, z)


# ============================================================
# MOON AND STARS
# ============================================================

def draw_moon_and_stars(scene):
    # Bright moon behind Darkstalker's Teeth
    scene.add_sphere(
        110, 255, -340,
        32,
        *MOONLIGHT
    )

    # Darker moon outline
    scene.add_sphere(
        110, 255, -345,
        36,
        *PURPLE
    )

    # Stars scattered across the night sky
    for i in range(180):
        x = random.randint(-350, 350)
        y = random.randint(190, 330)
        z = random.randint(-300, 200)

        scene.add_sphere(
            x, y, z,
            random.uniform(0.7, 1.8),
            *MOONLIGHT
        )


# ============================================================
# RUN THE SCENE
# ============================================================

main()
