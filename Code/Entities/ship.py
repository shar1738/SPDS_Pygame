import pygame as pg

from Code.Helpers.time import time 
import Code.ship_data.ship_images as ship_data
from Code.Helpers.animation import Animation as anime
from Code.Helpers.helper_functions import load_scaled_image

THRUST_POWER       = 0.4
FRICTION           = 0.97
ROTATION_SPEED     = 4
MAX_ANGLE          = 60
SCALE_FACTOR       = 2

class Ship:
    def __init__(self, x, y, game_state):
        pg.init()

        self.game_state = game_state

        self.health_info = ship_data.EXT_UI_ELEMENTS["health"]

        self.health_imgs = [
            load_scaled_image(path, self.health_info["size"])
            for path in self.health_info["paths"]
        ]

        self.pos             = pg.Vector2(x, y)
        self.vel             = pg.Vector2(0, 0)
        self.angle           = 0
        self.is_boosting     = False
        self.damage_timer    = time.(5, False) 

        # Custom hitbox size
        self.hitbox_length   = 40
        self.hitbox_height   = 60

        # Load and scale animations
        basic_size = (
            ship_data.BASIC_ANIMATION["size"][0] * SCALE_FACTOR,
            ship_data.BASIC_ANIMATION["size"][1] * SCALE_FACTOR
        )
        boost_size = (
            ship_data.BOOST_ANIMATION["size"][0] * SCALE_FACTOR,
            ship_data.BOOST_ANIMATION["size"][1] * SCALE_FACTOR
        )
        damage_size = (
            ship_data.DAMAGE_ANIMATION["size"][0] * SCALE_FACTOR,
            ship_data.DAMAGE_ANIMATION["size"][1] * SCALE_FACTOR
        )

        self.basic_anim = Animation(
            ship_data.BASIC_ANIMATION["paths"],
            speed=ship_data.BASIC_ANIMATION["speed"],
            size=basic_size
        )
        self.boost_anim = Animation(
            ship_data.BOOST_ANIMATION["paths"],
            speed=ship_data.BOOST_ANIMATION["speed"],
            size=boost_size
        )
        self.damage_anim = Animation(
            ship_data.DAMAGE_ANIMATION["paths"],
            speed=ship_data.DAMAGE_ANIMATION["speed"],
            size=damage_size
        )

        self.image = self.basic_anim.get_current_frame()
        self.rect  = self.image.get_rect(center=self.pos)

        self.mask = pg.mask.from_surface(self.image)

        # Boost timers
        self.boost_start_time = 0
        self.boost_duration = 5
        self.boost_cooldown_time = 0
        self.boost_cooldown_duration = 5

    def update(self, keys, dt):

        self.handle_input(keys)
    
        # Damage recovery
        if self.game_state.IS_DAMAGED:
            self.damage_timer.activate()
            self.damage_timer.update()
            if not self.damage_timer.active:
                self.game_state.IS_DAMAGED = False

        self.vel *= FRICTION
        self.pos += self.vel
        self.pos.x = 150
        w, h = pg.display.get_surface().get_size()
        self.pos.y = max(0, min(h, self.pos.y))

        # Select current frame
        current_frame = (
            self.override_image or
            (self.damage_anim.get_current_frame() if self.is_damaged else
            self.boost_anim.get_current_frame() if self.is_boosting else
            self.basic_anim.get_current_frame())
        )
        rotated = pg.transform.rotozoom(current_frame, -self.angle, 1)
        self.image = rotated
        self.rect = rotated.get_rect(center=self.pos)

        # Hitbox and mask
        hitbox_surface = pg.Surface((self.hitbox_length, self.hitbox_height), pg.SRCALPHA)
        pg.draw.rect(hitbox_surface, (255,255,255), (0,0,self.hitbox_length,self.hitbox_height))
        rotated_hitbox = pg.transform.rotozoom(hitbox_surface, -self.angle, 1)
        offset_vector = pg.Vector2(200, 0).rotate(-self.angle)
        self.mask_rect = rotated_hitbox.get_rect(center=(self.pos + offset_vector))

    def draw(self, surface):

        if self.override_image and (time.time() - self._override_start > self._override_duration):
            self.override_image = None
            self.basic_anim.reset()

        # Update animations and draw
        if self.override_image:
            frame = self.override_image
        elif self.is_damaged:
            self.damage_anim.update()
            frame = self.damage_anim.get_current_frame()
        elif self.is_boosting:
            self.boost_anim.update()
            frame = self.boost_anim.get_current_frame()
        else:
            self.basic_anim.update()
            frame = self.basic_anim.get_current_frame()

        rotated = pg.transform.rotozoom(frame, -self.angle, 1)
        self.image = rotated
        self.rect = rotated.get_rect(center=self.pos)
        surface.blit(self.image, self.rect.topleft)

    def take_damage(self, amount: int):

        if self.game_state.player_health < 0:
            self.game_state.game_over("Assets/images/win_lose/game_over.png", 5000)
        else:
            ship_data.collision_sfx.play()
            self.player_health -= 25

        max_health = 150*
        step = 25

        self.game_state.health_index = min(len(self.health_info["paths"]) - 1,
                                (max_health - self.game_state.player_health) // step)

    def get_mask(self):
        return self.mask, self.mask_rect.topleft

    def handle_input(self, keys):
        # Rotation
        if keys[pg.K_LEFT]:
            self.angle -= ROTATION_SPEED
        if keys[pg.K_RIGHT]:
            self.angle += ROTATION_SPEED
        self.angle = max(-MAX_ANGLE, min(MAX_ANGLE, self.angle))

        # Thrust
        if keys[pg.K_UP]:
            forward = pg.Vector2(0, -1).rotate(self.angle)
            self.vel += forward * THRUST_POWER
        if keys[pg.K_DOWN]:
            backward = pg.Vector2(0, 1).rotate(self.angle)
            self.vel += backward * (THRUST_POWER * 0.5)

        for e in pg.event.get():
            if e.type == pg.KEYDOWN and e.key == pg.K_ESCAPE:
                self.game_state.current_level = 'Interior'
                return self.game_state.current_level

        current_time = time.time()
        if keys[pg.K_SPACE] and not self.is_boosting:
            if (current_time - self.boost_cooldown_time) > self.boost_cooldown_duration:
                self.is_boosting = True
                ship_data.ship_boost_sfx.play()
                self.boost_start_time = current_time

        if self.is_boosting and (current_time - self.boost_start_time > self.boost_duration):
            self.is_boosting = False
            ship_data.ship_boost_sfx.stop()
            self.boost_cooldown_time = current_time
