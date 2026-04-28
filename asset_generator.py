#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Asset Generator
Generates PNG images for game assets: rooms, furniture, items, etc.
"""

import os
import pygame
from config import (
    ASSETS_DIR, IMAGES_DIR, ROOMS_DIR, ITEMS_DIR, FURNITURE_DIR, UI_DIR,
    ROOM_COLORS, WHITE, GRAY, DARK_GRAY, RED, GREEN, BLUE, YELLOW, 
    PURPLE, ORANGE, GOLD, BROWN
)

pygame.init()

def ensure_directories():
    """Ensure all asset directories exist."""
    directories = [ASSETS_DIR, IMAGES_DIR, ROOMS_DIR, ITEMS_DIR, FURNITURE_DIR, UI_DIR]
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
    print(f"Directories created: {directories}")

def create_room_backgrounds():
    """Create background images for each room."""
    room_sizes = {
        'room1': (1200, 800),
        'room2': (1200, 800),
        'room3': (1200, 800),
        'room4': (1200, 800),
        'room5': (1200, 800)
    }
    
    for room_id, (width, height) in room_sizes.items():
        surface = pygame.Surface((width, height))
        
        base_color = ROOM_COLORS.get(room_id, (80, 60, 40))
        
        ceiling_rect = pygame.Rect(0, 0, width, 100)
        pygame.draw.rect(surface, (150, 140, 130), ceiling_rect)
        
        wall_rect = pygame.Rect(0, 100, width, 300)
        pygame.draw.rect(surface, tuple(c + 20 for c in base_color), wall_rect)
        
        floor_rect = pygame.Rect(0, 400, width, height - 400)
        pygame.draw.rect(surface, tuple(c - 20 for c in base_color), floor_rect)
        
        for x in range(0, width, 80):
            for y in range(400, height, 80):
                if (x // 80 + y // 80) % 2 == 0:
                    tile_rect = pygame.Rect(x, y, 80, 80)
                    pygame.draw.rect(surface, tuple(c - 10 for c in base_color), tile_rect)
        
        window_rect = pygame.Rect(width // 2 - 80, 120, 160, 200)
        pygame.draw.rect(surface, (100, 150, 200), window_rect)
        pygame.draw.rect(surface, (80, 80, 100), window_rect, 5)
        pygame.draw.line(surface, (80, 80, 100), (window_rect.centerx, window_rect.top), (window_rect.centerx, window_rect.bottom), 3)
        pygame.draw.line(surface, (80, 80, 100), (window_rect.left, window_rect.centery), (window_rect.right, window_rect.centery), 3)
        
        filename = os.path.join(ROOMS_DIR, f"{room_id}_bg.png")
        pygame.image.save(surface, filename)
        print(f"Created: {filename}")

def create_furniture_assets():
    """Create furniture PNG images."""
    furniture_items = [
        ('sofa', 200, 80, (100, 70, 50)),
        ('coffee_table', 150, 60, (120, 80, 50)),
        ('bookshelf', 180, 250, (90, 60, 40)),
        ('desk', 150, 120, (110, 70, 40)),
        ('drawer', 110, 50, (100, 70, 45)),
        ('safe', 100, 80, (80, 80, 100)),
        ('large_desk', 300, 120, (100, 70, 40)),
        ('bookcase', 200, 250, (80, 60, 40)),
        ('cabinet', 120, 220, (90, 70, 50)),
        ('kitchen_counter', 400, 100, (200, 190, 170)),
        ('drawers_unit', 180, 150, (110, 80, 50)),
        ('refrigerator', 120, 200, (200, 200, 210)),
        ('bed', 350, 150, (120, 80, 60)),
        ('nightstand', 80, 100, (100, 70, 45)),
        ('dresser', 150, 180, (110, 75, 50)),
        ('wardrobe', 150, 200, (100, 70, 45)),
        ('boxes', 150, 100, (180, 160, 140)),
    ]
    
    for name, width, height, color in furniture_items:
        surface = pygame.Surface((width, height), pygame.SRCALPHA)
        
        pygame.draw.rect(surface, color, (0, 0, width, height), border_radius=5)
        pygame.draw.rect(surface, tuple(c - 30 for c in color), (0, 0, width, height), 3, border_radius=5)
        
        if name == 'safe':
            pygame.draw.circle(surface, (150, 150, 180), (width // 2, height // 2 - 10), 15)
            pygame.draw.rect(surface, (180, 160, 100), (width // 2 - 3, height // 2 + 10, 6, 15))
        elif name == 'drawer':
            pygame.draw.rect(surface, (150, 120, 80), (5, 5, width - 10, height - 10), border_radius=3)
            pygame.draw.rect(surface, (180, 160, 100), (width // 2 - 15, height // 2 - 5, 30, 10))
        
        filename = os.path.join(FURNITURE_DIR, f"{name}.png")
        pygame.image.save(surface, filename)
        print(f"Created: {filename}")

def create_door_assets():
    """Create door PNG images."""
    door_width = 60
    door_height = 180
    
    surface = pygame.Surface((door_width, door_height), pygame.SRCALPHA)
    
    pygame.draw.rect(surface, (100, 70, 50), (0, 0, door_width, door_height))
    pygame.draw.rect(surface, (50, 30, 20), (0, 0, door_width, door_height), 3)
    
    pygame.draw.circle(surface, (200, 180, 100), (door_width - 15, door_height // 2), 8)
    
    filename = os.path.join(FURNITURE_DIR, "door.png")
    pygame.image.save(surface, filename)
    print(f"Created: {filename}")
    
    locked_surface = pygame.Surface((door_width, door_height), pygame.SRCALPHA)
    pygame.draw.rect(locked_surface, (80, 60, 40), (0, 0, door_width, door_height))
    pygame.draw.rect(locked_surface, (50, 30, 20), (0, 0, door_width, door_height), 3)
    pygame.draw.circle(locked_surface, (200, 180, 100), (door_width - 15, door_height // 2), 8)
    
    lock_font = pygame.font.Font(None, 36)
    lock_text = lock_font.render("🔒", True, (255, 200, 100))
    locked_surface.blit(lock_text, (door_width // 2 - 10, 10))
    
    filename = os.path.join(FURNITURE_DIR, "door_locked.png")
    pygame.image.save(locked_surface, filename)
    print(f"Created: {filename}")

def create_item_assets():
    """Create item PNG images."""
    item_size = 64
    
    items = [
        ('key_bronze', GOLD, '🔑'),
        ('key_silver', (192, 192, 192), '🔑'),
        ('key_gold', (255, 215, 0), '🔑'),
        ('note1', (240, 230, 200), '📄'),
        ('note2', (240, 230, 200), '📄'),
        ('note3', (240, 230, 200), '📄'),
        ('complete_note', (255, 240, 200), '📜'),
        ('flashlight', (100, 150, 200), '🔦'),
        ('batteries', (150, 150, 150), '🔋'),
        ('working_flashlight', (100, 200, 255), '🔦'),
        ('crowbar', (100, 100, 100), '🔧'),
        ('rope', (180, 140, 100), '🪢'),
        ('hook', (150, 150, 150), '🪝'),
        ('grappling_hook', (100, 100, 150), '⚓'),
        ('magnifier', (150, 200, 255), '🔍'),
        ('map_piece1', (220, 200, 180), '🗺️'),
        ('map_piece2', (220, 200, 180), '🗺️'),
        ('complete_map', (255, 215, 0), '🗺️'),
        ('journal_page', (180, 150, 120), '📓'),
        ('symbol_card', (200, 200, 200), '🃏'),
    ]
    
    font = pygame.font.Font(None, 48)
    
    for name, color, emoji in items:
        surface = pygame.Surface((item_size, item_size), pygame.SRCALPHA)
        
        pygame.draw.rect(surface, color, (5, 5, item_size - 10, item_size - 10), border_radius=8)
        pygame.draw.rect(surface, tuple(c + 40 for c in color), (5, 5, item_size - 10, item_size - 10), 2, border_radius=8)
        
        text_surface = font.render(emoji, True, (50, 50, 50))
        text_rect = text_surface.get_rect(center=(item_size // 2, item_size // 2))
        surface.blit(text_surface, text_rect)
        
        filename = os.path.join(ITEMS_DIR, f"{name}.png")
        pygame.image.save(surface, filename)
        print(f"Created: {filename}")

def create_ui_assets():
    """Create UI PNG images."""
    button_width = 300
    button_height = 60
    
    surface = pygame.Surface((button_width, button_height), pygame.SRCALPHA)
    pygame.draw.rect(surface, (100, 100, 150), (0, 0, button_width, button_height), border_radius=10)
    pygame.draw.rect(surface, (150, 150, 200), (0, 0, button_width, button_height), 3, border_radius=10)
    
    filename = os.path.join(UI_DIR, "button.png")
    pygame.image.save(surface, filename)
    print(f"Created: {filename}")
    
    hover_surface = pygame.Surface((button_width, button_height), pygame.SRCALPHA)
    pygame.draw.rect(hover_surface, (150, 150, 200), (0, 0, button_width, button_height), border_radius=10)
    pygame.draw.rect(hover_surface, (200, 200, 255), (0, 0, button_width, button_height), 3, border_radius=10)
    
    filename = os.path.join(UI_DIR, "button_hover.png")
    pygame.image.save(hover_surface, filename)
    print(f"Created: {filename}")
    
    slot_size = 60
    slot_surface = pygame.Surface((slot_size, slot_size), pygame.SRCALPHA)
    pygame.draw.rect(slot_surface, (64, 64, 64), (0, 0, slot_size, slot_size), border_radius=5)
    pygame.draw.rect(slot_surface, (128, 128, 128), (0, 0, slot_size, slot_size), 2, border_radius=5)
    
    filename = os.path.join(UI_DIR, "inventory_slot.png")
    pygame.image.save(slot_surface, filename)
    print(f"Created: {filename}")

def create_player_asset():
    """Create player character PNG."""
    player_width = 40
    player_height = 80
    
    surface = pygame.Surface((player_width, player_height), pygame.SRCALPHA)
    
    body_rect = pygame.Rect(5, 30, 30, 45)
    pygame.draw.ellipse(surface, (100, 150, 255), body_rect)
    pygame.draw.ellipse(surface, (80, 130, 235), body_rect, 2)
    
    head_rect = pygame.Rect(8, 5, 24, 24)
    pygame.draw.ellipse(surface, (255, 220, 180), head_rect)
    pygame.draw.ellipse(surface, (200, 180, 150), head_rect, 2)
    
    pygame.draw.circle(surface, (50, 50, 50), (25, 15), 3)
    
    filename = os.path.join(ITEMS_DIR, "player.png")
    pygame.image.save(surface, filename)
    print(f"Created: {filename}")

def generate_all_assets():
    """Generate all game assets."""
    print("=" * 50)
    print("Generating Escape Room Game Assets")
    print("=" * 50)
    
    ensure_directories()
    print("\n--- Room Backgrounds:")
    create_room_backgrounds()
    
    print("\n--- Furniture:")
    create_furniture_assets()
    create_door_assets()
    
    print("\n--- Items:")
    create_item_assets()
    
    print("\n--- UI Elements:")
    create_ui_assets()
    create_player_asset()
    
    print("\n" + "=" * 50)
    print("All assets generated successfully!")
    print("=" * 50)

if __name__ == "__main__":
    generate_all_assets()
