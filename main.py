import pygame
import sys
import pytmx
from player import Player
from camera import Camera

pygame.init()

# Screen
width,height = 1000,600
screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("ECLIPSE")

clock = pygame.time.Clock()

BACKGROUND =  'pink'#(18, 18, 18)
GROUND_COLOR = (55, 53, 58)
PLATFORM_COLOR = (75,72,80)

# loading maps
tmx_data = pytmx.load_pygame("assets/fantasy_map.tmx")
scale = 3

# loading collision objects
collision_polygons = []

collision_layer = tmx_data.get_layer_by_name("collision")

for obj in collision_layer:

    points = getattr(obj, "points", None)

    if points:
        points = [
            (round((obj.x + x) * scale),round((obj.y + y) * scale)) for x,y in points
        ]

    else:

        points = [
            (round(obj.x * scale), round(obj.y * scale)),
            (round((obj.x + obj.width) * scale), round(obj.y * scale)),
            (round((obj.x + obj.width) * scale), round((obj.y + obj.height) * scale)),
            (round(obj.x * scale), round((obj.y + obj.height) * scale))
        ]

    collision_polygons.append(points)



map_width = tmx_data.width * tmx_data.tilewidth * scale
map_height = tmx_data.height * tmx_data.tileheight * scale

map_surface = pygame.Surface((map_width, map_height), pygame.SRCALPHA)

camera = Camera(width,height,map_width,map_height)

def draw_map(surface,tmx_data):

    for layer in tmx_data.visible_layers:

        if isinstance(layer, pytmx.TiledTileLayer):

            for x,y,image in layer.tiles():
                image = pygame.transform.scale(image,(tmx_data.tilewidth * scale, tmx_data.tileheight * scale))
                surface.blit(image,(x * tmx_data.tilewidth * scale,y * tmx_data.tileheight * scale))

draw_map(map_surface,tmx_data)

player = Player((100,480))

running = True
while running:
    dt = min(clock.tick(60)/ 1000, 0.033)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

            if event.key == pygame.K_SPACE:
                player.jump()

    keys = pygame.key.get_pressed()
    player.move(keys)
    player.update(dt, collision_polygons)
    camera.update(player)

    screen.fill(BACKGROUND)

    draw_map(screen, tmx_data)

    # hit box
    for polygon in collision_polygons:
        screen_points = [
            (round(x - camera.offset.x), round(y - camera.offset.y)) for x, y in polygon
        ]

        pygame.draw.polygon(screen, "red", screen_points, 2)

    screen.blit(map_surface, -camera.offset)
    player.draw(screen,camera)

    pygame.display.flip()
    pygame.display.update()

pygame.quit()
sys.exit()