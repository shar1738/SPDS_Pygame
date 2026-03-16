import pygame as pg

def load_scaled_image(path, size):
    return pg.transform.scale(pg.image.load(path).convert_alpha(), size)
