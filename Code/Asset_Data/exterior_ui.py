import Code.Scenes.settings as S

EXT_UI_ELEMENTS = {
    "customers": {
        "paths": [
            f"Assets/images/exterior/customers/costumer{i}.png" for i in range(1, 7)
        ],
        "size": (S.SCREEN_WIDTH // 10, S.SCREEN_HEIGHT // 10),
    },
    "pizza_timer": {
        "paths": [
            "Assets/images/exterior/pizza_timer/full_time.png",
            *[f"Assets/images/exterior/pizza_timer/pt{i}.png" for i in range(1, 12)],
        ],
        "size": (128, 128),
    },
    "health": {
        "paths": [f"Assets/images/exterior/hearts/a_{i}h.png" for i in range(1, 8)],
        "size": (S.SCREEN_WIDTH // 10, S.SCREEN_HEIGHT // 10),
        "position": (S.SCREEN_WIDTH // 100, S.SCREEN_HEIGHT + 10),
    },
    "nitro": {
        "paths": [
            "Assets/images/exterior/ui/nitro_locked.png",
            "Assets/images/exterior/ui/nitro_unlocked.png",
        ],
        "size": (S.SCREEN_WIDTH // 10, S.SCREEN_HEIGHT // 10),
        "position": (S.SCREEN_WIDTH // 8, S.SCREEN_HEIGHT),
    },
    "costumer_label": {
        "paths": ["Assets/images/exterior/customers/costumer_label.png"],
        "size": (S.SCREEN_WIDTH // 8, S.SCREEN_HEIGHT // 8),
    },
    "esc_ship": {
        "paths": ["Assets/images/objects/ship/escape_interior.png"],
        "size": (S.SCREEN_WIDTH * 1.54 / 10, S.SCREEN_HEIGHT * 1.54 / 10),
    },
    "hole": {
        "paths": ["Assets/images/exterior/ui/hole_found.png"],
        "size": (S.SCREEN_WIDTH * 1.2 / 10, S.SCREEN_HEIGHT * 1.2 / 10),
    },
    "fix_hole": {
        "paths": ["Assets/images/exterior/ui/press_space.png"],
        "size": (S.SCREEN_WIDTH * 1.54 / 10, S.SCREEN_HEIGHT * 1.54 / 10),
    },
    "esc_interior": {
        "paths": ["Assets/images/exterior/ui/escape_exterior.png"],
        "size": (S.SCREEN_WIDTH * 1.54 / 10, S.SCREEN_HEIGHT * 1.54 / 10),
    },
    "space": {
        "paths": ["Assets/images/exterior/ui/press_space.png"],
        "size": (S.SCREEN_WIDTH * 2.54 / 10, S.SCREEN_HEIGHT * 2.6 / 10),
    },
}
