# Outside libraries
import pygame as pg
from sys import exit

# Inside project
import Code.Scenes.settings as S
from game_state import GameState, SCENES
from Code.Asset_Data.sfx import song

class Main:
    def __init__(self):
        
        pg.init()
        pg.mixer.init()

        self.song = song
        self.song.set_volume(0.05)

        pg.display.set_caption("S.P.D.S")
        self.screen = pg.display.set_mode((S.SCREEN_WIDTH, S.SCREEN_HEIGHT), pg.RESIZABLE)

        self.clock = pg.time.Clock()

        self.game_state = GameState()

        self.game_state.current_level = "MainMenu"

    def run(self):
        while self.game_state.playing:
            self.song.play(-1)
            current_level = self.game_state.current_level
            pg.event.get()

            if current_level == 'Exterior':
                scene = SCENES["Exterior"](self.game_state, self.screen)
            elif current_level == 'Interior':
                scene = SCENES["Interior"](self.game_state, self.screen)
            elif current_level == 'MiniGame':
                scene = SCENES["MiniGame"](self.game_state, self.screen)
            else:
                print("Unknown scene. Exiting the game loop.")
                break

            # Run the current scene; its run() method should ideally return a new level or update game_state.
            next_scene = scene.run()
            if next_scene:
                self.game_state.current_level = next_scene

if __name__ == "__main__":
    Main().run()

else:
    exit()
