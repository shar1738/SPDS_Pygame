from pygame import mixer

mixer.init()
pickup_sfx = mixer.Sound("Assets/sfx/power_up.wav")
collision_sfx = mixer.Sound("Assets/sfx/explosion.mp3")
ship_basic_sfx = mixer.Sound("Assets/sfx/ship_basic.mp3")
ship_boost_sfx = mixer.Sound("Assets/sfx/ship_boost.wav")
yay_sfx = mixer.Sound("Assets/sfx/YAY.mp3")
fail_sfx = mixer.Sound("Assets/sfx/failed.mp3")
alarm_sfx = mixer.Sound("Assets/sfx/alarm.mp3")
gooing_sfx = mixer.Sound("Assets/sfx/gooing.mp3")
song = mixer.Sound("Assets/sfx/song.mp3")
