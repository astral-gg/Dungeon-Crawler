import pygame as pg

def scaled_dimensions(old_dimensions,fx,fy):
	return int(old_dimensions[0]//fx), int(old_dimensions[1]//fy)

class Button():
	
	def __init__(self, position, image_path, scale=False, fx=1, fy=1):
		self.position = position
		self.fx, self.fy = fx, fy
		self.image = pg.image.load(image_path).convert_alpha()
		if scale:
			new_width, new_height = scaled_dimensions(self.image.get_size(),self.fx, self.fy)
			self.image = pg.transform.scale(self.image, (new_width, new_height))
			
		self.rect = self.image.get_rect(center=self.position)
		
	def draw(self, display):
		display.blit(self.image, self.rect)
	
	def update(self):
		pass