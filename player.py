import pygame as pg

def scale(image, scale_x, scale_y):
	image_width, image_height = image.get_size()
	image_width, image_height = image_width * scale_x, image_height * scale_y
	
	return pg.transform.scale(image, (image_width, image_height))

class Player():
	def __init__(self, path, pos):
		self.path = path
		
		# Player states
		self.alive = True
		self.idle = True
		self.last_animate = 0
		self.run_animate_delay = 120
		self.idle_animate_delay = 120
		
		# Attack parameters
		self.attack_var = False
		self.last_attack = 0
		self.attack_delay = 1500 #every 1.5 seconds
		
		# Player position and attributes
		self.x, self.y = pos
		self.pos = pg.Vector2((self.x, self.y))
		self.speed = 100
		self.direction = None
		self.pos_target = None
		self.health = 100
		self.base_attack = 20
		
		# Player animation
		self.image = None
		self.flip_image = None
		
		_idle_sprite_sheet = pg.image.load(f"{self.path}/heroes/knight/knight_idle_spritesheet.png").convert_alpha()
		self._idle_sprite_sheet = scale(_idle_sprite_sheet,2,2)
		self.idle_w, self.idle_h = self._idle_sprite_sheet.get_size()
		self.idle_frames = [self._idle_sprite_sheet.subsurface(x,0,32,32) for x in range(0,self.idle_w,32)]
		
		_run_sprite_sheet = pg.image.load(f"{self.path}/heroes/knight/knight_run_spritesheet.png").convert_alpha()
		self._run_sprite_sheet = scale(_run_sprite_sheet, 2,2)
		self.run_w, self.run_h = self._run_sprite_sheet.get_size()
		self.run_frames = [self._run_sprite_sheet.subsurface(x,0,32,32) for x in range(0,self.idle_w,32)]	
		
		self.rect = self._idle_sprite_sheet.subsurface(0,0,32,32).get_rect(center=(self.pos))
		
		self.frame_counter = 0
		self.max_frame = len(self.idle_frames)
		
		self.flip = False
	
	def draw(self, screen):
		if self.image:
			if self.flip:
				self.flip_image = pg.transform.flip(self.image, True, False)
				screen.blit(self.flip_image, self.rect)
			else:
				screen.blit(self.image, self.rect)
		
	def animate(self):
		if self.idle:
			if (pg.time.get_ticks() - self.last_animate >= self.idle_animate_delay) or self.last_animate == 0:
				self.image = self.idle_frames[self.frame_counter]
				self.last_animate = pg.time.get_ticks()
				self.frame_counter += 1
				if self.frame_counter >= self.max_frame:
					self.frame_counter = 0
				
		if not self.idle:
			if pg.time.get_ticks() - self.last_animate >= self.run_animate_delay:
				self.image = self.run_frames[self.frame_counter]
				self.last_animate = pg.time.get_ticks()
				
				self.frame_counter += 1
				if self.frame_counter >= self.max_frame:
					self.frame_counter = 0
	
	def move(self, direction, dt):
		if self.idle:
			self.idle = False
			
		if direction:
			velocity = self.speed * direction
			self.pos += velocity * dt
			self.rect.center = self.pos
			
			if direction[0] < 0:
				self.flip = True
			else:
				self.flip = False
				
		else:
			self.idle = True
			
	def update(self, dt):
		# Animate if alive
		if self.alive:
			self.animate()
	
	def attack(self):
		if pg.time.get_ticks() - self.last_attack >= self.attack_delay:
			self.attack_var = True