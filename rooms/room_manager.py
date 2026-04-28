#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Room Manager
Manages all rooms and transitions between them.
"""

import pygame
from config import SCREEN_WIDTH, SCREEN_HEIGHT
from game_state import GameState
from rooms.base_room import BaseRoom, InteractiveObject

class Room1(BaseRoom):
    """Living Room - Starting room."""
    
    def __init__(self, screen, fonts):
        """Initialize the living room."""
        super().__init__(screen, fonts, 'room1', 'Living Room')
        self._setup_room()
    
    def _setup_room(self):
        """Setup all objects in the living room."""
        sofa = InteractiveObject(
            100, 450, 200, 80,
            'Sofa', 'An old-fashioned sofa. Something might be hidden between the cushions.',
            'furniture'
        )
        self.add_object(sofa)
        
        note1_item = InteractiveObject(
            0, 0, 40, 40,
            'note1', 'A torn piece of paper with "7" written on it.',
            'item'
        )
        note1_item.is_visible = False
        sofa.contains_item = note1_item
        
        coffee_table = InteractiveObject(
            450, 500, 150, 60,
            'Coffee Table', 'A wooden coffee table with some magazines on it.',
            'furniture'
        )
        self.add_object(coffee_table)
        
        note2_item = InteractiveObject(
            0, 0, 40, 40,
            'note2', 'A torn piece of paper with "4" written on it.',
            'item'
        )
        coffee_table.contains_item = note2_item
        
        bookshelf = InteractiveObject(
            800, 300, 180, 250,
            'Bookshelf', 'A dusty bookshelf with many old books. One book looks different...',
            'furniture'
        )
        self.add_object(bookshelf)
        
        bronze_key = InteractiveObject(
            0, 0, 40, 40,
            'key_bronze', 'A small bronze key, possibly for a cabinet.',
            'item'
        )
        bookshelf.contains_item = bronze_key
        
        desk = InteractiveObject(
            550, 320, 150, 120,
            'Desk', 'A small desk with a locked drawer.',
            'furniture'
        )
        self.add_object(desk)
        
        drawer = InteractiveObject(
            570, 380, 110, 50,
            'Desk Drawer', 'A locked drawer. It needs a key.',
            'furniture'
        )
        drawer.is_locked = True
        drawer.required_key = 'key_bronze'
        note3_item = InteractiveObject(
            0, 0, 40, 40,
            'note3', 'A torn piece of paper with "2" written on it.',
            'item'
        )
        drawer.contains_item = note3_item
        self.add_object(drawer)
        
        safe = InteractiveObject(
            900, 500, 100, 80,
            'Wall Safe', 'A small safe embedded in the wall. It needs a 3-digit combination.',
            'safe'
        )
        safe.puzzle_data = {
            'type': 'number',
            'solution': '742',
            'description': 'Enter the 3-digit combination'
        }
        silver_key = InteractiveObject(
            0, 0, 40, 40,
            'key_silver', 'A shiny silver key, looks important.',
            'item'
        )
        safe.contains_item = silver_key
        self.add_object(safe)
        
        self.add_door(
            0, 320, 60, 180,
            GameState.ROOM_2,
            'Door to Study',
            is_locked=True,
            required_key='key_silver'
        )
        
        self.add_door(
            SCREEN_WIDTH - 60, 320, 60, 180,
            GameState.ROOM_3,
            'Door to Kitchen',
            is_locked=False
        )
        
        self.player_x = 600
        self.player_y = 600
        self.player_target_x = self.player_x
        self.player_target_y = self.player_y

class Room2(BaseRoom):
    """Study Room - Contains color puzzle and journal."""
    
    def __init__(self, screen, fonts):
        """Initialize the study room."""
        super().__init__(screen, fonts, 'room2', 'Study Room')
        self._setup_room()
    
    def _setup_room(self):
        """Setup all objects in the study room."""
        large_desk = InteractiveObject(
            400, 400, 300, 120,
            'Large Desk', 'A magnificent oak desk covered with papers and books.',
            'furniture'
        )
        self.add_object(large_desk)
        
        journal_item = InteractiveObject(
            0, 0, 40, 40,
            'journal_page', 'A page from the owner\'s journal: "The colors reveal all - Red first, then Blue, finally Green."',
            'item'
        )
        large_desk.contains_item = journal_item
        
        bookcase = InteractiveObject(
            100, 300, 200, 250,
            'Bookcase', 'A tall bookcase filled with leather-bound books.',
            'furniture'
        )
        self.add_object(bookcase)
        
        flashlight_item = InteractiveObject(
            0, 0, 40, 40,
            'flashlight', 'A flashlight, but it needs batteries.',
            'item'
        )
        bookcase.contains_item = flashlight_item
        
        color_puzzle = InteractiveObject(
            700, 350, 200, 150,
            'Color Panel', 'A mysterious panel with colored buttons. The journal might have a clue.',
            'puzzle'
        )
        color_puzzle.puzzle_data = {
            'type': 'color',
            'solution': ['red', 'blue', 'green'],
            'description': 'Press the colors in the correct order',
            'reward': 'map_piece1'
        }
        self.add_object(color_puzzle)
        
        cabinet = InteractiveObject(
            850, 280, 120, 220,
            'Display Cabinet', 'A glass cabinet with various curiosities inside.',
            'furniture'
        )
        self.add_object(cabinet)
        
        batteries_item = InteractiveObject(
            0, 0, 40, 40,
            'batteries', 'A pair of AA batteries.',
            'item'
        )
        cabinet.contains_item = batteries_item
        
        self.add_door(
            0, 320, 60, 180,
            GameState.ROOM_1,
            'Door to Living Room',
            is_locked=False
        )
        
        self.add_door(
            SCREEN_WIDTH - 60, 320, 60, 180,
            GameState.ROOM_4,
            'Door to Bedroom',
            is_locked=False
        )
        
        self.player_x = 600
        self.player_y = 600
        self.player_target_x = self.player_x
        self.player_target_y = self.player_y

class Room3(BaseRoom):
    """Kitchen - Contains drawers and hidden items."""
    
    def __init__(self, screen, fonts):
        """Initialize the kitchen."""
        super().__init__(screen, fonts, 'room3', 'Kitchen')
        self._setup_room()
    
    def _setup_room(self):
        """Setup all objects in the kitchen."""
        kitchen_counter = InteractiveObject(
            200, 380, 400, 100,
            'Kitchen Counter', 'A marble countertop with a sink and various utensils.',
            'furniture'
        )
        self.add_object(kitchen_counter)
        
        rope_item = InteractiveObject(
            0, 0, 40, 40,
            'rope', 'A sturdy rope, about 10 feet long.',
            'item'
        )
        kitchen_counter.contains_item = rope_item
        
        drawers_unit = InteractiveObject(
            650, 380, 180, 150,
            'Kitchen Drawers', 'A set of kitchen drawers. One might contain something useful.',
            'furniture'
        )
        self.add_object(drawers_unit)
        
        hook_item = InteractiveObject(
            0, 0, 40, 40,
            'hook', 'A sharp metal hook.',
            'item'
        )
        drawers_unit.contains_item = hook_item
        
        refrigerator = InteractiveObject(
            850, 350, 120, 200,
            'Refrigerator', 'An old-fashioned refrigerator. It might be cold inside...',
            'furniture'
        )
        self.add_object(refrigerator)
        
        map_piece2_item = InteractiveObject(
            0, 0, 40, 40,
            'map_piece2', 'A piece of an old map showing the east wing.',
            'item'
        )
        refrigerator.contains_item = map_piece2_item
        
        pattern_puzzle = InteractiveObject(
            100, 350, 150, 150,
            'Symbol Box', 'A decorated box with symbols on it. Something about stars and circles...',
            'puzzle'
        )
        pattern_puzzle.puzzle_data = {
            'type': 'pattern',
            'solution': ['star', 'circle', 'triangle', 'square'],
            'description': 'Arrange the symbols in the correct order',
            'reward': 'symbol_card'
        }
        self.add_object(pattern_puzzle)
        
        self.add_door(
            0, 320, 60, 180,
            GameState.ROOM_1,
            'Door to Living Room',
            is_locked=False
        )
        
        self.add_door(
            SCREEN_WIDTH - 60, 320, 60, 180,
            GameState.ROOM_5,
            'Stairs to Basement',
            is_locked=False
        )
        
        self.player_x = 500
        self.player_y = 600
        self.player_target_x = self.player_x
        self.player_target_y = self.player_y

class Room4(BaseRoom):
    """Bedroom - Contains bed, nightstand, and final clues."""
    
    def __init__(self, screen, fonts):
        """Initialize the bedroom."""
        super().__init__(screen, fonts, 'room4', 'Bedroom')
        self._setup_room()
    
    def _setup_room(self):
        """Setup all objects in the bedroom."""
        bed = InteractiveObject(
            400, 420, 350, 150,
            'Four-Poster Bed', 'A large four-poster bed with velvet curtains.',
            'furniture'
        )
        self.add_object(bed)
        
        magnifier_item = InteractiveObject(
            0, 0, 40, 40,
            'magnifier', 'A magnifying glass for examining small details.',
            'item'
        )
        bed.contains_item = magnifier_item
        
        nightstand = InteractiveObject(
            300, 450, 80, 100,
            'Nightstand', 'A wooden nightstand next to the bed.',
            'furniture'
        )
        self.add_object(nightstand)
        
        crowbar_item = InteractiveObject(
            0, 0, 40, 40,
            'crowbar', 'A heavy-duty crowbar for prying things open.',
            'item'
        )
        nightstand.contains_item = crowbar_item
        
        dresser = InteractiveObject(
            750, 380, 150, 180,
            'Dresser', 'A large dresser with a mirror. The bottom drawer is stuck.',
            'furniture'
        )
        self.add_object(dresser)
        
        gold_key = InteractiveObject(
            0, 0, 40, 40,
            'key_gold', 'A magnificent golden key, the final one.',
            'item'
        )
        dresser.contains_item = gold_key
        
        wardrobe = InteractiveObject(
            100, 350, 150, 200,
            'Wardrobe', 'A large wardrobe filled with old clothes.',
            'furniture'
        )
        self.add_object(wardrobe)
        
        map_piece1_item = InteractiveObject(
            0, 0, 40, 40,
            'map_piece1', 'A piece of an old map showing the west wing.',
            'item'
        )
        wardrobe.contains_item = map_piece1_item
        
        final_door = InteractiveObject(
            SCREEN_WIDTH - 80, 300, 80, 200,
            'Final Exit', 'The main exit door. It needs a golden key.',
            'door'
        )
        final_door.target_room = GameState.GOOD_ENDING
        final_door.is_locked = True
        final_door.required_key = 'key_gold'
        self.doors.append(final_door)
        self.add_object(final_door)
        
        self.add_door(
            0, 320, 60, 180,
            GameState.ROOM_2,
            'Door to Study',
            is_locked=False
        )
        
        self.player_x = 500
        self.player_y = 600
        self.player_target_x = self.player_x
        self.player_target_y = self.player_y

class Room5(BaseRoom):
    """Basement - Dark room requiring flashlight, contains final puzzles."""
    
    def __init__(self, screen, fonts):
        """Initialize the basement."""
        super().__init__(screen, fonts, 'room5', 'Basement')
        self.is_lit = False
        self._setup_room()
    
    def _setup_room(self):
        """Setup all objects in the basement."""
        boxes = InteractiveObject(
            200, 450, 150, 100,
            'Storage Boxes', 'Stacks of old cardboard boxes. They might contain something.',
            'furniture'
        )
        self.add_object(boxes)
        
        self.add_door(
            0, 320, 60, 180,
            GameState.ROOM_3,
            'Stairs Up',
            is_locked=False
        )
        
        self.player_x = 300
        self.player_y = 600
        self.player_target_x = self.player_x
        self.player_target_y = self.player_y
    
    def update(self, inventory, hint_system):
        """Update basement state, checking for flashlight."""
        super().update(inventory, hint_system)
        
        if inventory.has_item('working_flashlight'):
            self.is_lit = True
        elif inventory.has_item('flashlight') and inventory.has_item('batteries'):
            pass
        else:
            self.is_lit = False
    
    def render(self):
        """Render the basement with darkness effect."""
        super().render()
        
        if not self.is_lit:
            darkness = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            darkness.fill((0, 0, 0, 200))
            
            pygame.draw.circle(
                darkness, (0, 0, 0, 100),
                (int(self.player_x), int(self.player_y)), 100
            )
            
            self.screen.blit(darkness, (0, 0))
            
            hint_text = self.fonts['medium'].render("It's too dark... You need a working flashlight.", True, (200, 200, 200))
            hint_rect = hint_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            self.screen.blit(hint_text, hint_rect)

class RoomManager:
    """Manages all rooms and transitions between them."""
    
    def __init__(self, screen, fonts):
        """
        Initialize the room manager.
        
        Args:
            screen: Pygame screen surface
            fonts: Dictionary of fonts
        """
        self.screen = screen
        self.fonts = fonts
        
        self.rooms = {
            GameState.ROOM_1: Room1(screen, fonts),
            GameState.ROOM_2: Room2(screen, fonts),
            GameState.ROOM_3: Room3(screen, fonts),
            GameState.ROOM_4: Room4(screen, fonts),
            GameState.ROOM_5: Room5(screen, fonts)
        }
        
        self.current_room = None
        self.current_state = None
        self.game_complete = False
    
    def set_current_room(self, game_state):
        """
        Set the current room based on game state.
        
        Args:
            game_state: GameState enum value
        """
        if game_state in self.rooms:
            if self.current_state != game_state:
                self.current_state = game_state
                self.current_room = self.rooms[game_state]
                self.current_room.is_visited = True
    
    def handle_event(self, event, inventory, puzzle_manager):
        """
        Handle events for the current room.
        
        Args:
            event: Pygame event
            inventory: Inventory system
            puzzle_manager: Puzzle manager
            
        Returns:
            GameState to transition to, or None
        """
        if self.current_room:
            result = self.current_room.handle_event(event, inventory, puzzle_manager)
            return result
        return None
    
    def update(self, inventory, hint_system):
        """
        Update the current room.
        
        Args:
            inventory: Inventory system
            hint_system: Hint system
        """
        if self.current_room:
            self.current_room.update(inventory, hint_system)
    
    def render(self):
        """Render the current room."""
        if self.current_room:
            self.current_room.render()
    
    def is_game_complete(self):
        """
        Check if the game is complete.
        
        Returns:
            True if game is complete, False otherwise
        """
        return self.game_complete
    
    def get_current_room_id(self):
        """
        Get the current room ID for hints.
        
        Returns:
            Room ID string
        """
        if self.current_room:
            return self.current_room.room_id
        return 'room1'
