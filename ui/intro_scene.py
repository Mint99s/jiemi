#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Introduction Scene
Displays the game's backstory and sets up the narrative.
"""

import pygame
from config import SCREEN_WIDTH, SCREEN_HEIGHT, WHITE, DARK_BLUE
from game_state import GameState

class IntroScene:
    """Introduction scene with typewriter text effect."""
    
    def __init__(self, screen, fonts, state_manager):
        """
        Initialize the introduction scene.
        
        Args:
            screen: Pygame screen surface
            fonts: Dictionary of fonts
            state_manager: Game state manager
        """
        self.screen = screen
        self.fonts = fonts
        self.state_manager = state_manager
        
        self.story_pages = self._create_story_pages()
        self.current_page = 0
        self.text_index = 0
        self.typing_speed = 2
        self.typing_counter = 0
        self.page_complete = False
        self.fade_alpha = 0
        self.fading_in = True
    
    def _create_story_pages(self):
        """Create the story pages for the introduction."""
        return [
            {
                "title": "The Letter",
                "content": [
                    "You wake up in a dimly lit room, head throbbing.",
                    "",
                    "The last thing you remember is accepting an invitation",
                    "to explore the mysterious 'Mystery Manor'...",
                    "",
                    "A crumpled letter lies on the table beside you:"
                ]
            },
            {
                "title": "The Letter (Continued)",
                "content": [
                    "'Welcome, curious soul, to Mystery Manor.'",
                    "",
                    "'You have been chosen to test your wits against",
                    "the puzzles I have prepared.'",
                    "",
                    "'Escape within 10 minutes, and the truth of this",
                    "place shall be revealed to you.'",
                    "",
                    "'Fail, and you shall become part of the manor's",
                    "collection of lost souls...'",
                    "",
                    "- The Owner"
                ]
            },
            {
                "title": "Your Situation",
                "content": [
                    "You look around. The door is locked.",
                    "",
                    "The room appears to be an old-fashioned living room.",
                    "",
                    "There must be clues hidden somewhere...",
                    "",
                    "Something tells you this is only the beginning.",
                    "",
                    "The clock is ticking. Can you escape?"
                ]
            },
            {
                "title": "Ready?",
                "content": [
                    "Controls:",
                    "",
                    "  - Click to move and interact",
                    "  - Press 'I' for Inventory",
                    "  - Press 'H' for Hints",
                    "  - Press 'ESC' to Pause",
                    "",
                    "",
                    "Click anywhere or press SPACE to begin..."
                ]
            }
        ]
    
    def handle_event(self, event):
        """Handle events for the introduction scene."""
        if event.type == pygame.MOUSEBUTTONDOWN or event.type == pygame.KEYDOWN:
            if self.page_complete:
                self._next_page()
            else:
                self._skip_typing()
    
    def _next_page(self):
        """Move to the next page or start the game."""
        if self.current_page < len(self.story_pages) - 1:
            self.current_page += 1
            self.text_index = 0
            self.page_complete = False
            self.fade_alpha = 0
            self.fading_in = True
        else:
            self.state_manager.set_state(GameState.ROOM_1)
    
    def _skip_typing(self):
        """Skip the typing animation for the current page."""
        current_content = self.story_pages[self.current_page]["content"]
        total_chars = sum(len(line) for line in current_content)
        self.text_index = total_chars
        self.page_complete = True
    
    def update(self):
        """Update the introduction animation."""
        if self.fading_in:
            self.fade_alpha = min(255, self.fade_alpha + 5)
            if self.fade_alpha >= 255:
                self.fading_in = False
        
        if not self.fading_in and not self.page_complete:
            self.typing_counter += 1
            if self.typing_counter >= self.typing_speed:
                self.typing_counter = 0
                self.text_index += 1
                
                current_content = self.story_pages[self.current_page]["content"]
                total_chars = sum(len(line) for line in current_content)
                if self.text_index >= total_chars:
                    self.page_complete = True
    
    def render(self):
        """Render the introduction scene."""
        self.screen.fill(DARK_BLUE)
        
        self._render_decorative_border()
        
        current_page = self.story_pages[self.current_page]
        
        self._render_title(current_page["title"])
        self._render_content(current_page["content"])
        
        if self.page_complete and self.current_page < len(self.story_pages) - 1:
            self._render_continue_hint()
        
        self._render_page_indicator()
    
    def _render_decorative_border(self):
        """Render a decorative border around the screen."""
        border_rect = pygame.Rect(50, 50, SCREEN_WIDTH - 100, SCREEN_HEIGHT - 100)
        pygame.draw.rect(self.screen, (80, 80, 120), border_rect, 3)
        
        corner_size = 20
        corners = [
            (50, 50),
            (SCREEN_WIDTH - 50 - corner_size, 50),
            (50, SCREEN_HEIGHT - 50 - corner_size),
            (SCREEN_WIDTH - 50 - corner_size, SCREEN_HEIGHT - 50 - corner_size)
        ]
        
        for corner in corners:
            pygame.draw.rect(self.screen, (255, 215, 0), (corner[0], corner[1], corner_size, corner_size), 2)
    
    def _render_title(self, title):
        """Render the page title with fade-in effect."""
        alpha = min(255, self.fade_alpha)
        title_surface = self.fonts['large'].render(title, True, (255, 215, 0))
        title_surface.set_alpha(alpha)
        title_rect = title_surface.get_rect(center=(SCREEN_WIDTH // 2, 120))
        self.screen.blit(title_surface, title_rect)
        
        underline = pygame.Rect(SCREEN_WIDTH // 2 - 150, 160, 300, 3)
        underline_surface = pygame.Surface((300, 3), pygame.SRCALPHA)
        underline_surface.fill((255, 215, 0, alpha))
        self.screen.blit(underline_surface, (underline.x, underline.y))
    
    def _render_content(self, content_lines):
        """Render the story content with typewriter effect."""
        y_offset = 200
        chars_displayed = 0
        
        for line in content_lines:
            if chars_displayed >= self.text_index:
                remaining = self.text_index - chars_displayed
                if remaining > 0:
                    display_line = line[:remaining]
                else:
                    break
            else:
                display_line = line
            
            if display_line:
                text_surface = self.fonts['medium'].render(display_line, True, WHITE)
                text_rect = text_surface.get_rect(center=(SCREEN_WIDTH // 2, y_offset))
                self.screen.blit(text_surface, text_rect)
            
            chars_displayed += len(line)
            y_offset += 45
    
    def _render_continue_hint(self):
        """Render the 'click to continue' hint."""
        import time
        if int(time.time() * 2) % 2 == 0:
            hint = self.fonts['small'].render("Click or press SPACE to continue...", True, (180, 180, 180))
            hint_rect = hint.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 100))
            self.screen.blit(hint, hint_rect)
    
    def _render_page_indicator(self):
        """Render the page indicator dots."""
        dot_radius = 6
        dot_spacing = 20
        start_x = SCREEN_WIDTH // 2 - (dot_spacing * (len(self.story_pages) - 1)) // 2
        y = SCREEN_HEIGHT - 60
        
        for i in range(len(self.story_pages)):
            x = start_x + (i * dot_spacing)
            color = (255, 215, 0) if i == self.current_page else (100, 100, 100)
            pygame.draw.circle(self.screen, color, (x, y), dot_radius)
