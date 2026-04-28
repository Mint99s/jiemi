#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Escape Room Game - Main Entry Point
A complete escape room puzzle game with multiple rooms,
inventory system, puzzles, and multiple endings.
"""

import pygame
import sys
from config import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, TITLE
from game_state import GameState, GameStateManager
from ui.main_menu import MainMenu
from ui.intro_scene import IntroScene
from rooms.room_manager import RoomManager
from ui.inventory import Inventory
from ui.hint_system import HintSystem
from ui.countdown_timer import CountdownTimer
from puzzles.puzzle_manager import PuzzleManager

class EscapeRoomGame:
    """Main game class that manages the entire game loop."""
    
    def __init__(self):
        """Initialize the game."""
        pygame.init()
        pygame.mixer.init()
        
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.fonts = self._load_fonts()
        
        self.state_manager = GameStateManager()
        self.room_manager = RoomManager(self.screen, self.fonts)
        self.inventory = Inventory(self.screen, self.fonts)
        self.hint_system = HintSystem(self.screen, self.fonts)
        self.timer = CountdownTimer(self.screen, self.fonts, 600)  # 10 minutes
        self.puzzle_manager = PuzzleManager(self.screen, self.fonts)
        
        self.main_menu = MainMenu(self.screen, self.fonts, self.state_manager)
        self.intro_scene = IntroScene(self.screen, self.fonts, self.state_manager)
        
        self._setup_state_transitions()
    
    def _load_fonts(self):
        """Load game fonts."""
        fonts = {
            'title': pygame.font.Font(None, 72),
            'large': pygame.font.Font(None, 48),
            'medium': pygame.font.Font(None, 36),
            'small': pygame.font.Font(None, 24),
            'tiny': pygame.font.Font(None, 18)
        }
        return fonts
    
    def _setup_state_transitions(self):
        """Setup state transitions between game states."""
        pass
    
    def handle_events(self):
        """Handle game events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            current_state = self.state_manager.get_current_state()
            
            if current_state == GameState.MAIN_MENU:
                self.main_menu.handle_event(event)
            elif current_state == GameState.INTRO:
                self.intro_scene.handle_event(event)
            elif current_state in [GameState.ROOM_1, GameState.ROOM_2, GameState.ROOM_3, 
                                   GameState.ROOM_4, GameState.ROOM_5]:
                self.inventory.handle_event(event)
                self.hint_system.handle_event(event)
                
                if not self.inventory.is_open:
                    result = self.room_manager.handle_event(event, self.inventory, self.puzzle_manager)
                    if result:
                        self.state_manager.set_state(result)
            elif current_state == GameState.PUZZLE:
                self.puzzle_manager.handle_event(event)
            elif current_state == GameState.INVENTORY:
                self.inventory.handle_event(event)
            elif current_state in [GameState.GOOD_ENDING, GameState.BAD_ENDING, GameState.TRUE_ENDING]:
                if event.type == pygame.MOUSEBUTTONDOWN or event.type == pygame.KEYDOWN:
                    self.state_manager.set_state(GameState.MAIN_MENU)
        
        return True
    
    def update(self):
        """Update game state."""
        current_state = self.state_manager.get_current_state()
        
        if current_state == GameState.MAIN_MENU:
            self.main_menu.update()
        elif current_state == GameState.INTRO:
            self.intro_scene.update()
        elif current_state in [GameState.ROOM_1, GameState.ROOM_2, GameState.ROOM_3, 
                               GameState.ROOM_4, GameState.ROOM_5]:
            self.room_manager.set_current_room(current_state)
            room_id = self.room_manager.get_current_room_id()
            self.hint_system.set_current_room(room_id)
            self.room_manager.update(self.inventory, self.hint_system)
            self.hint_system.update()
            self.timer.update()
            
            if self.timer.time_up():
                self.state_manager.set_state(GameState.BAD_ENDING)
        elif current_state == GameState.PUZZLE:
            self.puzzle_manager.update()
        elif current_state == GameState.INVENTORY:
            self.inventory.update()
        
        self._check_ending_conditions()
    
    def _check_ending_conditions(self):
        """Check if ending conditions are met."""
        current_state = self.state_manager.get_current_state()
        
        if self.room_manager.is_game_complete():
            has_all_clues = self.inventory.has_all_necessary_items()
            if has_all_clues:
                self.state_manager.set_state(GameState.TRUE_ENDING)
            else:
                self.state_manager.set_state(GameState.GOOD_ENDING)
    
    def render(self):
        """Render the game screen."""
        self.screen.fill((30, 30, 50))
        
        current_state = self.state_manager.get_current_state()
        
        if current_state == GameState.MAIN_MENU:
            self.main_menu.render()
        elif current_state == GameState.INTRO:
            self.intro_scene.render()
        elif current_state in [GameState.ROOM_1, GameState.ROOM_2, GameState.ROOM_3, 
                               GameState.ROOM_4, GameState.ROOM_5]:
            self.room_manager.render()
            self.hint_system.render()
            self.timer.render()
            
            if self.inventory.is_open:
                self.inventory.render_full()
            else:
                self.inventory.render()
        elif current_state == GameState.PUZZLE:
            self.room_manager.render()
            self.puzzle_manager.render()
        elif current_state == GameState.INVENTORY:
            self.room_manager.render()
            self.inventory.render_full()
        elif current_state == GameState.GOOD_ENDING:
            self._render_ending("Good Ending", "You escaped! But something feels missing...", (100, 200, 100))
        elif current_state == GameState.BAD_ENDING:
            self._render_ending("Bad Ending", "Time's up! You were trapped forever...", (200, 100, 100))
        elif current_state == GameState.TRUE_ENDING:
            self._render_ending("True Ending", "You uncovered all secrets and escaped! The truth is revealed.", (100, 100, 200))
        
        pygame.display.flip()
    
    def _render_ending(self, title, message, color):
        """Render an ending screen."""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        self.screen.blit(overlay, (0, 0))
        
        title_text = self.fonts['title'].render(title, True, color)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        self.screen.blit(title_text, title_rect)
        
        message_text = self.fonts['medium'].render(message, True, (255, 255, 255))
        message_rect = message_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(message_text, message_rect)
        
        instruction_text = self.fonts['small'].render("Click or press any key to return to menu", True, (200, 200, 200))
        instruction_rect = instruction_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT * 2 // 3))
        self.screen.blit(instruction_text, instruction_rect)
    
    def run(self):
        """Main game loop."""
        running = True
        
        while running:
            running = self.handle_events()
            self.update()
            self.render()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = EscapeRoomGame()
    game.run()
