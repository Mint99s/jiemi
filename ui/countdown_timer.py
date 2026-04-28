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
        """Render the main timer display with enhanced visuals."""
        time_string = self.get_time_string()
        color = self.get_color()
        
        center_x = SCREEN_WIDTH // 2
        center_y = 30
        
        is_danger = self.remaining_seconds <= self.danger_threshold
        is_warning = self.remaining_seconds <= self.warning_threshold
        
        if is_danger:
            if int(time.time() * 3) % 2 == 0:
                pulse_surf = pygame.Surface((180, 60), pygame.SRCALPHA)
                for i in range(15):
                    alpha = int(80 * (1 - i / 15))
                    pygame.draw.rect(pulse_surf, (*RED, alpha), 
                                    (15 - i, 15 - i, 150 + i*2, 30 + i*2), 
                                    border_radius=10 + i//2)
                self.screen.blit(pulse_surf, (center_x - 90, center_y - 30))
        
        time_surface = self.fonts['large'].render(time_string, True, color)
        time_rect = time_surface.get_rect(centerx=center_x, y=center_y)
        
        shadow_surface = self.fonts['large'].render(time_string, True, (0, 0, 0, 150))
        shadow_rect = shadow_surface.get_rect(centerx=center_x + 2, y=center_y + 2)
        self.screen.blit(shadow_surface, shadow_rect)
        
        self.screen.blit(time_surface, time_rect)
        
        label_color = (180, 180, 180)
        if is_warning:
            label_color = (255, 200, 100)
        if is_danger:
            label_color = (255, 100, 100)
        
        label = self.fonts['small'].render("TIME REMAINING", True, label_color)
        label_rect = label.get_rect(centerx=center_x, y=time_rect.bottom + 5)
        
        label_shadow = self.fonts['small'].render("TIME REMAINING", True, (0, 0, 0, 100))
        label_shadow_rect = label_shadow.get_rect(centerx=center_x + 1, y=time_rect.bottom + 6)
        self.screen.blit(label_shadow, label_shadow_rect)
        
        self.screen.blit(label, label_rect)
    
    def _render_warning_effects(self):
        """Render visual warning effects when time is low with enhanced visuals."""
        if self.remaining_seconds <= self.danger_threshold:
            intensity = int((self.danger_threshold - self.remaining_seconds) / self.danger_threshold * 80)
            if intensity > 0:
                flash = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
                
                if int(time.time() * 4) % 2 == 0:
                    alpha = random.randint(intensity // 2, intensity)
                    flash.fill((255, 0, 0, alpha))
                else:
                    alpha = random.randint(0, intensity // 3)
                    flash.fill((255, 50, 50, alpha))
                
                self.screen.blit(flash, (0, 0))
    
    def _render_progress_bar(self):
        """Render a progress bar showing time remaining with enhanced visuals."""
        bar_width = 220
        bar_height = 12
        bar_x = SCREEN_WIDTH // 2 - bar_width // 2
        bar_y = 72
        
        progress = self.remaining_seconds / self.initial_seconds
        filled_width = int(bar_width * progress)
        
        border_rect = pygame.Rect(bar_x, bar_y, bar_width, bar_height)
        
        bg_lighter = (60, 60, 80)
        bg_darker = (40, 40, 60)
        draw_gradient_rect(self.screen, border_rect, bg_lighter, bg_darker, vertical=True)
        
        pygame.draw.rect(self.screen, (100, 100, 130), border_rect, 2, border_radius=6)
        
        if filled_width > 0:
            filled_rect = pygame.Rect(bar_x + 1, bar_y + 1, filled_width - 2, bar_height - 2)
            
            if progress > 0.5:
                bar_lighter = (120, 200, 120)
                bar_darker = (80, 160, 80)
            elif progress > 0.25:
                bar_lighter = (220, 200, 100)
                bar_darker = (180, 160, 60)
            else:
                bar_lighter = (220, 100, 100)
                bar_darker = (180, 60, 60)
            
            draw_gradient_rect(self.screen, filled_rect, bar_lighter, bar_darker, vertical=True)
            
            inner_rect = filled_rect.inflate(-2, -2)
            highlight_rect = pygame.Rect(inner_rect.x, inner_rect.y, inner_rect.width, inner_rect.height // 2)
            highlight_surf = pygame.Surface((highlight_rect.width, highlight_rect.height), pygame.SRCALPHA)
            highlight_surf.fill((255, 255, 255, 30))
            self.screen.blit(highlight_surf, highlight_rect.topleft)
