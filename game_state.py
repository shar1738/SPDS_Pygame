import pygame as pg
import random

import Code.Scenes.settings as S
import Code.Asset_Data.exterior_ui as ext_ui
from Code.Asset_Data.sfx import song 

from Code.Scenes.exterior import Exterior
from Code.Scenes.interior import Interior
from Code.Scenes.main_menu import MainMenu
from Code.Scenes.mini_game import MiniGame

SCENES = {
    "Exterior": Exterior,
    "MainMenu": MainMenu,
    "Interior": Interior,
    "MiniGame": MiniGame,
}

DISTANCE_RATE = 5
INI_DISTANCE = 0
START_TIME = random.randint(240, 285)

class GameState:
    def __init__(self):

        self.playing = True
        self.current_level = "Exterior"  # "Exterior", "Interior", or "MiniGame"

        self.player_health = 150
        self.health_info = ext_ui.EXT_UI_ELEMENTS["health"]
        self.health_index = 0    # Default index (full health)
        self.health_frame = ext_ui.EXT_UI_ELEMENTS["health"]["paths"][self.health_index] 
        
        self.distance = random.randint(500, 2500)

        self.rand_time = START_TIME
        self.clock = pg.time.Clock()
        self.dt_ms = self.clock.tick(60)

        self.customer_path = random.choice(ext_ui.EXT_UI_ELEMENTS["customers"]["paths"])

        # Customer persistence (store image path instead of object reference)
        self.holes = None
        self.hole_positions = None
        self.spaceman_position = None

    def game_over(self, path, delay):
        song.stop()
        game_over_img = pg.image.load(path).convert_alpha()
        rect = game_over_img.get_rect(center=(S.SCREEN_WIDTH // 2, S.SCREEN_HEIGHT // 2))
        self.screen.blit(game_over_img, rect.topleft)
        pg.display.flip()
        pg.time.delay(delay)
        self.playing = False