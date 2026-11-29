import pygame

class Camera:

    def __init__(self,width,height,map_width,map_height):
        self.offset = pygame.Vector2(0,0)

        self.width = width
        self.height = height

        self.map_width = map_width
        self.map_height = map_height

    def update(self,target):

        self.offset.x = target.rect.centerx - self.width // 2
        self.offset.y = target.rect.centery - self.height // 2

        self.offset.x = max(0, min(self.offset.x, self.map_width - self.width))
        self.offset.y = max(0, min(self.offset.y, self.map_height - self.height))

    def apply(self,rect):

        return rect.move(-self.offset.x, -self.offset.y)