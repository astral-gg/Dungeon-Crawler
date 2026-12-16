import pygame as pg
from player import Player
from joystick import Joystick
import os
from button import Button
from config import BASE_PATH

pg.init()
pg.mixer.init()

font = pg.font.Font(None, 32)

def show_text(txt, display, pos):
	_txt_surface = font.render(txt, True, (255,255,255))
	display.blit(_txt_surface, pos)

def get_pos(x,y):
	global W,H
	return pg.Vector2(int(x * W), int(y * H))

screen = pg.display.set_mode((720, 360), pg.SCALED | pg.FULLSCREEN)
W,H = screen.get_size()
clock = pg.time.Clock()

base_path = BASE_PATH

# Background Music
pg.mixer.music.load(f"{base_path}/media/background_music.mp3")
pg.mixer.music.set_volume(0.6)
pg.mixer.music.play(-1)

player = Player(base_path, (W//2,H//2))
joystick = Joystick(base_path, (W*0.11,H*0.77), player)

# Button
attack_button = Button((W*0.91,H*0.80),f"{base_path}/ui/buttons/Digital Buttons/ABXY/button_xbox_digital_a_5.png", scale=True, fx=8,fy=8)
jump_button = Button((W*0.81,H*.90),f"{base_path}/ui/buttons/Digital Buttons/ABXY/button_xbox_digital_b_5.png", scale=True, fx=8,fy=8)

color = (255,0,0)

run = True
while run:
	screen.fill((30,30,30))
	dt = clock.tick()/1000
		
	for event in pg.event.get():
		if event.type == pg.QUIT:
			run = False
		
		if event.type == pg.FINGERDOWN:
			touch_cord = get_pos(event.x, event.y)
			
			if joystick.rect.collidepoint(touch_cord) and joystick.joystick_active is None:
				joystick.joystick_active = event.finger_id
			
			if attack_button.rect.collidepoint(touch_cord):
				player.attack()
		
		if event.type == pg.FINGERMOTION:
			if joystick.joystick_active is not None:
				pos = get_pos(event.x, event.y)
				if event.finger_id == joystick.joystick_active:
					joystick.last_pos = pos
					
		if event.type == pg.FINGERUP:
			if event.finger_id == joystick.joystick_active:
				joystick.reset()
			
	# Update
	player.update(dt)
	if joystick.joystick_active is not None:
		joystick.update(joystick.last_pos, dt)
	
	# Draw
	player.draw(screen)
	joystick.draw(screen)
	attack_button.draw(screen)
	jump_button.draw(screen)
	# Debug or show text
	
	pg.display.flip()
pg.quit()