#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Hint System
Provides hints to the player with limited uses and cooldown.
"""

import pygame
from config import SCREEN_WIDTH, SCREEN_HEIGHT, WHITE, GRAY, DARK_GRAY, MAX_HINTS, HINT_COOLDOWN, GREEN, YELLOW, RED
from ui.ui_utils import (
    draw_gradient_rect, draw_rounded_rect, draw_glow_effect,
    draw_shadow, draw_text_with_shadow
)

class HintSystem:
    """Manages hints for the game."""
    
    def __init__(self, screen, fonts):
        """
        Initialize the hint system.
        
        Args:
            screen: Pygame screen surface
            fonts: Dictionary of fonts
        """
        self.screen = screen
        self.fonts = fonts
        
        self.hints_remaining = MAX_HINTS
        self.cooldown_timer = 0
        self.is_showing_hint = False
        self.current_hint = ""
        self.hint_position = 0
        self.current_room = 'room1'
        
        self.hints_database = self._create_hints_database()
    
    def _create_hints_database(self):
        """Create the database of hints organized by room and situation."""
        return {
            'room1': {
                'general': [
                    "Look around carefully. Every object could be important.",
                    "Try clicking on everything. Some things might be interactive.",
                    "Check under and behind furniture for hidden items."
                ],
                'drawer': [
                    "The desk drawer might contain something useful.",
                    "Have you tried opening the desk drawer?"
                ],
                'note': [
                    "There might be a note or piece of paper somewhere.",
                    "Pieces of paper often contain important clues."
                ],
                'key': [
                    "Keys are usually hidden in drawers or behind objects.",
                    "A small key might be hidden somewhere in this room."
                ],
                'safe': [
                    "The safe needs a combination. Look for numbers written somewhere.",
                    "Check any notes or papers for numbers."
                ]
            },
            'room2': {
                'general': [
                    "Bookshelves often hide secrets. Check between books.",
                    "The desk might have important documents or clues."
                ],
                'bookshelf': [
                    "Try examining the bookshelf closely.",
                    "Some books might be out of place or special."
                ],
                'color_puzzle': [
                    "The color puzzle needs a specific sequence.",
                    "Look for clues about colors. A journal might help."
                ]
            },
            'room3': {
                'general': [
                    "Kitchens often have drawers and cabinets to check.",
                    "The refrigerator might hide something unexpected."
                ],
                'drawers': [
                    "Try opening all the kitchen drawers.",
                    "Kitchen utensils can sometimes hide keys or clues."
                ]
            },
            'room4': {
                'general': [
                    "Bedrooms have many hiding spots - under the bed, in closets.",
                    "Check the nightstand and any dressers."
                ],
                'bed': [
                    "Look under the bed or between the pillows.",
                    "Mattresses sometimes hide things underneath."
                ]
            },
            'room5': {
                'general': [
                    "Basements are dark. You might need a light source.",
                    "Boxes and crates often contain important items."
                ],
                'dark': [
                    "It's too dark to see clearly. Find a flashlight.",
                    "Combine a flashlight with batteries if you have them."
                ]
            },
            'combine': [
                "Some items can be combined. Select two items and click 'Combine'.",
                "Check the item descriptions - they might hint at combinations.",
                "Notes can often be combined if they're pieces of the same document."
            ],
            'inventory': [
                "Press 'I' to open your inventory.",
                "Examine items closely - they might have hidden details."
            ]
        }
    
    def use_hint(self, current_room, situation='general'):
        """
        Request a hint.
        
        Args:
            current_room: The current room name
            situation: The situation for context-aware hints
            
        Returns:
            True if hint was given, False if on cooldown or no hints left
        """
        if self.hints_remaining <= 0:
            return False
        
        if self.cooldown_timer > 0:
            return False
        
        hints = self._get_applicable_hints(current_room, situation)
        
        if hints:
            self.current_hint = hints[self.hint_position % len(hints)]
            self.hint_position += 1
            self.is_showing_hint = True
            self.hints_remaining -= 1
            self.cooldown_timer = HINT_COOLDOWN
            return True
        
        return False
    
    def _get_applicable_hints(self, current_room, situation):
        """Get hints applicable to the current situation."""
        all_hints = []
        
        if current_room in self.hints_database:
            room_hints = self.hints_database[current_room]
            if situation in room_hints:
                all_hints.extend(room_hints[situation])
            if 'general' in room_hints:
                all_hints.extend(room_hints['general'])
        
        if 'inventory' in self.hints_database:
            all_hints.extend(self.hints_database['inventory'])
        
        if 'combine' in self.hints_database:
            all_hints.extend(self.hints_database['combine'])
        
        return all_hints
    
    def handle_event(self, event):
        """Handle hint-related events."""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_h:
                self._request_hint()
        
        if self.is_showing_hint:
            if event.type == pygame.MOUSEBUTTONDOWN or event.type == pygame.KEYDOWN:
                self.is_showing_hint = False
    
    def _request_hint(self, situation='general'):
        """Internal method to request a hint."""
        self.use_hint(self.current_room, situation)
    
    def set_current_room(self, room_id):
        """Set the current room for context-aware hints."""
        self.current_room = room_id
    
    def update(self):
        """Update cooldown timer."""
        if self.cooldown_timer > 0:
            self.cooldown_timer -= 1 / 60  # Assume 60 FPS
    
    def render(self):
        """Render the hint system UI."""
        self._render_hint_button()
        self._render_hints_count()
        
        if self.is_showing_hint:
            self._render_hint_popup()
        
        if self.cooldown_timer > 0:
            self._render_cooldown()
    
    def _render_hint_button(self):
        """Render the hint button with enhanced visuals."""
        button_rect = pygame.Rect(20, 20, 50, 50)
        
        is_active = self.hints_remaining > 0 and self.cooldown_timer <= 0
        
        if is_active:
            draw_shadow(self.screen, button_rect, offset=(3, 3), alpha=100)
            
            lighter = (80, 160, 80)
            darker = (50, 120, 50)
            draw_gradient_rect(self.screen, button_rect, lighter, darker, vertical=True)
            
            draw_glow_effect(self.screen, button_rect, GREEN, intensity=25)
            pygame.draw.rect(self.screen, (150, 255, 150), button_rect, 2, border_radius=12)
        else:
            lighter = (90, 90, 90)
            darker = (60, 60, 60)
            draw_gradient_rect(self.screen, button_rect, lighter, darker, vertical=True)
            pygame.draw.rect(self.screen, (120, 120, 120), button_rect, 2, border_radius=12)
        
        text_color = WHITE if is_active else (150, 150, 150)
        hint_text = self.fonts['large'].render("?", True, text_color)
        hint_rect = hint_text.get_rect(center=button_rect.center)
        
        shadow_text = self.fonts['large'].render("?", True, (0, 0, 0, 100))
        shadow_rect = shadow_text.get_rect(center=(button_rect.centerx + 1, button_rect.centery + 1))
        self.screen.blit(shadow_text, shadow_rect)
        
        self.screen.blit(hint_text, hint_rect)
        
        key_hint = self.fonts['tiny'].render("H", True, (150, 150, 150))
        key_rect = key_hint.get_rect(centerx=button_rect.centerx, y=button_rect.bottom + 5)
        self.screen.blit(key_hint, key_rect)
    
    def _render_hints_count(self):
        """Render the remaining hints count with enhanced visuals."""
        if self.hints_remaining > 1:
            count_color = GREEN
        elif self.hints_remaining == 1:
            count_color = YELLOW
        else:
            count_color = RED
        
        count_text = f"Hints: {self.hints_remaining}/{MAX_HINTS}"
        
        text_surface = self.fonts['small'].render(count_text, True, count_color)
        shadow_surface = self.fonts['small'].render(count_text, True, (0, 0, 0, 100))
        
        text_rect = text_surface.get_rect(topleft=(80, 35))
        shadow_rect = shadow_surface.get_rect(topleft=(81, 36))
        
        self.screen.blit(shadow_surface, shadow_rect)
        self.screen.blit(text_surface, text_rect)
    
    def _render_hint_popup(self):
        """Render the hint popup with enhanced visuals."""
        popup_width = 520
        popup_height = 200
        popup_x = (SCREEN_WIDTH - popup_width) // 2
        popup_y = (SCREEN_HEIGHT - popup_height) // 2
        
        popup_rect = pygame.Rect(popup_x, popup_y, popup_width, popup_height)
        
        draw_shadow(self.screen, popup_rect, offset=(8, 8), alpha=120)
        
        draw_glow_effect(self.screen, popup_rect, (255, 215, 0), intensity=40)
        
        panel_lighter = (70, 70, 100)
        panel_darker = (40, 40, 70)
        draw_gradient_rect(self.screen, popup_rect, panel_lighter, panel_darker, vertical=True)
        
        pygame.draw.rect(self.screen, (255, 215, 0), popup_rect, 3, border_radius=15)
        
        draw_text_with_shadow(self.screen, "HINT", self.fonts['medium'],
                               (SCREEN_WIDTH // 2, popup_y + 30), (255, 215, 0))
        
        separator_rect = pygame.Rect(popup_x + 30, popup_y + 55, popup_width - 60, 2)
        pygame.draw.rect(self.screen, (150, 150, 180), separator_rect)
        
        max_width = popup_width - 60
        words = self.current_hint.split()
        lines = []
        current_line = []
        
        for word in words:
            test_line = ' '.join(current_line + [word])
            test_surface = self.fonts['small'].render(test_line, True, WHITE)
            if test_surface.get_width() <= max_width:
                current_line.append(word)
            else:
                lines.append(' '.join(current_line))
                current_line = [word]
        
        if current_line:
            lines.append(' '.join(current_line))
        
        y_offset = popup_y + 85
        for line in lines:
            draw_text_with_shadow(self.screen, line, self.fonts['small'],
                                   (SCREEN_WIDTH // 2, y_offset), WHITE)
            y_offset += 35
        
        close_hint = "Click or press any key to close"
        hint_surface = self.fonts['tiny'].render(close_hint, True, (180, 180, 200))
        hint_rect = hint_surface.get_rect(centerx=SCREEN_WIDTH // 2, y=popup_y + popup_height - 25)
        self.screen.blit(hint_surface, hint_rect)
    
    def _render_cooldown(self):
        """Render the cooldown indicator with enhanced visuals."""
        cooldown_seconds = int(self.cooldown_timer)
        cooldown_text = f"Cooldown: {cooldown_seconds}s"
        
        cooldown_rect = pygame.Rect(80, 55, 140, 25)
        
        cooldown_lighter = (120, 80, 80)
        cooldown_darker = (80, 50, 50)
        draw_gradient_rect(self.screen, cooldown_rect, cooldown_lighter, cooldown_darker, vertical=True)
        pygame.draw.rect(self.screen, (180, 120, 120), cooldown_rect, 2, border_radius=5)
        
        progress = cooldown_seconds / HINT_COOLDOWN
        progress_width = int(136 * (1 - progress))
        if progress_width > 0:
            progress_rect = pygame.Rect(82, 57, progress_width, 21)
            pygame.draw.rect(self.screen, (200, 100, 100), progress_rect, border_radius=3)
        
        text_surface = self.fonts['tiny'].render(cooldown_text, True, (255, 200, 200))
        text_rect = text_surface.get_rect(center=cooldown_rect.center)
        self.screen.blit(text_surface, text_rect)
