import pygame as pg
from math import floor

def scale_down(image, scale_x, scale_y):
	image_width, image_height = image.get_size()
	image_width, image_height = floor(image_width//scale_x), floor(image_height//scale_y)
	
	return pg.transform.scale(image, (image_width, image_height))

class Joystick():
	def __init__(self, path, pos):
		self.path = path
		
		self.joystick = pg.image.load(f"{self.path}/ui/joystick/JoystickSplitted.png").convert_alpha()
		self.joystick = scale_down(self.joystick, 6,6)
		self.jw, self.jh = self.joystick.get_size()
		
		self.handle = pg.image.load(f"{self.path}/ui/joystick/SmallHandleFilledGrey.png").convert_alpha()
		self.handle = scale_down(self.handle,4,4)
		
		self.rect = self.joystick.get_rect(center=(pos))
		self.handle_rect = self.handle.get_rect(center=self.rect.center)
		
		# for vector movement
		self.direction = None
		self.distance, self.angle = None, None
		self.max_radius = 23
	
	def draw(self, screen):
		screen.blit(self.joystick, self.rect)
		screen.blit(self.handle, self.handle_rect)
	
	def update(self, touch_cord):
		if touch_cord:
			self.direction = touch_cord - self.rect.center
			if self.direction.length() >= self.max_radius:
				self.direction = self.direction.clamp_magnitude(self.max_radius)
			
			self.handle_rect.center = self.direction + self.rect.center
			self.distance, self.angle = self.direction.as_polar()
			
			return self.direction.normalize() if self.direction != pg.Vector2(0,0) else None
		
		self.handle_rect.center = self.rect.center