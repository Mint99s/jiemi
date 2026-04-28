#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Base Room Class
Provides common functionality for all rooms.
"""

import pygame
import math
import time
from config import SCREEN_WIDTH, SCREEN_HEIGHT, WHITE, GRAY, DARK_GRAY, ROOM_COLORS
from game_state import GameState
from ui.ui_utils import draw_shadow, draw_gradient_rect

INTERACTION_DISTANCE = 150

class InteractiveObject:
    """Represents an interactive object in a room."""
    
    def __init__(self, x, y, width, height, name, description, object_type='furniture'):
        """
        Initialize an interactive object.
        
        Args:
            x, y: Position of the object
            width, height: Size of the object
            name: Name of the object
            description: Description of the object
            object_type: Type of object (furniture, item, door, safe, etc.)
        """
        self.rect = pygame.Rect(x, y, width, height)
        self.name = name
        self.description = description
        self.object_type = object_type
        self.is_visible = True
        self.is_interactive = True
        self.is_collected = False
        self.is_locked = False
        self.is_open = False
        self.requires_item = None
        self.contains_item = None
        self.hint_situation = 'general'
        self.puzzle_data = None
        
        self.on_click = None
        self.on_collect = None
    
    def is_clicked(self, mouse_pos):
        """Check if the object was clicked."""
        return self.rect.collidepoint(mouse_pos) and self.is_visible and self.is_interactive

class BaseRoom:
    """Base class for all rooms."""
    
    def __init__(self, screen, fonts, room_id, room_name):
        """
        Initialize a room.
        
        Args:
            screen: Pygame screen surface
            fonts: Dictionary of fonts
            room_id: Unique identifier for the room
            room_name: Display name of the room
        """
        self.screen = screen
        self.fonts = fonts
        self.room_id = room_id
        self.room_name = room_name
        self.color = ROOM_COLORS.get(room_id, (80, 60, 40))
        
        self.objects = []
        self.doors = []
        self.hidden_items = []
        self.puzzles_solved = set()
        self.is_visited = False
        
        self.message = ""
        self.message_timer = 0
        self.highlighted_object = None
        
        self.player_x = SCREEN_WIDTH // 2
        self.player_y = SCREEN_HEIGHT - 150
        self.player_target_x = self.player_x
        self.player_target_y = self.player_y
        self.player_speed = 5
        self.player_facing = 'right'
    
    def _create_basic_objects(self):
        """Create basic room objects (floor, walls, ceiling)."""
        pass
    
    def add_object(self, obj):
        """Add an interactive object to the room."""
        self.objects.append(obj)
    
    def add_door(self, x, y, width, height, target_room, door_name="Door", is_locked=False, required_key=None):
        """
        Add a door to another room.
        
        Args:
            x, y: Position of the door
            width, height: Size of the door
            target_room: GameState to transition to
            door_name: Name of the door
            is_locked: Whether the door is locked
            required_key: Item ID required to unlock
        """
        door = InteractiveObject(x, y, width, height, door_name, f"A door leading to {door_name}.", 'door')
        door.target_room = target_room
        door.is_locked = is_locked
        door.required_key = required_key
        self.doors.append(door)
        self.objects.append(door)
    
    def handle_event(self, event, inventory, puzzle_manager):
        """
        Handle events for the room.
        
        Args:
            event: Pygame event
            inventory: Inventory system
            puzzle_manager: Puzzle manager
            
        Returns:
            GameState to transition to, or None
        """
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos
            
            clicked_obj = None
            for obj in self.objects:
                if obj.is_clicked(mouse_pos):
                    clicked_obj = obj
                    break
            
            if clicked_obj:
                if self._is_player_near_object(clicked_obj):
                    return self._handle_object_click(clicked_obj, inventory, puzzle_manager)
                else:
                    self._show_message("Too far away! Move closer to interact.")
            else:
                self._handle_move_click(mouse_pos)
        
        return None
    
    def _handle_object_click(self, obj, inventory, puzzle_manager):
        """
        Handle clicking on an interactive object.
        
        Args:
            obj: The clicked InteractiveObject
            inventory: Inventory system
            puzzle_manager: Puzzle manager
            
        Returns:
            GameState to transition to, or None
        """
        if obj.object_type == 'door':
            return self._handle_door_click(obj, inventory)
        
        elif obj.object_type == 'item':
            if not obj.is_collected:
                return self._handle_item_pickup(obj, inventory)
        
        elif obj.object_type == 'furniture':
            if obj.is_locked:
                if obj.required_key and inventory.has_item(obj.required_key):
                    inventory.remove_item(obj.required_key)
                    obj.is_locked = False
                    self._show_message(f"You used the key to unlock the {obj.name}!")
                else:
                    self._show_message(f"The {obj.name} is locked. You need a key.")
            elif obj.contains_item and not obj.is_open:
                obj.is_open = True
                self._show_message(f"You opened the {obj.name}.")
            elif obj.contains_item and obj.is_open:
                item = obj.contains_item
                if not item.is_collected:
                    inventory.add_item(item.name)
                    item.is_collected = True
                    self._show_message(f"You picked up: {item.description}")
            else:
                self._show_message(obj.description)
        
        elif obj.object_type == 'safe':
            return self._handle_safe_click(obj, inventory, puzzle_manager)
        
        elif obj.object_type == 'puzzle':
            return self._handle_puzzle_click(obj, inventory, puzzle_manager)
        
        elif obj.object_type == 'hidden':
            if not obj.is_visible:
                pass
            elif obj.contains_item and not obj.is_collected:
                inventory.add_item(obj.contains_item)
                obj.is_collected = True
                self._show_message(f"You found a hidden item!")
        
        else:
            if obj.description:
                self._show_message(obj.description)
        
        return None
    
    def _handle_door_click(self, door, inventory):
        """
        Handle clicking on a door.
        
        Args:
            door: The door InteractiveObject
            inventory: Inventory system
            
        Returns:
            GameState to transition to, or None
        """
        if door.is_locked:
            if door.required_key and inventory.has_item(door.required_key):
                inventory.remove_item(door.required_key)
                door.is_locked = False
                self._show_message(f"You used the key to unlock the {door.name}!")
                return None
            else:
                self._show_message(f"The {door.name} is locked. You need a key.")
                return None
        else:
            return door.target_room
    
    def _handle_item_pickup(self, item, inventory):
        """
        Handle picking up an item.
        
        Args:
            item: The item InteractiveObject
            inventory: Inventory system
            
        Returns:
            None
        """
        if inventory.add_item(item.name):
            item.is_collected = True
            self._show_message(f"You picked up: {item.description}")
        else:
            self._show_message("Your inventory is full!")
        return None
    
    def _handle_safe_click(self, safe, inventory, puzzle_manager):
        """
        Handle clicking on a safe.
        
        Args:
            safe: The safe InteractiveObject
            inventory: Inventory system
            puzzle_manager: Puzzle manager
            
        Returns:
            None
        """
        if safe.is_open:
            if safe.contains_item and not safe.contains_item.is_collected:
                inventory.add_item(safe.contains_item.name)
                safe.contains_item.is_collected = True
                self._show_message(f"You found: {safe.contains_item.description}")
            else:
                self._show_message("The safe is empty.")
        elif safe.puzzle_data:
            puzzle_type = safe.puzzle_data.get('type', 'number')
            solution = safe.puzzle_data.get('solution')
            description = safe.puzzle_data.get('description', 'Enter the code')
            
            def on_success():
                safe.is_open = True
                self._show_message("The safe opened!")
            
            if puzzle_type == 'number':
                puzzle_manager.start_number_puzzle(solution, description, on_success)
            elif puzzle_type == 'color':
                puzzle_manager.start_color_puzzle(solution, description, on_success)
            elif puzzle_type == 'pattern':
                puzzle_manager.start_pattern_puzzle(solution, description, on_success)
        
        return None
    
    def _handle_puzzle_click(self, puzzle_obj, inventory, puzzle_manager):
        """
        Handle clicking on a puzzle object.
        
        Args:
            puzzle_obj: The puzzle InteractiveObject
            inventory: Inventory system
            puzzle_manager: Puzzle manager
            
        Returns:
            None
        """
        if puzzle_obj.puzzle_data and puzzle_obj.name not in self.puzzles_solved:
            puzzle_type = puzzle_obj.puzzle_data.get('type', 'number')
            solution = puzzle_obj.puzzle_data.get('solution')
            description = puzzle_obj.puzzle_data.get('description', 'Solve the puzzle')
            reward = puzzle_obj.puzzle_data.get('reward')
            
            def on_success():
                self.puzzles_solved.add(puzzle_obj.name)
                if reward:
                    inventory.add_item(reward)
                    self._show_message(f"Puzzle solved! You obtained: {reward}")
                else:
                    self._show_message("Puzzle solved!")
            
            if puzzle_type == 'color':
                puzzle_manager.start_color_puzzle(solution, description, on_success)
            elif puzzle_type == 'pattern':
                puzzle_manager.start_pattern_puzzle(solution, description, on_success)
            elif puzzle_type == 'number':
                puzzle_manager.start_number_puzzle(solution, description, on_success)
        
        elif puzzle_obj.name in self.puzzles_solved:
            self._show_message("You've already solved this puzzle.")
        
        return None
    
    def _handle_move_click(self, mouse_pos):
        """
        Handle clicking to move the player.
        
        Args:
            mouse_pos: Position clicked
        """
        target_x, target_y = mouse_pos
        
        target_x = max(50, min(SCREEN_WIDTH - 50, target_x))
        target_y = max(400, min(SCREEN_HEIGHT - 100, target_y))
        
        if target_x < self.player_x:
            self.player_facing = 'left'
        else:
            self.player_facing = 'right'
        
        self.player_target_x = target_x
        self.player_target_y = target_y
    
    def _show_message(self, message):
        """Show a message to the player."""
        self.message = message
        self.message_timer = 180
    
    def _is_player_near_object(self, obj):
        """
        Check if the player is near enough to interact with an object.
        
        Args:
            obj: The InteractiveObject to check
            
        Returns:
            True if player is near enough, False otherwise
        """
        obj_center_x = obj.rect.centerx
        obj_center_y = obj.rect.centery
        
        dx = self.player_x - obj_center_x
        dy = self.player_y - obj_center_y
        distance = math.sqrt(dx ** 2 + dy ** 2)
        
        return distance <= INTERACTION_DISTANCE
    
    def update(self, inventory, hint_system):
        """
        Update the room state.
        
        Args:
            inventory: Inventory system
            hint_system: Hint system
        """
        dx = self.player_target_x - self.player_x
        dy = self.player_target_y - self.player_y
        distance = (dx ** 2 + dy ** 2) ** 0.5
        
        if distance > self.player_speed:
            self.player_x += (dx / distance) * self.player_speed
            self.player_y += (dy / distance) * self.player_speed
        else:
            self.player_x = self.player_target_x
            self.player_y = self.player_target_y
        
        if self.message_timer > 0:
            self.message_timer -= 1
            if self.message_timer <= 0:
                self.message = ""
    
    def render(self):
        """Render the room."""
        self.screen.fill(self.color)
        
        self._render_background()
        
        for obj in self.objects:
            if obj.is_visible:
                self._render_object(obj)
        
        self._render_player()
        
        self._render_room_name()
        
        if self.message:
            self._render_message()
    
    def _render_background(self):
        """Render the room background (floor, walls, ceiling)."""
        ceiling_rect = pygame.Rect(0, 0, SCREEN_WIDTH, 100)
        pygame.draw.rect(self.screen, (150, 140, 130), ceiling_rect)
        
        wall_rect = pygame.Rect(0, 100, SCREEN_WIDTH, 300)
        pygame.draw.rect(self.screen, tuple(c + 20 for c in self.color), wall_rect)
        
        floor_rect = pygame.Rect(0, 400, SCREEN_WIDTH, SCREEN_HEIGHT - 400)
        pygame.draw.rect(self.screen, tuple(c - 20 for c in self.color), floor_rect)
        
        self._render_floor_pattern()
    
    def _render_floor_pattern(self):
        """Render a pattern on the floor."""
        for x in range(0, SCREEN_WIDTH, 80):
            for y in range(400, SCREEN_HEIGHT, 80):
                if (x // 80 + y // 80) % 2 == 0:
                    tile_rect = pygame.Rect(x, y, 80, 80)
                    pygame.draw.rect(self.screen, tuple(c - 10 for c in self.color), tile_rect)
    
    def _render_object(self, obj):
        """Render an interactive object."""
        if obj.object_type == 'door':
            self._render_door(obj)
        elif obj.object_type == 'item':
            if not obj.is_collected:
                self._render_item(obj)
        elif obj.object_type == 'safe':
            self._render_safe(obj)
        elif obj.object_type == 'puzzle':
            self._render_puzzle_object(obj)
        else:
            self._render_furniture(obj)
    
    def _render_door(self, door):
        """Render a door."""
        door_color = (100, 70, 50) if not door.is_locked else (80, 60, 40)
        pygame.draw.rect(self.screen, door_color, door.rect)
        pygame.draw.rect(self.screen, (50, 30, 20), door.rect, 3)
        
        knob_x = door.rect.right - 15 if self.player_facing == 'left' else door.rect.left + 15
        knob_y = door.rect.centery
        pygame.draw.circle(self.screen, (200, 180, 100), (knob_x, knob_y), 8)
        
        if door.is_locked:
            lock_text = self.fonts['small'].render("🔒", True, (255, 200, 100))
            lock_rect = lock_text.get_rect(centerx=door.rect.centerx, y=door.rect.top - 25)
            self.screen.blit(lock_text, lock_rect)
        
        name_text = self.fonts['tiny'].render(door.name, True, (200, 200, 200))
        name_rect = name_text.get_rect(centerx=door.rect.centerx, y=door.rect.bottom + 5)
        self.screen.blit(name_text, name_rect)
    
    def _render_item(self, item):
        """Render a collectible item."""
        glow_surface = pygame.Surface((item.rect.width + 20, item.rect.height + 20), pygame.SRCALPHA)
        pygame.draw.ellipse(glow_surface, (255, 215, 0, 100), glow_surface.get_rect())
        self.screen.blit(glow_surface, (item.rect.x - 10, item.rect.y - 10))
        
        pygame.draw.rect(self.screen, (200, 180, 150), item.rect, border_radius=5)
        pygame.draw.rect(self.screen, (255, 215, 0), item.rect, 2, border_radius=5)
        
        initial = item.description[0] if item.description else '?'
        text = self.fonts['medium'].render(initial, True, (50, 50, 50))
        text_rect = text.get_rect(center=item.rect.center)
        self.screen.blit(text, text_rect)
    
    def _render_safe(self, safe):
        """Render a safe."""
        safe_color = (80, 80, 100) if not safe.is_open else (100, 100, 120)
        pygame.draw.rect(self.screen, safe_color, safe.rect, border_radius=5)
        pygame.draw.rect(self.screen, (50, 50, 70), safe.rect, 3, border_radius=5)
        
        if not safe.is_open:
            dial_rect = pygame.Rect(safe.rect.centerx - 15, safe.rect.centery - 15, 30, 30)
            pygame.draw.circle(self.screen, (150, 150, 180), dial_rect.center, 15)
            pygame.draw.circle(self.screen, (100, 100, 130), dial_rect.center, 15, 2)
            
            handle_rect = pygame.Rect(safe.rect.centerx - 3, safe.rect.centery + 20, 6, 15)
            pygame.draw.rect(self.screen, (180, 160, 100), handle_rect)
        
        name_text = self.fonts['small'].render("Safe", True, (200, 200, 200))
        name_rect = name_text.get_rect(centerx=safe.rect.centerx, y=safe.rect.bottom + 5)
        self.screen.blit(name_text, name_rect)
    
    def _render_puzzle_object(self, puzzle):
        """Render a puzzle object."""
        puzzle_color = (100, 100, 150) if puzzle.name not in self.puzzles_solved else (100, 150, 100)
        pygame.draw.rect(self.screen, puzzle_color, puzzle.rect, border_radius=5)
        pygame.draw.rect(self.screen, (150, 150, 200), puzzle.rect, 2, border_radius=5)
        
        if puzzle.name in self.puzzles_solved:
            check_text = self.fonts['medium'].render("✓", True, (100, 255, 100))
            check_rect = check_text.get_rect(center=puzzle.rect.center)
            self.screen.blit(check_text, check_rect)
        else:
            symbol = self.fonts['medium'].render("?", True, WHITE)
            symbol_rect = symbol.get_rect(center=puzzle.rect.center)
            self.screen.blit(symbol, symbol_rect)
        
        name_text = self.fonts['tiny'].render(puzzle.name, True, (200, 200, 200))
        name_rect = name_text.get_rect(centerx=puzzle.rect.centerx, y=puzzle.rect.bottom + 5)
        self.screen.blit(name_text, name_rect)
    
    def _render_furniture(self, furniture):
        """Render a furniture object."""
        fur_color = (120, 80, 50)
        pygame.draw.rect(self.screen, fur_color, furniture.rect, border_radius=3)
        pygame.draw.rect(self.screen, (80, 50, 30), furniture.rect, 2, border_radius=3)
        
        name_text = self.fonts['tiny'].render(furniture.name, True, (180, 180, 180))
        name_rect = name_text.get_rect(centerx=furniture.rect.centerx, y=furniture.rect.bottom + 5)
        self.screen.blit(name_text, name_rect)
        
        if furniture.contains_item and not furniture.is_open:
            hint_text = self.fonts['tiny'].render("(closed)", True, (150, 150, 100))
            hint_rect = hint_text.get_rect(centerx=furniture.rect.centerx, y=furniture.rect.top - 15)
            self.screen.blit(hint_text, hint_rect)
        elif furniture.contains_item and furniture.is_open and not furniture.contains_item.is_collected:
            hint_text = self.fonts['tiny'].render("(something inside)", True, (255, 215, 0))
            hint_rect = hint_text.get_rect(centerx=furniture.rect.centerx, y=furniture.rect.top - 15)
            self.screen.blit(hint_text, hint_rect)
    
    def _render_player(self):
        """Render the player character with enhanced visuals."""
        px = int(self.player_x)
        py = int(self.player_y)
        
        is_moving = abs(self.player_x - self.player_target_x) > 1 or abs(self.player_y - self.player_target_y) > 1
        anim_offset = int(time.time() * 10) % 4 if is_moving else 0
        
        shadow_rect = pygame.Rect(px - 20, py + 5, 40, 12)
        shadow_surf = pygame.Surface((40, 12), pygame.SRCALPHA)
        pygame.draw.ellipse(shadow_surf, (0, 0, 0, 80), (0, 0, 40, 12))
        self.screen.blit(shadow_surf, (px - 20, py + 5))
        
        leg_offset = 3 if anim_offset % 2 == 0 else -3
        
        left_leg_rect = pygame.Rect(px - 12 + leg_offset, py - 8, 8, 18)
        right_leg_rect = pygame.Rect(px + 4 - leg_offset, py - 8, 8, 18)
        
        pygame.draw.rect(self.screen, (60, 60, 100), left_leg_rect, border_radius=3)
        pygame.draw.rect(self.screen, (60, 60, 100), right_leg_rect, border_radius=3)
        pygame.draw.rect(self.screen, (40, 40, 80), left_leg_rect, 1, border_radius=3)
        pygame.draw.rect(self.screen, (40, 40, 80), right_leg_rect, 1, border_radius=3)
        
        body_rect = pygame.Rect(px - 16, py - 45, 32, 40)
        
        body_top = (100, 150, 255)
        body_bottom = (70, 100, 200)
        draw_gradient_rect(self.screen, body_rect, body_top, body_bottom, vertical=True)
        pygame.draw.rect(self.screen, (50, 80, 180), body_rect, 2, border_radius=8)
        
        pocket_rect = pygame.Rect(px - 10, py - 30, 8, 10)
        pygame.draw.rect(self.screen, (80, 130, 220), pocket_rect, border_radius=2)
        pygame.draw.rect(self.screen, (60, 100, 180), pocket_rect, 1, border_radius=2)
        
        arm_swing = 5 if anim_offset % 2 == 0 else -5
        arm_color = (90, 140, 240)
        
        left_arm_x = px - 20 + arm_swing
        right_arm_x = px + 15 - arm_swing
        
        left_arm_rect = pygame.Rect(left_arm_x, py - 42, 6, 25)
        right_arm_rect = pygame.Rect(right_arm_x, py - 42, 6, 25)
        
        pygame.draw.rect(self.screen, arm_color, left_arm_rect, border_radius=3)
        pygame.draw.rect(self.screen, arm_color, right_arm_rect, border_radius=3)
        pygame.draw.rect(self.screen, (60, 100, 180), left_arm_rect, 1, border_radius=3)
        pygame.draw.rect(self.screen, (60, 100, 180), right_arm_rect, 1, border_radius=3)
        
        hand_color = (255, 220, 180)
        pygame.draw.ellipse(self.screen, hand_color, (left_arm_x - 1, py - 20, 8, 8))
        pygame.draw.ellipse(self.screen, hand_color, (right_arm_x - 1, py - 20, 8, 8))
        pygame.draw.ellipse(self.screen, (200, 180, 150), (left_arm_x - 1, py - 20, 8, 8), 1)
        pygame.draw.ellipse(self.screen, (200, 180, 150), (right_arm_x - 1, py - 20, 8, 8), 1)
        
        neck_rect = pygame.Rect(px - 6, py - 55, 12, 10)
        pygame.draw.rect(self.screen, (255, 220, 180), neck_rect, border_radius=2)
        pygame.draw.rect(self.screen, (200, 180, 150), neck_rect, 1, border_radius=2)
        
        head_rect = pygame.Rect(px - 14, py - 80, 28, 28)
        pygame.draw.ellipse(self.screen, (255, 220, 180), head_rect)
        pygame.draw.ellipse(self.screen, (200, 180, 150), head_rect, 2)
        
        hair_color = (70, 50, 30)
        hair_rect = pygame.Rect(px - 16, py - 90, 32, 16)
        pygame.draw.ellipse(self.screen, hair_color, hair_rect)
        pygame.draw.rect(self.screen, hair_color, (px - 14, py - 85, 28, 10))
        
        if self.player_facing == 'right':
            bang_rect = pygame.Rect(px + 2, py - 85, 10, 8)
        else:
            bang_rect = pygame.Rect(px - 12, py - 85, 10, 8)
        pygame.draw.ellipse(self.screen, hair_color, bang_rect)
        
        eye_offset = 5 if self.player_facing == 'right' else -5
        eye_y = py - 72
        
        eye_white_rect = pygame.Rect(px + eye_offset - 4, eye_y - 2, 8, 6)
        pygame.draw.ellipse(self.screen, (255, 255, 255), eye_white_rect)
        pygame.draw.ellipse(self.screen, (200, 200, 200), eye_white_rect, 1)
        
        pupil_offset = 1 if self.player_facing == 'right' else -1
        pygame.draw.circle(self.screen, (40, 40, 60), (px + eye_offset + pupil_offset, eye_y + 1), 2)
        
        highlight_rect = pygame.Rect(px + eye_offset - 2, eye_y - 1, 2, 2)
        pygame.draw.rect(self.screen, (255, 255, 255), highlight_rect)
        
        mouth_y = py - 63
        mouth_color = (180, 120, 100)
        
        if is_moving:
            pygame.draw.ellipse(self.screen, mouth_color, (px + eye_offset - 3, mouth_y, 6, 3))
        else:
            pygame.draw.arc(self.screen, mouth_color, (px + eye_offset - 4, mouth_y - 2, 8, 6), 
                           math.radians(180), math.radians(360), 1)
        
        eyebrow_y = py - 78
        eyebrow_color = (50, 40, 30)
        if self.player_facing == 'right':
            pygame.draw.line(self.screen, eyebrow_color, (px + 2, eyebrow_y), (px + 10, eyebrow_y - 1), 2)
        else:
            pygame.draw.line(self.screen, eyebrow_color, (px - 10, eyebrow_y), (px - 2, eyebrow_y - 1), 2)
    
    def _render_room_name(self):
        """Render the room name at the top."""
        name_text = self.fonts['medium'].render(self.room_name.upper(), True, (255, 215, 0))
        name_rect = name_text.get_rect(centerx=SCREEN_WIDTH // 2, y=120)
        
        bg_rect = name_rect.inflate(20, 10)
        bg_surface = pygame.Surface((bg_rect.width, bg_rect.height), pygame.SRCALPHA)
        bg_surface.fill((0, 0, 0, 150))
        self.screen.blit(bg_surface, bg_rect)
        
        self.screen.blit(name_text, name_rect)
    
    def _render_message(self):
        """Render a message to the player."""
        alpha = min(255, self.message_timer)
        message_surface = self.fonts['medium'].render(self.message, True, WHITE)
        message_surface.set_alpha(alpha)
        
        bg_rect = message_surface.get_rect(centerx=SCREEN_WIDTH // 2, y=SCREEN_HEIGHT - 100)
        bg_rect.inflate_ip(40, 20)
        
        bg_surface = pygame.Surface((bg_rect.width, bg_rect.height), pygame.SRCALPHA)
        bg_surface.fill((0, 0, 0, 200))
        bg_surface.set_alpha(alpha)
        self.screen.blit(bg_surface, bg_rect)
        
        message_rect = message_surface.get_rect(center=bg_rect.center)
        self.screen.blit(message_surface, message_rect)
    
    def get_hint_situation(self):
        """Get the current situation for hint system."""
        return 'general'
