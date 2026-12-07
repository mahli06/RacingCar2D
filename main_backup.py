
import pygame
import sys
import os
import math
import random

# ==================================================
# RACING CAR 2D - COMPUTER GRAPHICS
# ==================================================

pygame.init()

WIDTH = 1000
HEIGHT = 600
FPS = 60

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Racing Car 2D - Computer Graphics")

clock = pygame.time.Clock()

# ==================================================
# WARNA
# ==================================================

WHITE = (255, 255, 255)
BLACK = (20, 20, 25)
SKY = (90, 185, 250)
ROAD = (48, 50, 58)
YELLOW = (255, 220, 30)
GREEN = (40, 150, 55)
DARK_GREEN = (25, 105, 40)
LIGHT_GREEN = (75, 190, 65)
BROWN = (105, 65, 35)

font_title = pygame.font.SysFont("Arial", 28, bold=True)
font_small = pygame.font.SysFont("Arial", 16, bold=True)
font_big = pygame.font.SysFont("Arial", 38, bold=True)

# ==================================================
# MEMUAT GAMBAR
# ==================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_DIR = os.path.join(BASE_DIR, "assets", "images")


def load_image(filename):
    path = os.path.join(IMAGE_DIR, filename)

    if not os.path.exists(path):
        raise FileNotFoundError(
            "File gambar tidak ditemukan: " + path
        )

    return pygame.image.load(path).convert_alpha()


car_original = load_image("mobil.png")
city_original = load_image("kota.png")
dog_original = load_image("anjing.png")

# Ukuran mobil
CAR_WIDTH = 340
CAR_HEIGHT = int(
    car_original.get_height() *
    CAR_WIDTH / car_original.get_width()
)

# Ukuran kota
CITY_WIDTH = 850
CITY_HEIGHT = int(
    city_original.get_height() *
    CITY_WIDTH / city_original.get_width()
)

# Ukuran anjing
DOG_WIDTH = 155
DOG_HEIGHT = int(
    dog_original.get_height() *
    DOG_WIDTH / dog_original.get_width()
)

car_image = pygame.transform.smoothscale(
    car_original, (CAR_WIDTH, CAR_HEIGHT)
)

city_image = pygame.transform.smoothscale(
    city_original, (CITY_WIDTH, CITY_HEIGHT)
)

dog_image = pygame.transform.smoothscale(
    dog_original, (DOG_WIDTH, DOG_HEIGHT)
)

# ==================================================
# VARIABEL ANIMASI
# ==================================================

road_offset = 0
city_offset = 0
park_offset = 0

car_x = 110
car_y = 390

dog_x = 760
dog_y = 335

dog_state = "approaching"

dog_velocity_x = 0
dog_velocity_y = 0

dog_rotation = 0
dog_timer = 0

collision_count = 0

# ==================================================
# ALGORITMA DDA
# DIGITAL DIFFERENTIAL ANALYZER
# ==================================================

def draw_dda_line(surface, color, x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1

    steps = int(max(abs(dx), abs(dy)))

    if steps == 0:
        return

    x_increment = dx / steps
    y_increment = dy / steps

    x = x1
    y = y1

    for i in range(steps + 1):
        px = int(round(x))
        py = int(round(y))

        if (0 <= px < surface.get_width()
                and 0 <= py < surface.get_height()):
            surface.set_at((px, py), color)

        x += x_increment
        y += y_increment


# ==================================================
# ALGORITMA MIDPOINT CIRCLE
# ==================================================

def draw_midpoint_circle(surface, color, xc, yc, radius):
    x = 0
    y = radius
    p = 1 - radius

    while x <= y:

        points = [
            (xc + x, yc + y),
            (xc - x, yc + y),
            (xc + x, yc - y),
            (xc - x, yc - y),
            (xc + y, yc + x),
            (xc - y, yc + x),
            (xc + y, yc - x),
            (xc - y, yc - x)
        ]

        for px, py in points:
            if (0 <= px < surface.get_width()
                    and 0 <= py < surface.get_height()):
                surface.set_at((px, py), color)

        x += 1

        if p < 0:
            p += 2 * x + 1
        else:
            y -= 1
            p += 2 * (x - y) + 1


# ==================================================
# GAMBAR POHON
# ==================================================

def draw_tree(surface, x, base_y, scale=1.0):

    # Batang pohon
    pygame.draw.rect(
        surface,
        BROWN,
        (
            int(x - 7 * scale),
            int(base_y - 85 * scale),
            int(14 * scale),
            int(85 * scale)
        )
    )

    # Daun bagian belakang
    pygame.draw.circle(
        surface,
        DARK_GREEN,
        (int(x), int(base_y - 112 * scale)),
        int(34 * scale)
    )

    # Daun kiri
    pygame.draw.circle(
        surface,
        GREEN,
        (int(x - 20 * scale), int(base_y - 90 * scale)),
        int(27 * scale)
    )

    # Daun kanan
    pygame.draw.circle(
        surface,
        LIGHT_GREEN,
        (int(x + 20 * scale), int(base_y - 90 * scale)),
        int(27 * scale)
    )

    # Daun tengah
    pygame.draw.circle(
        surface,
        (55, 175, 60),
        (int(x), int(base_y - 105 * scale)),
        int(22 * scale)
    )


# ==================================================
# GAMBAR SEMAK-SEMAK
# ==================================================

def draw_bush(surface, x, y, scale=1.0):

    colors = [
        (25, 115, 40),
        (40, 145, 50),
        (60, 165, 65)
    ]

    for i in range(3):
        pygame.draw.circle(
            surface,
            colors[i],
            (
                int(x + i * 18 * scale),
                int(y - (i % 2) * 8 * scale)
            ),
            int(15 * scale)
        )


# ==================================================
# GAMBAR BUNGA
# ==================================================

def draw_flower(surface, x, y, color):

    # Batang
    pygame.draw.line(
        surface,
        DARK_GREEN,
        (int(x), int(y)),
        (int(x), int(y - 12)),
        2
    )

    # Kelopak
    for angle in range(0, 360, 90):
        rad = math.radians(angle)

        px = x + math.cos(rad) * 5
        py = y - 12 + math.sin(rad) * 5

        pygame.draw.circle(
            surface,
            color,
            (int(px), int(py)),
            4
        )

    # Bagian tengah bunga
    pygame.draw.circle(
        surface,
        YELLOW,
        (int(x), int(y - 12)),
        3
    )


# ==================================================
# GAMBAR TAMAN KOTA
# ==================================================

def draw_park(surface):

    # Area taman
    pygame.draw.rect(
        surface,
        GREEN,
        (0, 420, WIDTH, 50)
    )

    # Bukit rumput
    pygame.draw.ellipse(
        surface,
        (65, 175, 65),
        (-100, 410, 500, 90)
    )

    pygame.draw.ellipse(
        surface,
        (55, 155, 55),
        (350, 415, 600, 85)
    )

    # Pohon bergerak
    for i in range(-1, 7):

        x = i * 210 - park_offset

        draw_tree(
            surface,
            x + 40,
            465,
            0.85
        )

        draw_tree(
            surface,
            x + 145,
            465,
            0.58
        )

        # Semak
        draw_bush(
            surface,
            x + 85,
            460,
            0.8
        )

        # Bunga warna-warni
        draw_flower(
            surface,
            x + 15,
            463,
            (255, 100, 150)
        )

        draw_flower(
            surface,
            x + 115,
            463,
            (255, 230, 60)
        )

        draw_flower(
            surface,
            x + 180,
            463,
            (180, 100, 255)
        )


# ==================================================
# GAMBAR AWAN
# ==================================================

def draw_cloud(surface, x, y):

    pygame.draw.circle(
        surface, WHITE,
        (int(x), int(y)), 20
    )

    pygame.draw.circle(
        surface, WHITE,
        (int(x + 24), int(y - 10)), 27
    )

    pygame.draw.circle(
        surface, WHITE,
        (int(x + 50), int(y)), 20
    )

    pygame.draw.rect(
        surface, WHITE,
        (int(x - 3), int(y), 56, 18)
    )


clouds = [
    [100, 100],
    [420, 130],
    [760, 85],
    [1100, 145]
]


# ==================================================
# GAMBAR BACKGROUND
# ==================================================

def draw_background():

    screen.fill(SKY)

    # Matahari
    pygame.draw.circle(
        screen,
        YELLOW,
        (850, 85),
        42
    )

    draw_midpoint_circle(
        screen,
        WHITE,
        850, 85, 46
    )

    # Awan
    for cloud in clouds:
        draw_cloud(
            screen,
            cloud[0],
            cloud[1]
        )

    # Kota transparan
    city_x = -int(city_offset)

    screen.blit(
        city_image,
        (city_x, 440 - CITY_HEIGHT)
    )

    screen.blit(
        city_image,
        (city_x + CITY_WIDTH, 440 - CITY_HEIGHT)
    )

    # Taman
    draw_park(screen)

    # Jalan raya
    pygame.draw.rect(
        screen,
        ROAD,
        (0, 470, WIDTH, 130)
    )

    # Garis tepi jalan menggunakan DDA
    draw_dda_line(
        screen,
        WHITE,
        0, 475,
        WIDTH - 1, 475
    )

    draw_dda_line(
        screen,
        WHITE,
        0, 585,
        WIDTH - 1, 585
    )

    # Marka jalan
    for x in range(-120, WIDTH + 150, 160):

        mark_x = x - road_offset

        pygame.draw.rect(
            screen,
            YELLOW,
            (mark_x, 525, 85, 8)
        )

    # Tulisan jalan
    label = font_small.render(
        "RACING TRACK",
        True,
        WHITE
    )

    screen.blit(label, (20, 565))


# ==================================================
# GAMBAR MOBIL
# ==================================================

def draw_car():

    # Scaling sebagai efek suspensi
    scale = 1 + 0.006 * math.sin(
        pygame.time.get_ticks() / 150
    )

    new_width = int(CAR_WIDTH * scale)
    new_height = int(CAR_HEIGHT * scale)

    scaled_car = pygame.transform.smoothscale(
        car_original,
        (new_width, new_height)
    )

    screen.blit(
        scaled_car,
        (car_x, car_y)
    )


# ==================================================
# GAMBAR ANJING
# ==================================================

def draw_dog():

    rotated_dog = pygame.transform.rotate(
        dog_image,
        dog_rotation
    )

    dog_rect = rotated_dog.get_rect(
        center=(
            int(dog_x + DOG_WIDTH / 2),
            int(dog_y + DOG_HEIGHT / 2)
        )
    )

    screen.blit(
        rotated_dog,
        dog_rect
    )

    # Efek kaget
    if dog_state == "bouncing":

        surprise = font_big.render(
            "!!",
            True,
            YELLOW
        )

        screen.blit(
            surprise,
            (int(dog_x + 55), int(dog_y - 45))
        )

        # Bintang
        pygame.draw.circle(
            screen,
            YELLOW,
            (int(dog_x + 15), int(dog_y + 10)),
            6
        )

        pygame.draw.circle(
            screen,
            WHITE,
            (int(dog_x + 150), int(dog_y + 20)),
            5
        )

    elif dog_state == "resting":

        confused = font_small.render(
            "?",
            True,
            YELLOW
        )

        screen.blit(
            confused,
            (int(dog_x + 70), int(dog_y - 30))
        )


# ==================================================
# ANIMASI ANJING
# ==================================================

def update_dog():

    global dog_x, dog_y
    global dog_state
    global dog_velocity_x, dog_velocity_y
    global dog_rotation
    global dog_timer
    global collision_count

    if dog_state == "approaching":

        # Anjing mendekati mobil
        dog_x -= 2.5

        car_right = car_x + CAR_WIDTH - 35
        dog_left = dog_x + 20

        if dog_left < car_right:

            dog_state = "bouncing"

            dog_velocity_x = 3.0
            dog_velocity_y = -10.0

            dog_timer = 0
            collision_count += 1

    elif dog_state == "bouncing":

        dog_timer += 1

        # Gravitasi
        dog_velocity_y += 0.38

        # Translasi
        dog_x += dog_velocity_x
        dog_y += dog_velocity_y

        # Rotasi
        dog_rotation -= 5

        # Kembali ke tanah
        if dog_y >= 335:

            dog_y = 335
            dog_velocity_y = 0
            dog_velocity_x = 0

            dog_state = "resting"
            dog_rotation = 0
            dog_timer = 0

    elif dog_state == "resting":

        dog_timer += 1

        if dog_timer > 100:

            dog_x = WIDTH + 60
            dog_y = 335

            dog_rotation = 0
            dog_state = "approaching"


# ==================================================
# UPDATE ANIMASI LINGKUNGAN
# ==================================================

def update_animation():

    global road_offset
    global city_offset
    global park_offset

    road_offset = (road_offset + 7) % 160

    city_offset = (
        city_offset + 0.5
    ) % CITY_WIDTH

    park_offset = (
        park_offset + 2.2
    ) % 210

    # Translasi awan
    for cloud in clouds:

        cloud[0] -= 0.7

        if cloud[0] < -100:
            cloud[0] = WIDTH + random.randint(30, 180)


# ==================================================
# HUD / INFORMASI LAYAR
# ==================================================

def draw_hud():

    title = font_title.render(
        "RACING CAR 2D",
        True,
        WHITE
    )

    screen.blit(title, (20, 18))

    subtitle = font_small.render(
        "DDA | Midpoint Circle | Translation | Rotation | Scaling",
        True,
        WHITE
    )

    screen.blit(subtitle, (22, 53))

    fps_text = font_small.render(
        "FPS: " + str(int(clock.get_fps())),
        True,
        YELLOW
    )

    screen.blit(
        fps_text,
        (WIDTH - 110, 25)
    )

    score_text = font_small.render(
        "COLLISION: " + str(collision_count),
        True,
        WHITE
    )

    screen.blit(
        score_text,
        (WIDTH - 160, 52)
    )


# ==================================================
# PROGRAM UTAMA
# ==================================================

running = True

while running:

    clock.tick(FPS)

    # Event
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

    # Update animasi
    update_animation()
    update_dog()

    # Gambar berdasarkan urutan layer
    draw_background()
    draw_car()
    draw_dog()
    draw_hud()

    pygame.display.flip()


pygame.quit()
sys.exit()
