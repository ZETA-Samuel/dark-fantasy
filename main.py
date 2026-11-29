import asyncio

import pygame
import pytmx
from pytmx.util_pygame import load_pygame

from camera import Camera
from player import Player


WIDTH, HEIGHT = 1000, 600
SCALE = 3
GROUND_COLOR = (55, 53, 58)
SHOW_HITBOXES = True


def load_polygons(layer, scale):
    polygons = []

    for obj in layer:
        points = getattr(obj, "points", None)

        if points:
            polygon = [(round(point.x * scale), round(point.y * scale)) for point in points]
        else:
            polygon = [
                (round(obj.x * scale), round(obj.y * scale)),
                (round((obj.x + obj.width) * scale), round(obj.y * scale)),
                (round((obj.x + obj.width) * scale), round((obj.y + obj.height) * scale)),
                (round(obj.x * scale), round((obj.y + obj.height) * scale)),
            ]

        polygons.append(polygon)

    return polygons


def draw_map(surface, tmx_data):
    tile_size = (tmx_data.tilewidth * SCALE, tmx_data.tileheight * SCALE)

    for layer in tmx_data.visible_layers:
        if isinstance(layer, pytmx.TiledTileLayer):
            for x, y, image in layer.tiles():
                scaled_image = pygame.transform.scale(image, tile_size)
                surface.blit(
                    scaled_image,
                    (x * tile_size[0], y * tile_size[1]),
                )


async def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("ECLIPSE")
    clock = pygame.time.Clock()

    tmx_data = load_pygame("assets/fantasy_map.tmx")
    collision_polygons = load_polygons(tmx_data.get_layer_by_name("collision"), SCALE)
    on_ground_polygons = load_polygons(tmx_data.get_layer_by_name("on_ground"), SCALE)

    map_width = tmx_data.width * tmx_data.tilewidth * SCALE
    map_height = tmx_data.height * tmx_data.tileheight * SCALE
    map_surface = pygame.Surface((map_width, map_height), pygame.SRCALPHA)
    draw_map(map_surface, tmx_data)

    camera = Camera(WIDTH, HEIGHT, map_width, map_height)
    player = Player((100, 480))
    running = True

    while running:
        dt = min(clock.tick(60) / 1000, 0.033)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_SPACE:
                    player.jump()
                elif event.key == pygame.K_q:
                    player.toggle_mode()

        keys = pygame.key.get_pressed()
        player.move(keys)
        player.update(dt, collision_polygons, on_ground_polygons)
        camera.update(player)

        screen.fill(GROUND_COLOR)
        screen.blit(map_surface, (-camera.offset.x, -camera.offset.y))

        if SHOW_HITBOXES:
            for polygon in collision_polygons:
                screen_points = [
                    (round(x - camera.offset.x), round(y - camera.offset.y))
                    for x, y in polygon
                ]
                pygame.draw.polygon(screen, "red", screen_points, 2)

        player.draw(screen, camera)
        pygame.display.flip()
        await asyncio.sleep(0)

    pygame.quit()


asyncio.run(main())
