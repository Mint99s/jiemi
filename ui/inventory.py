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
    ITEMS, COMBINATIONS, BUTTON_COLOR, BUTTON_HOVER,
    RED, GREEN, BLUE, YELLOW, PURPLE, ORANGE, GOLD
)
from ui.ui_utils import (
    draw_gradient_rect, draw_rounded_rect, draw_glow_effect,
    draw_shadow, draw_text_with_shadow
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
        """Render the inventory HUD with enhanced visuals."""
        for i, (x, y) in enumerate(self.hud_slots):
            slot_rect = pygame.Rect(x, y, INVENTORY_SLOT_SIZE, INVENTORY_SLOT_SIZE)
            
            draw_shadow(self.screen, slot_rect, offset=(3, 3), alpha=80)
            
            lighter = (80, 80, 100)
            darker = (50, 50, 70)
            draw_gradient_rect(self.screen, slot_rect, lighter, darker, vertical=True)
            
            pygame.draw.rect(self.screen, (100, 100, 130), slot_rect, 2, border_radius=8)
            
            if i < len(self.items):
                self._render_item_icon(x, y, self.items[i])
        
        bag_center = (SCREEN_WIDTH - 35, 55)
        bag_radius = 22
        
        glow_surf = pygame.Surface((bag_radius*4, bag_radius*4), pygame.SRCALPHA)
        for i in range(bag_radius):
            alpha = int(50 * (1 - i / bag_radius))
            pygame.draw.circle(glow_surf, (100, 100, 180, alpha), (bag_radius*2, bag_radius*2), bag_radius + i)
        self.screen.blit(glow_surf, (bag_center[0] - bag_radius*2, bag_center[1] - bag_radius*2))
        
        pygame.draw.circle(self.screen, (70, 70, 120), bag_center, bag_radius)
        pygame.draw.circle(self.screen, (255, 215, 0), bag_center, bag_radius, 2)
        
        bag_icon = self.fonts['medium'].render("I", True, WHITE)
        bag_rect = bag_icon.get_rect(center=bag_center)
        self.screen.blit(bag_icon, bag_rect)
        
        count_text = self.fonts['tiny'].render(f"{len(self.items)}/{INVENTORY_SIZE}", True, (200, 200, 200))
        count_rect = count_text.get_rect(centerx=SCREEN_WIDTH - 35, y=85)
        self.screen.blit(count_text, count_rect)
    
    def render_full(self):
        """Render the full inventory view with enhanced visuals."""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 220))
        self.screen.blit(overlay, (0, 0))
        
        panel_width = 650
        panel_height = 550
        panel_x = (SCREEN_WIDTH - panel_width) // 2
        panel_y = (SCREEN_HEIGHT - panel_height) // 2
        panel_rect = pygame.Rect(panel_x, panel_y, panel_width, panel_height)
        
        draw_shadow(self.screen, panel_rect, offset=(8, 8), alpha=120)
        
        panel_lighter = (60, 60, 90)
        panel_darker = (30, 30, 50)
        draw_gradient_rect(self.screen, panel_rect, panel_lighter, panel_darker, vertical=True)
        
        pygame.draw.rect(self.screen, (255, 215, 0), panel_rect, 3, border_radius=15)
        
        title = self.fonts['large'].render("INVENTORY", True, (255, 215, 0))
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, panel_y + 40))
        draw_text_with_shadow(self.screen, "INVENTORY", self.fonts['large'], 
                               (SCREEN_WIDTH // 2, panel_y + 40), (255, 215, 0))
        
        for i, (x, y) in enumerate(self.slot_positions):
            slot_rect = pygame.Rect(x, y, INVENTORY_SLOT_SIZE, INVENTORY_SLOT_SIZE)
            
            is_selected = False
            if i < len(self.items):
                item_id = self.items[i]
                is_selected = (item_id == self.selected_item) or (item_id == self.second_selected)
            
            if is_selected:
                draw_glow_effect(self.screen, slot_rect, (255, 215, 0), intensity=40)
                
                selected_lighter = (200, 180, 80)
                selected_darker = (150, 130, 40)
                draw_gradient_rect(self.screen, slot_rect, selected_lighter, selected_darker, vertical=True)
                pygame.draw.rect(self.screen, (255, 255, 255), slot_rect, 3, border_radius=8)
            else:
                slot_lighter = (70, 70, 90)
                slot_darker = (40, 40, 60)
                draw_gradient_rect(self.screen, slot_rect, slot_lighter, slot_darker, vertical=True)
                pygame.draw.rect(self.screen, (100, 100, 130), slot_rect, 2, border_radius=8)
            
            if i < len(self.items):
                self._render_item_icon(x, y, self.items[i])
        
        if self.selected_item and self.second_selected:
            combine_rect = pygame.Rect(SCREEN_WIDTH // 2 - 175, SCREEN_HEIGHT - 150, 140, 50)
            
            draw_shadow(self.screen, combine_rect, offset=(4, 4), alpha=100)
            
            combine_lighter = (80, 180, 80)
            combine_darker = (40, 120, 40)
            draw_gradient_rect(self.screen, combine_rect, combine_lighter, combine_darker, vertical=True)
            pygame.draw.rect(self.screen, (200, 255, 200), combine_rect, 2, border_radius=12)
            
            draw_text_with_shadow(self.screen, "Combine", self.fonts['medium'],
                                   (SCREEN_WIDTH // 2 - 105, SCREEN_HEIGHT - 125), WHITE)
        
        close_rect = pygame.Rect(SCREEN_WIDTH // 2 - 50, SCREEN_HEIGHT - 150, 100, 50)
        
        draw_shadow(self.screen, close_rect, offset=(4, 4), alpha=100)
        
        close_lighter = (100, 80, 80)
        close_darker = (70, 50, 50)
        draw_gradient_rect(self.screen, close_rect, close_lighter, close_darker, vertical=True)
        pygame.draw.rect(self.screen, (200, 150, 150), close_rect, 2, border_radius=12)
        
        draw_text_with_shadow(self.screen, "Close", self.fonts['medium'],
                               (SCREEN_WIDTH // 2, SCREEN_HEIGHT - 125), WHITE)
        
        hint = "Left-click to select, Right-click for info"
        draw_text_with_shadow(self.screen, hint, self.fonts['small'],
                               (SCREEN_WIDTH // 2, SCREEN_HEIGHT - 80), (180, 180, 180))
        
        if self.selected_item:
            selected_hint = f"Selected: {ITEMS.get(self.selected_item, {}).get('name', 'Item')}"
            hint_surface = self.fonts['small'].render(selected_hint, True, (255, 215, 0))
            hint_rect = hint_surface.get_rect(center=(SCREEN_WIDTH // 2, panel_y + 80))
            self.screen.blit(hint_surface, hint_rect)
        
        if self.show_description:
            self._render_description()
    
    def _render_item_icon(self, x, y, item_id):
        """Render an item icon in a slot with enhanced visuals."""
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
        is_rare = False
        
        for key, color in colors.items():
            if key in item_id:
                base_color = color
                if key in ['complete', 'working', 'gold']:
                    is_rare = True
                break
        
        icon_size = INVENTORY_SLOT_SIZE - 10
        icon_x = x + 5
        icon_y = y + 5
        icon_rect = pygame.Rect(icon_x, icon_y, icon_size, icon_size)
        
        if is_rare:
            glow_surf = pygame.Surface((icon_size + 20, icon_size + 20), pygame.SRCALPHA)
            for i in range(15):
                alpha = int(80 * (1 - i / 15))
                pygame.draw.rect(glow_surf, (*GOLD, alpha), 
                                (15 - i, 15 - i, icon_size + i*2, icon_size + i*2), 
                                border_radius=8 + i//2)
            self.screen.blit(glow_surf, (icon_x - 15, icon_y - 15))
        
        lighter = tuple(min(255, c + 40) for c in base_color)
        darker = tuple(max(0, c - 30) for c in base_color)
        draw_gradient_rect(self.screen, icon_rect, lighter, darker, vertical=True)
        
        pygame.draw.rect(self.screen, tuple(min(255, c + 60) for c in base_color), 
                        icon_rect, 2, border_radius=6)
        
        item_name = ITEMS[item_id]['name'] if item_id in ITEMS else item_id
        initial = item_name[0] if item_name else '?'
        
        text_color = (30, 30, 30) if sum(base_color) > 400 else (255, 255, 255)
        initial_surface = self.fonts['large'].render(initial, True, text_color)
        initial_rect = initial_surface.get_rect(center=(x + INVENTORY_SLOT_SIZE // 2, y + INVENTORY_SLOT_SIZE // 2))
        
        shadow_surface = self.fonts['large'].render(initial, True, (0, 0, 0, 100))
        shadow_rect = shadow_surface.get_rect(center=(x + INVENTORY_SLOT_SIZE // 2 + 1, y + INVENTORY_SLOT_SIZE // 2 + 1))
        self.screen.blit(shadow_surface, shadow_rect)
        
        self.screen.blit(initial_surface, initial_rect)
    
    def _render_description(self):
        """Render the item description popup with enhanced visuals."""
        popup_width = 450
        popup_height = 220
        popup_x = (SCREEN_WIDTH - popup_width) // 2
        popup_y = (SCREEN_HEIGHT - popup_height) // 2
        
        popup_rect = pygame.Rect(popup_x, popup_y, popup_width, popup_height)
        
        draw_shadow(self.screen, popup_rect, offset=(6, 6), alpha=150)
        
        draw_glow_effect(self.screen, popup_rect, (255, 215, 0), intensity=30)
        
        panel_lighter = (70, 70, 100)
        panel_darker = (40, 40, 70)
        draw_gradient_rect(self.screen, popup_rect, panel_lighter, panel_darker, vertical=True)
        
        pygame.draw.rect(self.screen, (255, 215, 0), popup_rect, 3, border_radius=15)
        
        lines = self.current_description.split('\n')
        
        if lines:
            title_text = lines[0]
            title_surface = self.fonts['medium'].render(title_text, True, (255, 215, 0))
            title_rect = title_surface.get_rect(center=(SCREEN_WIDTH // 2, popup_y + 35))
            
            title_shadow = self.fonts['medium'].render(title_text, True, (0, 0, 0, 100))
            title_shadow_rect = title_shadow.get_rect(center=(SCREEN_WIDTH // 2 + 1, popup_y + 36))
            self.screen.blit(title_shadow, title_shadow_rect)
            
            self.screen.blit(title_surface, title_rect)
        
        separator_rect = pygame.Rect(popup_x + 30, popup_y + 65, popup_width - 60, 2)
        pygame.draw.rect(self.screen, (150, 150, 180), separator_rect)
        
        y_offset = popup_y + 90
        for line in lines[1:]:
            if line:
                words = line.split()
                current_line = []
                max_width = popup_width - 60
                
                for word in words:
                    test_line = ' '.join(current_line + [word])
                    test_surface = self.fonts['small'].render(test_line, True, WHITE)
                    if test_surface.get_width() <= max_width:
                        current_line.append(word)
                    else:
                        if current_line:
                            text_surface = self.fonts['small'].render(' '.join(current_line), True, WHITE)
                            text_rect = text_surface.get_rect(center=(SCREEN_WIDTH // 2, y_offset))
                            self.screen.blit(text_surface, text_rect)
                            y_offset += 30
                        current_line = [word]
                
                if current_line:
                    text_surface = self.fonts['small'].render(' '.join(current_line), True, WHITE)
                    text_rect = text_surface.get_rect(center=(SCREEN_WIDTH // 2, y_offset))
                    self.screen.blit(text_surface, text_rect)
                    y_offset += 30
        
        close_hint = self.fonts['tiny'].render("Click anywhere to close", True, (180, 180, 200))
        close_rect = close_hint.get_rect(center=(SCREEN_WIDTH // 2, popup_y + popup_height - 25))
        self.screen.blit(close_hint, close_rect)
