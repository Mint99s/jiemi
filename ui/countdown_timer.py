#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Countdown Timer
Provides the game's time limit with visual feedback.
"""

import pygame
import time
import random
from config import SCREEN_WIDTH, SCREEN_HEIGHT, WHITE, RED, YELLOW, GREEN, GRAY, DARK_GRAY
from ui.ui_utils import (
    draw_gradient_rect, draw_rounded_rect, draw_glow_effect,
    draw_shadow, draw_text_with_shadow, draw_circular_progress
)

class CountdownTimer:
    """Countdown timer for the escape room game."""
    
    def __init__(self, screen, fonts, initial_seconds):
        """
        Initialize the countdown timer.
        
        Args:
            screen: Pygame screen surface
            fonts: Dictionary of fonts
            initial_seconds: Initial time in seconds
        """
        self.screen = screen
        self.fonts = fonts
        self.initial_seconds = initial_seconds
        self.remaining_seconds = initial_seconds
        self.is_paused = False
        self.last_update = pygame.time.get_ticks()
        self.warning_threshold = 60  # 1 minute warning
        self.danger_threshold = 30   # 30 seconds danger
    
    def reset(self):
        """Reset the timer to the initial time."""
        self.remaining_seconds = self.initial_seconds
        self.last_update = pygame.time.get_ticks()
    
    def pause(self):
        """Pause the timer."""
        self.is_paused = True
    
    def resume(self):
        """Resume the timer."""
        self.is_paused = False
        self.last_update = pygame.time.get_ticks()
    
    def update(self):
        """Update the timer."""
        if not self.is_paused:
            current_time = pygame.time.get_ticks()
            elapsed = (current_time - self.last_update) / 1000.0
            
            if elapsed >= 1.0:
                self.remaining_seconds -= int(elapsed)
                self.last_update = current_time
                
                if self.remaining_seconds < 0:
                    self.remaining_seconds = 0
    
    def add_time(self, seconds):
        """
        Add time to the timer.
        
        Args:
            seconds: Number of seconds to add
        """
        self.remaining_seconds += seconds
    
    def time_up(self):
        """
        Check if time is up.
        
        Returns:
            True if time has run out, False otherwise
        """
        return self.remaining_seconds <= 0
    
    def get_time_string(self):
        """
        Get the remaining time as a formatted string.
        
        Returns:
            Formatted time string (MM:SS)
        """
        minutes = int(self.remaining_seconds // 60)
        seconds = int(self.remaining_seconds % 60)
        return f"{minutes:02d}:{seconds:02d}"
    
    def get_color(self):
        """
        Get the appropriate color based on remaining time.
        
        Returns:
            RGB color tuple
        """
        if self.remaining_seconds <= self.danger_threshold:
            return RED
        elif self.remaining_seconds <= self.warning_threshold:
            return YELLOW
        else:
            return WHITE
    
    def handle_event(self, event):
        """Handle timer-related events."""
        pass
    
    def render(self):
        """Render the timer to the screen."""
        self._render_timer_display()
        self._render_warning_effects()
        self._render_progress_bar()
    
    def _render_timer_display(self):
        """Render the main timer display."""
        time_string = self.get_time_string()
        color = self.get_color()
        
        time_surface = self.fonts['large'].render(time_string, True, color)
        time_rect = time_surface.get_rect(centerx=SCREEN_WIDTH // 2, y=20)
        
        if self.remaining_seconds <= self.danger_threshold:
            import time
            if int(time.time() * 2) % 2 == 0:
                glow_surface = self.fonts['large'].render(time_string, True, RED)
                for offset in [(-2, 0), (2, 0), (0, -2), (0, 2)]:
                    glow_rect = time_rect.move(offset)
                    self.screen.blit(glow_surface, glow_rect)
        
        self.screen.blit(time_surface, time_rect)
        
        label = self.fonts['small'].render("TIME REMAINING", True, (150, 150, 150))
        label_rect = label.get_rect(centerx=SCREEN_WIDTH // 2, y=time_rect.bottom + 5)
        self.screen.blit(label, label_rect)
    
    def _render_warning_effects(self):
        """Render visual warning effects when time is low."""
        if self.remaining_seconds <= self.danger_threshold:
            import random
            intensity = int((self.danger_threshold - self.remaining_seconds) / self.danger_threshold * 50)
            if intensity > 0:
                flash = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
                flash.fill((255, 0, 0, random.randint(0, intensity)))
                self.screen.blit(flash, (0, 0))
    
    def _render_progress_bar(self):
        """Render a progress bar showing time remaining."""
        bar_width = 200
        bar_height = 8
        bar_x = SCREEN_WIDTH // 2 - bar_width // 2
        bar_y = 70
        
        progress = self.remaining_seconds / self.initial_seconds
        filled_width = int(bar_width * progress)
        
        border_rect = pygame.Rect(bar_x, bar_y, bar_width, bar_height)
        pygame.draw.rect(self.screen, (50, 50, 50), border_rect)
        
        if filled_width > 0:
            filled_rect = pygame.Rect(bar_x, bar_y, filled_width, bar_height)
            
            if progress > 0.5:
                bar_color = (100, 200, 100)
            elif progress > 0.25:
                bar_color = (200, 200, 100)
            else:
                bar_color = (200, 100, 100)
            
            pygame.draw.rect(self.screen, bar_color, filled_rect)
        
        pygame.draw.rect(self.screen, (100, 100, 100), border_rect, 1)
