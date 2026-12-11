import pygame as pg
from player import Player
from joystick import Joystick
import os

pg.init()

font = pg.font.Font(None, 32)

def show_text(txt, display, pos):
	_txt_surface = font.render(txt, True, (255,255,255))
	display.blit(_txt_surface, pos)

def get_pos(x,y):
	global W,H
	return pg.Vector2(int(x * W), int(y * H))

screen = pg.display.set_mode((360,180), pg.SCALED | pg.FULLSCREEN, vsync=1)
W,H = screen.get_size()
clock = pg.time.Clock()

base_path = f"{os.path.dirname(os.path.abspath(__file__))}/assets"

player = Player(base_path, (W//2,H//2))
joystick = Joystick(base_path, (40,140))
touch_cord = None
direction = None
color = (255,0,0)

run = True
while run:
	screen.fill((30,30,30))
	dt = clock.tick(60)/1000
		
	for event in pg.event.get():
		if event.type == pg.QUIT:
			run = False
		
		if event.type == pg.FINGERDOWN or event.type == pg.FINGERMOTION:
			touch_cord = get_pos(event.x, event.y)
			
		if event.type == pg.FINGERUP:
			touch_cord = None
			direction = None
			color = (0,0,255)
			
	# Update
	player.update(dt)
	player.move(direction, dt)
	if touch_cord:
		if joystick.rect.collidepoint(touch_cord):
			color = (0,255,0)
			direction = joystick.update(touch_cord)
		else:
			touch_cord = None
			direction = None
			joystick.handle_rect.center = joystick.rect.center
		
	# Draw
	player.draw(screen)
	joystick.draw(screen)
	
	# Debug or show text
	show_text(f"Direction: {direction}",screen, (0,0))
	
	pg.display.flip()
pg.quit()