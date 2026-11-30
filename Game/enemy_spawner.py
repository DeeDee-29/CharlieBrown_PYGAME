"""" Spawners!!! """

import pygame


class Enemy_Spawner():
    def __init__(self):
        self.last_recorded_time = pygame.time.get_ticks()
    
    def update(self, enemy, group):
        self.current_time = pygame.time.get_ticks()
        if len(group) < 10:
            if self.current_time > self.last_recorded_time + 1000:
                self.last_recorded_time = self.current_time
                group.add(enemy)
    
