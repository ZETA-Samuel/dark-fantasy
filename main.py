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

GROUND_COLOR = (55, 53, 58)
# PLATFORM_COLOR = (75,72,80)
SHOW_HITBOXES = True

# loading maps
tmx_data = pytmx.load_pygame("assets/fantasy_map.tmx")
scale = 3

def load_polygons(layer):
    polygons = []

    for obj in layer:
        points = getattr(obj, "points", None)

        if points:
            polygon = [(round(x * scale), round(y * scale)) for x, y in points]
        else:
            polygon = [
                (round(obj.x * scale), round(obj.y * scale)),
                (round((obj.x + obj.width) * scale), round(obj.y * scale)),
                (round((obj.x + obj.width) * scale), round((obj.y + obj.height) * scale)),
                (round(obj.x * scale), round((obj.y + obj.height) * scale))
            ]

        polygons.append(polygon)

    return polygons

# loading collision objects
collision_polygons = load_polygons(tmx_data.get_layer_by_name("collision"))
on_ground_polygons = load_polygons(tmx_data.get_layer_by_name("on_ground"))

map_width = tmx_data.width * tmx_data.tilewidth * scale
map_height = tmx_data.height * tmx_data.tileheight * scale

map_surface = pygame.Surface((map_width, map_height), pygame.SRCALPHA)

camera = Camera(width, height, map_width, map_height)



# collision_layer = tmx_data.get_layer_by_name("collision")

# for obj in collision_layer:

#     points = getattr(obj, "points", None)

#     if points:
#         points = [
#             (round((obj.x + x) * scale),round((obj.y + y) * scale)) for x,y in points
#         ]

#     else:

#         points = [
#             (round(obj.x * scale), round(obj.y * scale)),
#             (round((obj.x + obj.width) * scale), round(obj.y * scale)),
#             (round((obj.x + obj.width) * scale), round((obj.y + obj.height) * scale)),
#             (round(obj.x * scale), round((obj.y + obj.height) * scale))
#         ]

#     collision_polygons.append(points)

# on_ground_polygons = []

# on_ground_layer = tmx_data.get_layer_by_name("on_ground")

# for obj in on_ground_layer:
#     points = getattr(obj, "points", None)

#     if points:
#         points = [
#             (round((obj.x + x) * scale), round((obj.y+y) * scale)) for x,y in points
#         ]

#     else:
#         points = [
#             (round(obj.x * scale), round(obj.y* scale)), 
#             (round((obj.x + obj.width)*scale), round(obj.y * scale)),
#             (round((obj.x + obj.width) * scale), round((obj.y+obj.height)*scale)),
#             (round(obj.x * scale), round((obj.y + obj.height) * scale))
#         ]
#     on_ground_polygons.append(points)


# map_width = tmx_data.width * tmx_data.tilewidth * scale
# map_height = tmx_data.height * tmx_data.tileheight * scale

# map_surface = pygame.Surface((map_width, map_height), pygame.SRCALPHA)

# camera = Camera(width,height,map_width,map_height)

def draw_map(surface, tmx_data):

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

            if event.key == pygame.K_q:
                player.toggle_mode()

    keys = pygame.key.get_pressed()
    player.move(keys)
    player.update(dt, collision_polygons, on_ground_polygons)
    camera.update(player)

    screen.fill(GROUND_COLOR)
    screen.blit(map_surface, (-camera.offset.x, -camera.offset.y))


    # draw_map(screen, tmx_data)

    # hit box
    if SHOW_HITBOXES:
        for polygon in collision_polygons:
            screen_points = [
                (round(x - camera.offset.x), round(y - camera.offset.y)) for x, y in polygon
            ]

            pygame.draw.polygon(screen, "red", screen_points, 2)

    player.draw(screen,camera)

    pygame.display.flip()
    # pygame.display.update()

pygame.quit()
sys.exit()