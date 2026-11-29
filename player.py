import pygame

class Player():

    def __init__(self,position):
        self.width,self.height = 32,48

        self.pos = pygame.Vector2(position)
        self.rect = pygame.Rect(position[0],position[1],self.width,self.height)

        self.current_state = 1

        self.speed = 200
        self.velocity = pygame.Vector2(0,0)
        self.gravity = 1100

        self.grounded = False
        self.facing = 1
        self.max_fall_speed = 1100
        self.jump_strength = 670
        self.collision_rect = self.rect.copy()

        self.idle_frames = self.load_frames("assets/idle.png", 2)
        self.flap_frames = self.load_frames("assets/flap.png", 6)
        self.ground_idle_frames = self.load_frames("assets/ground_idle.png", 2)
        self.jump_frames = self.load_frames("assets/jump.png", 1)
        self.fall_frames = self.load_frames("assets/fall.png", 1)
        self.walk_frames = self.load_frames("assets/walk.png", 6)

        self.animation = self.idle_frames
        self.frame_index = 0
        self.animation_speed = 0.12
        self.animation_timer = 0

        self.image = self.animation[0]

    def load_frames(self,path,frame_count):

        sheet = pygame.image.load(path).convert_alpha()

        frames = []

        for i in range(frame_count):
            frame = sheet.subsurface(i * 32,0,32,32)
            frames.append(frame.copy())

        return frames

    def set_animation(self,animation):

        if self.animation != animation:
            self.animation = animation
            self.frame_index = 0
            self.animation_timer = 0

    def jump(self):
        if self.grounded and self.current_state == 1:
            self.velocity.y = -self.jump_strength
            self.grounded = False

        elif self.current_state == -1:
            self.velocity.y = -self.jump_strength
            self.grounded = True

    def move(self,keys):
        self.velocity.x = 0
        if keys[pygame.K_a]:
            self.velocity.x -= self.speed 
            self.facing = -1

        if keys[pygame.K_d]:
            self.velocity.x += self.speed
            self.facing = 1

        if keys[pygame.K_q]:
            self.current_state *= -1

    def get_polygon_surface(self, polygon, x):

        intersections = []

        for i in range(len(polygon)):
            x1, y1 = polygon[i]
            x2, y2 = polygon[(i+1) % len(polygon)]

            if x1 == x2:
                continue

            if min(x1, x2) <= x <= max(x1, x2):

                t = (x - x1) / (x2 - x1)
                y = y1 + t * (y2 - y1)

                intersections.append(y)

        if intersections:
            return min(intersections)

        return None

    

    def update(self, dt, polygons):

        # Horizontal collision
        self.pos.x += self.velocity.x * dt
        self.collision_rect.x = round(self.pos.x)

        self.velocity.y += self.gravity * dt
        self.velocity.y = min(self.velocity.y, self.max_fall_speed)

        previous_bottom = self.collision_rect.bottom

        self.pos.y += self.velocity.y * dt
        self.collision_rect.y = round(self.pos.y)

        self.grounded = False

        if self.velocity.y > 0:

            samples = [
                self.collision_rect.left + 1, 
                self.collision_rect.centerx, 
                self.collision_rect.right - 1
            ]

            landing_y = None

            for polygon in polygons:
                for x in samples:
                    surface_y = self.get_polygon_surface(polygon, x)

                    if surface_y is None:
                        continue

                    if previous_bottom <= surface_y <= self.collision_rect.bottom:

                        if landing_y is None or surface_y < landing_y:
                            landing_y = surface_y


            if landing_y is not None:
                self.collision_rect.bottom = round(landing_y)
                self.pos.y = self.collision_rect.y

                self.velocity.y = 0
                self.grounded = True

        self.rect.topleft = self.collision_rect.topleft

        if self.current_state == 1:
            if self.grounded and self.velocity.x == 0:
                self.set_animation(self.ground_idle_frames)

            elif self.grounded and self.velocity.x != 0:
                self.set_animation(self.walk_frames)

            elif not self.grounded and self.velocity.y < 0:
                self.set_animation(self.jump_frames)

            elif not self.grounded and self.velocity.y > 0: 
                self.set_animation(self.fall_frames)

        elif self.current_state == -1:
            if not self.grounded or self.velocity.x != 0:
                self.set_animation(self.flap_frames)
            else:
                self.set_animation(self.idle_frames)

        self.animation_timer += dt

        if self.animation_timer >= self.animation_speed:
            self.animation_timer -= self.animation_speed
            self.frame_index = (self.frame_index + 1) % len(self.animation)

        self.image = self.animation[self.frame_index]

        
    def draw(self,surface,camera=None):

        image = self.image 

        if self.facing == -1:
            image = pygame.transform.flip(image, True, False)

        image = pygame.transform.scale(image,(96,128))

        #align sprite with collision box
        image_rect = image.get_rect(midbottom=self.rect.midbottom)

        if camera:
            image_rect = camera.apply(image_rect)

        surface.blit(image, image_rect)
        # pygame.draw.rect(surface,'red',self.rect)

        # pygame.draw.rect(surface, "green", self.collision_rect, 1)

