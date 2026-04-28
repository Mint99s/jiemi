#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Inventory System
Manages items, inventory display, and item combination.
"""

import pygame
from config import (
    SCREEN_WIDTH, SCREEN_HEIGHT, WHITE, GRAY, DARK_GRAY, 
    INVENTORY_SIZE, INVENTORY_SLOT_SIZE, INVENTORY_MARGIN,
    ITEMS, COMBINATIONS, BUTTON_COLOR, BUTTON_HOVER
)

class Inventory:
    """Inventory system for managing and displaying items."""
    
    def __init__(self, screen, fonts):
        """
        Initialize the inventory system.
        
        Args:
            screen: Pygame screen surface
            fonts: Dictionary of fonts
        """
        self.screen = screen
        self.fonts = fonts
        self.items = []
        self.selected_item = None
        self.second_selected = None
        self.is_open = False
        self.show_description = False
        self.current_description = ""
        
        self._calculate_slot_positions()
    
    def _calculate_slot_positions(self):
        """Calculate positions for inventory slots."""
        self.slot_positions = []
        
        cols = 6
        start_x = (SCREEN_WIDTH - (cols * (INVENTORY_SLOT_SIZE + INVENTORY_MARGIN))) // 2
        start_y = 200
        
        for i in range(INVENTORY_SIZE):
            row = i // cols
            col = i % cols
            x = start_x + col * (INVENTORY_SLOT_SIZE + INVENTORY_MARGIN)
            y = start_y + row * (INVENTORY_SLOT_SIZE + INVENTORY_MARGIN)
            self.slot_positions.append((x, y))
        
        self.hud_slots = []
        hud_start_x = SCREEN_WIDTH - (5 * (INVENTORY_SLOT_SIZE + 10)) - 20
        for i in range(5):
            x = hud_start_x + i * (INVENTORY_SLOT_SIZE + 10)
            y = 20
            self.hud_slots.append((x, y))
    
    def add_item(self, item_id):
        """
        Add an item to the inventory.
        
        Args:
            item_id: ID of the item to add
            
        Returns:
            True if item was added, False if inventory is full
        """
        if item_id in self.items:
            return False
        
        if len(self.items) >= INVENTORY_SIZE:
            return False
        
        if item_id in ITEMS:
            self.items.append(item_id)
            return True
        return False
    
    def remove_item(self, item_id):
        """
        Remove an item from the inventory.
        
        Args:
            item_id: ID of the item to remove
            
        Returns:
            True if item was removed, False otherwise
        """
        if item_id in self.items:
            self.items.remove(item_id)
            if self.selected_item == item_id:
                self.selected_item = None
            if self.second_selected == item_id:
                self.second_selected = None
            return True
        return False
    
    def has_item(self, item_id):
        """
        Check if inventory contains an item.
        
        Args:
            item_id: ID of the item to check
            
        Returns:
            True if item is in inventory, False otherwise
        """
        return item_id in self.items
    
    def combine_items(self, item1, item2):
        """
        Try to combine two items.
        
        Args:
            item1: First item ID
            item2: Second item ID
            
        Returns:
            Result item ID if combination successful, None otherwise
        """
        combination_key = tuple(sorted([item1, item2]))
        
        for combo, result in COMBINATIONS.items():
            if set(combo) == set([item1, item2]):
                if len(combo) == 2:
                    self.remove_item(item1)
                    self.remove_item(item2)
                    self.add_item(result)
                    return result
                elif len(combo) == 3:
                    third_item = [i for i in combo if i not in [item1, item2]][0]
                    if self.has_item(third_item):
                        self.remove_item(item1)
                        self.remove_item(item2)
                        self.remove_item(third_item)
                        self.add_item(result)
                        return result
        
        return None
    
    def handle_event(self, event):
        """Handle inventory events."""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_i:
                self.is_open = not self.is_open
                if not self.is_open:
                    self.selected_item = None
                    self.second_selected = None
                    self.show_description = False
        
        if self.is_open:
            self._handle_full_inventory_events(event)
        else:
            self._handle_hud_events(event)
    
    def _handle_full_inventory_events(self, event):
        """Handle events for the full inventory view."""
        if event.type == pygame.MOUSEBUTTONDOWN:
            for i, (x, y) in enumerate(self.slot_positions):
                slot_rect = pygame.Rect(x, y, INVENTORY_SLOT_SIZE, INVENTORY_SLOT_SIZE)
                
                if slot_rect.collidepoint(event.pos):
                    if i < len(self.items):
                        item_id = self.items[i]
                        
                        if event.button == 3:
                            self._show_item_description(item_id)
                        else:
                            self._select_item(item_id)
                    break
            
            close_rect = pygame.Rect(SCREEN_WIDTH // 2 - 50, SCREEN_HEIGHT - 150, 100, 50)
            if close_rect.collidepoint(event.pos):
                self.is_open = False
                self.selected_item = None
                self.second_selected = None
            
            if self.selected_item and self.second_selected:
                combine_rect = pygame.Rect(SCREEN_WIDTH // 2 - 175, SCREEN_HEIGHT - 150, 140, 50)
                if combine_rect.collidepoint(event.pos):
                    self.combine_items(self.selected_item, self.second_selected)
                    self.selected_item = None
                    self.second_selected = None
    
    def _handle_hud_events(self, event):
        """Handle events for the HUD inventory display."""
        if event.type == pygame.MOUSEBUTTONDOWN:
            for i, (x, y) in enumerate(self.hud_slots):
                slot_rect = pygame.Rect(x, y, INVENTORY_SLOT_SIZE, INVENTORY_SLOT_SIZE)
                
                if slot_rect.collidepoint(event.pos):
                    if i < len(self.items):
                        self.is_open = True
                    break
    
    def _select_item(self, item_id):
        """Select an item for combination."""
        if self.selected_item is None:
            self.selected_item = item_id
        elif self.selected_item == item_id:
            self.selected_item = None
        elif self.second_selected is None:
            self.second_selected = item_id
        else:
            self.selected_item = item_id
            self.second_selected = None
    
    def _show_item_description(self, item_id):
        """Show the description of an item."""
        if item_id in ITEMS:
            self.current_description = f"{ITEMS[item_id]['name']}\n\n{ITEMS[item_id]['description']}"
            self.show_description = True
    
    def has_all_necessary_items(self):
        """Check if player has all items needed for true ending."""
        required_items = ['complete_note', 'complete_map', 'journal_page', 'symbol_card']
        return all(self.has_item(item) for item in required_items)
    
    def update(self):
        """Update inventory state."""
        pass
    
    def render(self):
        """Render the inventory HUD."""
        for i, (x, y) in enumerate(self.hud_slots):
            slot_rect = pygame.Rect(x, y, INVENTORY_SLOT_SIZE, INVENTORY_SLOT_SIZE)
            pygame.draw.rect(self.screen, DARK_GRAY, slot_rect, border_radius=5)
            pygame.draw.rect(self.screen, GRAY, slot_rect, 2, border_radius=5)
            
            if i < len(self.items):
                self._render_item_icon(x, y, self.items[i])
        
        bag_icon = self.fonts['medium'].render("I", True, WHITE)
        bag_rect = bag_icon.get_rect(center=(SCREEN_WIDTH - 30, 60))
        pygame.draw.circle(self.screen, BUTTON_COLOR, bag_rect.center, 20)
        pygame.draw.circle(self.screen, WHITE, bag_rect.center, 20, 2)
        self.screen.blit(bag_icon, bag_rect)
    
    def render_full(self):
        """Render the full inventory view."""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        self.screen.blit(overlay, (0, 0))
        
        title = self.fonts['large'].render("INVENTORY", True, (255, 215, 0))
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 100))
        self.screen.blit(title, title_rect)
        
        for i, (x, y) in enumerate(self.slot_positions):
            slot_rect = pygame.Rect(x, y, INVENTORY_SLOT_SIZE, INVENTORY_SLOT_SIZE)
            
            is_selected = False
            if i < len(self.items):
                item_id = self.items[i]
                is_selected = (item_id == self.selected_item) or (item_id == self.second_selected)
            
            if is_selected:
                pygame.draw.rect(self.screen, (255, 215, 0), slot_rect, border_radius=5)
                pygame.draw.rect(self.screen, WHITE, slot_rect, 3, border_radius=5)
            else:
                pygame.draw.rect(self.screen, DARK_GRAY, slot_rect, border_radius=5)
                pygame.draw.rect(self.screen, GRAY, slot_rect, 2, border_radius=5)
            
            if i < len(self.items):
                self._render_item_icon(x, y, self.items[i])
        
        if self.selected_item and self.second_selected:
            combine_rect = pygame.Rect(SCREEN_WIDTH // 2 - 175, SCREEN_HEIGHT - 150, 140, 50)
            pygame.draw.rect(self.screen, (100, 200, 100), combine_rect, border_radius=10)
            pygame.draw.rect(self.screen, WHITE, combine_rect, 2, border_radius=10)
            combine_text = self.fonts['medium'].render("Combine", True, WHITE)
            combine_rect = combine_text.get_rect(center=(SCREEN_WIDTH // 2 - 105, SCREEN_HEIGHT - 125))
            self.screen.blit(combine_text, combine_rect)
        
        close_rect = pygame.Rect(SCREEN_WIDTH // 2 - 50, SCREEN_HEIGHT - 150, 100, 50)
        pygame.draw.rect(self.screen, BUTTON_COLOR, close_rect, border_radius=10)
        pygame.draw.rect(self.screen, WHITE, close_rect, 2, border_radius=10)
        close_text = self.fonts['medium'].render("Close", True, WHITE)
        close_rect = close_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 125))
        self.screen.blit(close_text, close_rect)
        
        hint = self.fonts['small'].render("Left-click to select, Right-click for info", True, GRAY)
        hint_rect = hint.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 80))
        self.screen.blit(hint, hint_rect)
        
        if self.show_description:
            self._render_description()
    
    def _render_item_icon(self, x, y, item_id):
        """Render an item icon in a slot."""
        colors = {
            'key': (200, 180, 100),
            'note': (240, 230, 200),
            'flashlight': (100, 150, 200),
            'batteries': (150, 150, 150),
            'crowbar': (100, 100, 100),
            'rope': (180, 140, 100),
            'hook': (150, 150, 150),
            'grappling': (100, 100, 150),
            'magnifier': (150, 200, 255),
            'map': (220, 200, 180),
            'journal': (180, 150, 120),
            'symbol': (200, 200, 200),
            'complete': (255, 215, 0),
            'working': (100, 200, 255)
        }
        
        base_color = (150, 150, 150)
        for key, color in colors.items():
            if key in item_id:
                base_color = color
                break
        
        icon_size = INVENTORY_SLOT_SIZE - 10
        icon_x = x + 5
        icon_y = y + 5
        
        pygame.draw.rect(self.screen, base_color, (icon_x, icon_y, icon_size, icon_size), border_radius=5)
        
        item_name = ITEMS[item_id]['name'] if item_id in ITEMS else item_id
        initial = item_name[0] if item_name else '?'
        initial_surface = self.fonts['large'].render(initial, True, (50, 50, 50))
        initial_rect = initial_surface.get_rect(center=(x + INVENTORY_SLOT_SIZE // 2, y + INVENTORY_SLOT_SIZE // 2))
        self.screen.blit(initial_surface, initial_rect)
    
    def _render_description(self):
        """Render the item description popup."""
        popup_width = 400
        popup_height = 200
        popup_x = (SCREEN_WIDTH - popup_width) // 2
        popup_y = (SCREEN_HEIGHT - popup_height) // 2
        
        popup_rect = pygame.Rect(popup_x, popup_y, popup_width, popup_height)
        pygame.draw.rect(self.screen, (40, 40, 60), popup_rect, border_radius=15)
        pygame.draw.rect(self.screen, (255, 215, 0), popup_rect, 3, border_radius=15)
        
        lines = self.current_description.split('\n')
        y_offset = popup_y + 30
        for line in lines:
            if line:
                text_surface = self.fonts['small'].render(line, True, WHITE)
                text_rect = text_surface.get_rect(center=(SCREEN_WIDTH // 2, y_offset))
                self.screen.blit(text_surface, text_rect)
            y_offset += 35
        
        close_hint = self.fonts['tiny'].render("Click anywhere to close", True, GRAY)
        close_rect = close_hint.get_rect(center=(SCREEN_WIDTH // 2, popup_y + popup_height - 25))
        self.screen.blit(close_hint, close_rect)
