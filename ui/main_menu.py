#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Main Menu UI Component
Provides the main menu interface with start, instructions, and quit options.
"""

import pygame
from config import SCREEN_WIDTH, SCREEN_HEIGHT, BUTTON_COLOR, BUTTON_HOVER, WHITE, DARK_BLUE
from game_state import GameState

class Button:
    """A reusable button class for UI elements."""
    
    def __init__(self, x, y, width, height, text, font, callback=None):
        """
        Initialize a button.
        
        Args:
            x, y: Position of the button
            width, height: Size of the button
            text: Button text
            font: Font for the text
            callback: Function to call when clicked
        """
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = font
        self.callback = callback
        self.hovered = False
        self.color = BUTTON_COLOR
        self.hover_color = BUTTON_HOVER
    
    def handle_event(self, event):
        """Handle mouse events for the button."""
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if self.hovered and self.callback:
                self.callback()
                return True
        return False
    
    def render(self, screen):
        """Render the button to the screen."""
        color = self.hover_color if self.hovered else self.color
        
        pygame.draw.rect(screen, color, self.rect, border_radius=10)
        pygame.draw.rect(screen, WHITE, self.rect, 3, border_radius=10)
        
        text_surface = self.font.render(self.text, True, WHITE)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

class MainMenu:
    """Main menu screen with animated background and buttons."""
    
    def __init__(self, screen, fonts, state_manager):
        """
        Initialize the main menu.
        
        Args:
            screen: Pygame screen surface
            fonts: Dictionary of fonts
            state_manager: Game state manager
        """
        self.screen = screen
        self.fonts = fonts
        self.state_manager = state_manager
        
        self.animation_offset = 0
        self._create_buttons()
    
    def _create_buttons(self):
        """Create menu buttons."""
        button_width = 300
        button_height = 60
        center_x = SCREEN_WIDTH // 2
        
        self.buttons = [
            Button(
                center_x - button_width // 2, 350,
                button_width, button_height,
                "Start Game", self.fonts['large'],
                self._start_game
            ),
            Button(
                center_x - button_width // 2, 440,
                button_width, button_height,
                "Instructions", self.fonts['large'],
                self._show_instructions
            ),
            Button(
                center_x - button_width // 2, 530,
                button_width, button_height,
                "Quit", self.fonts['large'],
                self._quit_game
            )
        ]
        
        self.showing_instructions = False
    
    def _start_game(self):
        """Start a new game."""
        self.state_manager.set_state(GameState.INTRO)
    
    def _show_instructions(self):
        """Show/hide instructions."""
        self.showing_instructions = not self.showing_instructions
    
    def _quit_game(self):
        """Quit the game."""
        pygame.event.post(pygame.event.Event(pygame.QUIT))
    
    def handle_event(self, event):
        """Handle menu events."""
        if self.showing_instructions:
            if event.type == pygame.MOUSEBUTTONDOWN or event.type == pygame.KEYDOWN:
                self.showing_instructions = False
            return
        
        for button in self.buttons:
            if button.handle_event(event):
                return
    
    def update(self):
        """Update menu animation."""
        self.animation_offset += 0.5
        if self.animation_offset > 100:
            self.animation_offset = 0
    
    def render(self):
        """Render the main menu."""
        self._render_background()
        self._render_title()
        
        if self.showing_instructions:
            self._render_instructions()
        else:
            for button in self.buttons:
                button.render(self.screen)
    
    def _render_background(self):
        """Render animated background."""
        for y in range(0, SCREEN_HEIGHT, 50):
            offset = int((y + self.animation_offset) % 100)
            color_intensity = 30 + offset // 2
            pygame.draw.rect(
                self.screen,
                (color_intensity // 2, color_intensity // 2, color_intensity),
                (0, y, SCREEN_WIDTH, 50)
            )
        
        self._draw_floating_particles()
    
    def _draw_floating_particles(self):
        """Draw floating decorative particles."""
        import random
        random.seed(int(self.animation_offset * 10))
        
        for _ in range(20):
            x = random.randint(0, SCREEN_WIDTH)
            y = random.randint(0, SCREEN_HEIGHT)
            size = random.randint(2, 5)
            alpha = random.randint(50, 150)
            
            particle = pygame.Surface((size, size), pygame.SRCALPHA)
            pygame.draw.circle(particle, (200, 200, 255, alpha), (size//2, size//2), size//2)
            self.screen.blit(particle, (x, y))
    
    def _render_title(self):
        """Render the game title."""
        title_text = "MYSTERY MANOR"
        subtitle_text = "Escape Room Adventure"
        
        title_surface = self.fonts['title'].render(title_text, True, (255, 215, 0))
        title_rect = title_surface.get_rect(center=(SCREEN_WIDTH // 2, 150))
        
        glow_surface = self.fonts['title'].render(title_text, True, (255, 215, 0, 100))
        for offset in [(-2, 0), (2, 0), (0, -2), (0, 2)]:
            glow_rect = title_rect.move(offset)
            self.screen.blit(glow_surface, glow_rect)
        
        self.screen.blit(title_surface, title_rect)
        
        subtitle_surface = self.fonts['medium'].render(subtitle_text, True, (200, 200, 200))
        subtitle_rect = subtitle_surface.get_rect(center=(SCREEN_WIDTH // 2, 230))
        self.screen.blit(subtitle_surface, subtitle_rect)
    
    def _render_instructions(self):
        """Render the instructions screen."""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 220))
        self.screen.blit(overlay, (0, 0))
        
        title = self.fonts['large'].render("HOW TO PLAY", True, (255, 215, 0))
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 100))
        self.screen.blit(title, title_rect)
        
        instructions = [
            ("MOVEMENT:", "Click on the floor or use arrow keys to move"),
            ("INTERACTION:", "Click on objects to examine or interact with them"),
            ("INVENTORY:", "Press 'I' or click the bag icon to open inventory"),
            ("COMBINE:", "Select two items and click 'Combine' to merge them"),
            ("HINTS:", "Press 'H' for hints (limited uses)"),
            ("GOAL:", "Explore rooms, solve puzzles, and escape before time runs out!"),
            ("", ""),
            ("Click anywhere or press any key to return", "")
        ]
        
        y_offset = 180
        for header, text in instructions:
            if header:
                header_surface = self.fonts['medium'].render(header, True, (255, 215, 0))
                self.screen.blit(header_surface, (200, y_offset))
                if text:
                    text_surface = self.fonts['small'].render(text, True, (255, 255, 255))
                    self.screen.blit(text_surface, (400, y_offset + 5))
            y_offset += 60
