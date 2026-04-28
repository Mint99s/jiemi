#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Puzzle Manager
Handles all puzzle types: number, color, pattern, and key puzzles.
"""

import pygame
from config import (
    SCREEN_WIDTH, SCREEN_HEIGHT, WHITE, GRAY, DARK_GRAY, 
    RED, GREEN, BLUE, YELLOW, PURPLE, ORANGE,
    BUTTON_COLOR, BUTTON_HOVER, PUZZLES
)

class NumberPuzzle:
    """Number combination puzzle (safe code, door code)."""
    
    def __init__(self, screen, fonts, solution, description, on_success=None):
        """
        Initialize the number puzzle.
        
        Args:
            screen: Pygame screen surface
            fonts: Dictionary of fonts
            solution: The correct number string
            description: Description of the puzzle
            on_success: Callback function when puzzle is solved
        """
        self.screen = screen
        self.fonts = fonts
        self.solution = solution
        self.description = description
        self.on_success = on_success
        
        self.current_input = ""
        self.max_length = len(solution)
        self.solved = False
        self.show_error = False
        self.error_timer = 0
    
    def handle_event(self, event):
        """Handle puzzle events."""
        if self.solved:
            return
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                return True
            elif event.key == pygame.K_RETURN:
                self._check_solution()
            elif event.key == pygame.K_BACKSPACE:
                self.current_input = self.current_input[:-1]
            elif event.unicode.isdigit():
                if len(self.current_input) < self.max_length:
                    self.current_input += event.unicode
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            button_layout = [
                ('1', 300, 350), ('2', 380, 350), ('3', 460, 350),
                ('4', 300, 420), ('5', 380, 420), ('6', 460, 420),
                ('7', 300, 490), ('8', 380, 490), ('9', 460, 490),
                ('C', 300, 560), ('0', 380, 560), ('OK', 460, 560)
            ]
            
            for text, x, y in button_layout:
                button_rect = pygame.Rect(x, y, 60, 50)
                if button_rect.collidepoint(event.pos):
                    if text == 'C':
                        self.current_input = ""
                    elif text == 'OK':
                        self._check_solution()
                    elif len(self.current_input) < self.max_length:
                        self.current_input += text
            
            close_rect = pygame.Rect(SCREEN_WIDTH // 2 + 100, 200, 80, 40)
            if close_rect.collidepoint(event.pos):
                return True
        
        return False
    
    def _check_solution(self):
        """Check if the input matches the solution."""
        if self.current_input == self.solution:
            self.solved = True
            if self.on_success:
                self.on_success()
        else:
            self.show_error = True
            self.error_timer = 90
    
    def update(self):
        """Update puzzle state."""
        if self.error_timer > 0:
            self.error_timer -= 1
            if self.error_timer <= 0:
                self.show_error = False
                self.current_input = ""
    
    def render(self):
        """Render the number puzzle."""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        self.screen.blit(overlay, (0, 0))
        
        popup_rect = pygame.Rect(SCREEN_WIDTH // 2 - 300, 150, 600, 500)
        pygame.draw.rect(self.screen, (40, 40, 60), popup_rect, border_radius=15)
        pygame.draw.rect(self.screen, (255, 215, 0), popup_rect, 3, border_radius=15)
        
        title = self.fonts['medium'].render("ENTER CODE", True, (255, 215, 0))
        title_rect = title.get_rect(centerx=SCREEN_WIDTH // 2, y=180)
        self.screen.blit(title, title_rect)
        
        desc = self.fonts['small'].render(self.description, True, (180, 180, 180))
        desc_rect = desc.get_rect(centerx=SCREEN_WIDTH // 2, y=220)
        self.screen.blit(desc, desc_rect)
        
        display_rect = pygame.Rect(SCREEN_WIDTH // 2 - 150, 260, 300, 60)
        pygame.draw.rect(self.screen, DARK_GRAY, display_rect, border_radius=5)
        pygame.draw.rect(self.screen, GRAY, display_rect, 2, border_radius=5)
        
        display_text = ""
        for i in range(self.max_length):
            if i < len(self.current_input):
                display_text += self.current_input[i] + " "
            else:
                display_text += "_ "
        
        if self.show_error:
            text_color = RED
        else:
            text_color = WHITE
        
        text_surface = self.fonts['large'].render(display_text.strip(), True, text_color)
        text_rect = text_surface.get_rect(center=display_rect.center)
        self.screen.blit(text_surface, text_rect)
        
        button_layout = [
            ('1', 300, 350), ('2', 380, 350), ('3', 460, 350),
            ('4', 300, 420), ('5', 380, 420), ('6', 460, 420),
            ('7', 300, 490), ('8', 380, 490), ('9', 460, 490),
            ('C', 300, 560), ('0', 380, 560), ('OK', 460, 560)
        ]
        
        for text, x, y in button_layout:
            button_rect = pygame.Rect(x, y, 60, 50)
            pygame.draw.rect(self.screen, BUTTON_COLOR, button_rect, border_radius=5)
            pygame.draw.rect(self.screen, GRAY, button_rect, 2, border_radius=5)
            
            btn_text = self.fonts['medium'].render(text, True, WHITE)
            btn_rect = btn_text.get_rect(center=button_rect.center)
            self.screen.blit(btn_text, btn_rect)
        
        close_rect = pygame.Rect(SCREEN_WIDTH // 2 + 100, 200, 80, 40)
        pygame.draw.rect(self.screen, (150, 80, 80), close_rect, border_radius=5)
        pygame.draw.rect(self.screen, GRAY, close_rect, 2, border_radius=5)
        close_text = self.fonts['small'].render("Close", True, WHITE)
        close_text_rect = close_text.get_rect(center=close_rect.center)
        self.screen.blit(close_text, close_text_rect)
        
        if self.solved:
            success = self.fonts['large'].render("CORRECT!", True, GREEN)
            success_rect = success.get_rect(centerx=SCREEN_WIDTH // 2, y=popup_rect.centery)
            self.screen.blit(success, success_rect)

class ColorPuzzle:
    """Color sequence puzzle."""
    
    def __init__(self, screen, fonts, solution, description, on_success=None):
        """
        Initialize the color puzzle.
        
        Args:
            screen: Pygame screen surface
            fonts: Dictionary of fonts
            solution: List of color names in correct order
            description: Description of the puzzle
            on_success: Callback function when puzzle is solved
        """
        self.screen = screen
        self.fonts = fonts
        self.solution = solution
        self.description = description
        self.on_success = on_success
        
        self.color_map = {
            'red': RED,
            'blue': BLUE,
            'green': GREEN,
            'yellow': YELLOW,
            'purple': PURPLE,
            'orange': ORANGE
        }
        
        self.available_colors = ['red', 'blue', 'green', 'yellow']
        self.player_sequence = []
        self.solved = False
        self.show_error = False
        self.error_timer = 0
    
    def handle_event(self, event):
        """Handle puzzle events."""
        if self.solved:
            return
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                return True
            elif event.key == pygame.K_r:
                self.player_sequence = []
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            start_x = SCREEN_WIDTH // 2 - 200
            y = 350
            spacing = 120
            
            for i, color_name in enumerate(self.available_colors):
                x = start_x + i * spacing
                button_rect = pygame.Rect(x, y, 100, 100)
                
                if button_rect.collidepoint(event.pos):
                    if len(self.player_sequence) < len(self.solution):
                        self.player_sequence.append(color_name)
                        
                        if len(self.player_sequence) == len(self.solution):
                            self._check_solution()
                    break
            
            reset_rect = pygame.Rect(SCREEN_WIDTH // 2 - 60, 500, 120, 50)
            if reset_rect.collidepoint(event.pos):
                self.player_sequence = []
            
            close_rect = pygame.Rect(SCREEN_WIDTH // 2 + 150, 180, 80, 40)
            if close_rect.collidepoint(event.pos):
                return True
        
        return False
    
    def _check_solution(self):
        """Check if the player's sequence matches the solution."""
        if self.player_sequence == self.solution:
            self.solved = True
            if self.on_success:
                self.on_success()
        else:
            self.show_error = True
            self.error_timer = 90
    
    def update(self):
        """Update puzzle state."""
        if self.error_timer > 0:
            self.error_timer -= 1
            if self.error_timer <= 0:
                self.show_error = False
                self.player_sequence = []
    
    def render(self):
        """Render the color puzzle."""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        self.screen.blit(overlay, (0, 0))
        
        popup_rect = pygame.Rect(SCREEN_WIDTH // 2 - 350, 150, 700, 450)
        pygame.draw.rect(self.screen, (40, 40, 60), popup_rect, border_radius=15)
        pygame.draw.rect(self.screen, (255, 215, 0), popup_rect, 3, border_radius=15)
        
        title = self.fonts['medium'].render("COLOR SEQUENCE", True, (255, 215, 0))
        title_rect = title.get_rect(centerx=SCREEN_WIDTH // 2, y=180)
        self.screen.blit(title, title_rect)
        
        desc = self.fonts['small'].render(self.description, True, (180, 180, 180))
        desc_rect = desc.get_rect(centerx=SCREEN_WIDTH // 2, y=220)
        self.screen.blit(desc, desc_rect)
        
        seq_start_x = SCREEN_WIDTH // 2 - 180
        seq_y = 280
        seq_spacing = 70
        
        for i in range(len(self.solution)):
            slot_rect = pygame.Rect(seq_start_x + i * seq_spacing, seq_y, 60, 60)
            pygame.draw.rect(self.screen, DARK_GRAY, slot_rect, border_radius=10)
            pygame.draw.rect(self.screen, GRAY, slot_rect, 2, border_radius=10)
            
            if i < len(self.player_sequence):
                color = self.color_map[self.player_sequence[i]]
                pygame.draw.rect(self.screen, color, slot_rect.inflate(-10, -10), border_radius=5)
        
        start_x = SCREEN_WIDTH // 2 - 200
        y = 350
        spacing = 120
        
        for i, color_name in enumerate(self.available_colors):
            x = start_x + i * spacing
            button_rect = pygame.Rect(x, y, 100, 100)
            color = self.color_map[color_name]
            
            pygame.draw.rect(self.screen, color, button_rect, border_radius=10)
            pygame.draw.rect(self.screen, WHITE, button_rect, 3, border_radius=10)
            
            name_text = self.fonts['small'].render(color_name.upper(), True, WHITE)
            name_rect = name_text.get_rect(center=button_rect.center)
            self.screen.blit(name_text, name_rect)
        
        reset_rect = pygame.Rect(SCREEN_WIDTH // 2 - 60, 500, 120, 50)
        pygame.draw.rect(self.screen, (150, 100, 100), reset_rect, border_radius=5)
        pygame.draw.rect(self.screen, GRAY, reset_rect, 2, border_radius=5)
        reset_text = self.fonts['small'].render("Reset", True, WHITE)
        reset_text_rect = reset_text.get_rect(center=reset_rect.center)
        self.screen.blit(reset_text, reset_text_rect)
        
        close_rect = pygame.Rect(SCREEN_WIDTH // 2 + 150, 180, 80, 40)
        pygame.draw.rect(self.screen, (150, 80, 80), close_rect, border_radius=5)
        pygame.draw.rect(self.screen, GRAY, close_rect, 2, border_radius=5)
        close_text = self.fonts['small'].render("Close", True, WHITE)
        close_text_rect = close_text.get_rect(center=close_rect.center)
        self.screen.blit(close_text, close_text_rect)
        
        if self.show_error:
            error = self.fonts['medium'].render("WRONG SEQUENCE - Try again!", True, RED)
            error_rect = error.get_rect(centerx=SCREEN_WIDTH // 2, y=popup_rect.centery)
            self.screen.blit(error, error_rect)
        
        if self.solved:
            success = self.fonts['large'].render("CORRECT!", True, GREEN)
            success_rect = success.get_rect(centerx=SCREEN_WIDTH // 2, y=popup_rect.centery)
            self.screen.blit(success, success_rect)

class PatternPuzzle:
    """Pattern matching puzzle (arrange symbols)."""
    
    def __init__(self, screen, fonts, solution, description, on_success=None):
        """
        Initialize the pattern puzzle.
        
        Args:
            screen: Pygame screen surface
            fonts: Dictionary of fonts
            solution: List of symbol names in correct order
            description: Description of the puzzle
            on_success: Callback function when puzzle is solved
        """
        self.screen = screen
        self.fonts = fonts
        self.solution = solution
        self.description = description
        self.on_success = on_success
        
        self.symbols = {
            'star': '★',
            'circle': '○',
            'triangle': '△',
            'square': '□',
            'diamond': '◇',
            'heart': '♥'
        }
        
        self.available_symbols = ['star', 'circle', 'triangle', 'square']
        self.player_sequence = [None] * len(solution)
        self.selected_symbol = None
        self.solved = False
    
    def handle_event(self, event):
        """Handle puzzle events."""
        if self.solved:
            return
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                return True
            elif event.key == pygame.K_r:
                self.player_sequence = [None] * len(self.solution)
                self.selected_symbol = None
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            start_x = SCREEN_WIDTH // 2 - 150
            y = 300
            spacing = 80
            
            for i, symbol_name in enumerate(self.available_symbols):
                x = start_x + i * spacing
                button_rect = pygame.Rect(x, y, 70, 70)
                
                if button_rect.collidepoint(event.pos):
                    self.selected_symbol = symbol_name
                    break
            
            slot_start_x = SCREEN_WIDTH // 2 - 200
            slot_y = 420
            slot_spacing = 110
            
            for i in range(len(self.solution)):
                x = slot_start_x + i * slot_spacing
                slot_rect = pygame.Rect(x, slot_y, 100, 100)
                
                if slot_rect.collidepoint(event.pos):
                    if self.selected_symbol:
                        self.player_sequence[i] = self.selected_symbol
                        self.selected_symbol = None
                        
                        if None not in self.player_sequence:
                            self._check_solution()
                    break
            
            reset_rect = pygame.Rect(SCREEN_WIDTH // 2 - 60, 560, 120, 50)
            if reset_rect.collidepoint(event.pos):
                self.player_sequence = [None] * len(self.solution)
                self.selected_symbol = None
            
            close_rect = pygame.Rect(SCREEN_WIDTH // 2 + 180, 180, 80, 40)
            if close_rect.collidepoint(event.pos):
                return True
        
        return False
    
    def _check_solution(self):
        """Check if the player's pattern matches the solution."""
        if self.player_sequence == self.solution:
            self.solved = True
            if self.on_success:
                self.on_success()
    
    def update(self):
        """Update puzzle state."""
        pass
    
    def render(self):
        """Render the pattern puzzle."""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        self.screen.blit(overlay, (0, 0))
        
        popup_rect = pygame.Rect(SCREEN_WIDTH // 2 - 350, 150, 700, 500)
        pygame.draw.rect(self.screen, (40, 40, 60), popup_rect, border_radius=15)
        pygame.draw.rect(self.screen, (255, 215, 0), popup_rect, 3, border_radius=15)
        
        title = self.fonts['medium'].render("PATTERN MATCH", True, (255, 215, 0))
        title_rect = title.get_rect(centerx=SCREEN_WIDTH // 2, y=180)
        self.screen.blit(title, title_rect)
        
        desc = self.fonts['small'].render(self.description, True, (180, 180, 180))
        desc_rect = desc.get_rect(centerx=SCREEN_WIDTH // 2, y=220)
        self.screen.blit(desc, desc_rect)
        
        select_label = self.fonts['small'].render("Select a symbol:", True, WHITE)
        select_rect = select_label.get_rect(centerx=SCREEN_WIDTH // 2, y=270)
        self.screen.blit(select_label, select_rect)
        
        start_x = SCREEN_WIDTH // 2 - 150
        y = 300
        spacing = 80
        
        for i, symbol_name in enumerate(self.available_symbols):
            x = start_x + i * spacing
            button_rect = pygame.Rect(x, y, 70, 70)
            
            is_selected = self.selected_symbol == symbol_name
            color = (255, 215, 0) if is_selected else DARK_GRAY
            border_color = WHITE if is_selected else GRAY
            
            pygame.draw.rect(self.screen, color, button_rect, border_radius=5)
            pygame.draw.rect(self.screen, border_color, button_rect, 2, border_radius=5)
            
            symbol_char = self.symbols[symbol_name]
            symbol_text = self.fonts['large'].render(symbol_char, True, WHITE)
            symbol_rect = symbol_text.get_rect(center=button_rect.center)
            self.screen.blit(symbol_text, symbol_rect)
        
        place_label = self.fonts['small'].render("Click slots to place:", True, WHITE)
        place_rect = place_label.get_rect(centerx=SCREEN_WIDTH // 2, y=390)
        self.screen.blit(place_label, place_rect)
        
        slot_start_x = SCREEN_WIDTH // 2 - 200
        slot_y = 420
        slot_spacing = 110
        
        for i in range(len(self.solution)):
            x = slot_start_x + i * slot_spacing
            slot_rect = pygame.Rect(x, slot_y, 100, 100)
            
            pygame.draw.rect(self.screen, DARK_GRAY, slot_rect, border_radius=10)
            pygame.draw.rect(self.screen, GRAY, slot_rect, 2, border_radius=10)
            
            if self.player_sequence[i]:
                symbol_char = self.symbols[self.player_sequence[i]]
                symbol_text = self.fonts['title'].render(symbol_char, True, WHITE)
                symbol_rect = symbol_text.get_rect(center=slot_rect.center)
                self.screen.blit(symbol_text, symbol_rect)
            
            num_text = self.fonts['tiny'].render(str(i + 1), True, (150, 150, 150))
            num_rect = num_text.get_rect(centerx=slot_rect.centerx, y=slot_rect.bottom + 5)
            self.screen.blit(num_text, num_rect)
        
        reset_rect = pygame.Rect(SCREEN_WIDTH // 2 - 60, 560, 120, 50)
        pygame.draw.rect(self.screen, (150, 100, 100), reset_rect, border_radius=5)
        pygame.draw.rect(self.screen, GRAY, reset_rect, 2, border_radius=5)
        reset_text = self.fonts['small'].render("Reset", True, WHITE)
        reset_text_rect = reset_text.get_rect(center=reset_rect.center)
        self.screen.blit(reset_text, reset_text_rect)
        
        close_rect = pygame.Rect(SCREEN_WIDTH // 2 + 180, 180, 80, 40)
        pygame.draw.rect(self.screen, (150, 80, 80), close_rect, border_radius=5)
        pygame.draw.rect(self.screen, GRAY, close_rect, 2, border_radius=5)
        close_text = self.fonts['small'].render("Close", True, WHITE)
        close_text_rect = close_text.get_rect(center=close_rect.center)
        self.screen.blit(close_text, close_text_rect)
        
        if self.solved:
            success = self.fonts['large'].render("CORRECT PATTERN!", True, GREEN)
            success_rect = success.get_rect(centerx=SCREEN_WIDTH // 2, y=popup_rect.centery)
            self.screen.blit(success, success_rect)

class PuzzleManager:
    """Manages all puzzle types and transitions between them."""
    
    def __init__(self, screen, fonts):
        """
        Initialize the puzzle manager.
        
        Args:
            screen: Pygame screen surface
            fonts: Dictionary of fonts
        """
        self.screen = screen
        self.fonts = fonts
        self.current_puzzle = None
        self.puzzle_result = None
        self.solved_puzzles = set()
    
    def start_number_puzzle(self, solution, description, on_success=None):
        """Start a number puzzle."""
        self.current_puzzle = NumberPuzzle(
            self.screen, self.fonts, solution, description, on_success
        )
        self.puzzle_result = None
    
    def start_color_puzzle(self, solution, description, on_success=None):
        """Start a color puzzle."""
        self.current_puzzle = ColorPuzzle(
            self.screen, self.fonts, solution, description, on_success
        )
        self.puzzle_result = None
    
    def start_pattern_puzzle(self, solution, description, on_success=None):
        """Start a pattern puzzle."""
        self.current_puzzle = PatternPuzzle(
            self.screen, self.fonts, solution, description, on_success
        )
        self.puzzle_result = None
    
    def handle_event(self, event):
        """Handle events for the current puzzle."""
        if self.current_puzzle:
            should_close = self.current_puzzle.handle_event(event)
            
            if should_close:
                self.current_puzzle = None
                return True
            
            if self.current_puzzle.solved:
                self.solved_puzzles.add(id(self.current_puzzle))
                self.puzzle_result = "solved"
        
        return False
    
    def update(self):
        """Update the current puzzle."""
        if self.current_puzzle:
            self.current_puzzle.update()
    
    def render(self):
        """Render the current puzzle."""
        if self.current_puzzle:
            self.current_puzzle.render()
    
    def is_puzzle_active(self):
        """Check if a puzzle is currently active."""
        return self.current_puzzle is not None
    
    def close_puzzle(self):
        """Close the current puzzle."""
        self.current_puzzle = None
