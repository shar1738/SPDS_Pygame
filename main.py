# Outside libraries
import pygame as pg
from sys import exit

# Inside project
import Code.Scenes.settings as S
from game_state import GameState, SCENES
from Code.Asset_Data.sfx import song

def main():

    pg.init()
    pg.mixer.init()

    pg.display.set_caption("S.P.D.S")
    screen = pg.display.set_mode((S.SCREEN_WIDTH, S.SCREEN_HEIGHT), pg.RESIZABLE)

    clock = pg.time.Clock()

    game_state = GameState()

    song.set_volume(0.05)
    song.play(-1)

    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT():
                pg.quit()
                exit()

        current_scene = game_state.current_scene

        if current_scene == 'Exterior':
            scene = SCENES["Exterior"](game_state, screen)
        elif current_scene == 'Interior':
            scene = SCENES["Interior"](game_state, screen)
        elif current_scene == 'MiniGame':
            scene = SCENES["MiniGame"](game_state, screen)
        else:
            print("Unknown scene. Exiting the game loop.")
            break

        scene.run() 
        pg.display.update()
        pg.clock.tick(S.FPS)
