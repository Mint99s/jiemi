#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Game Configuration
Contains all constants and configuration settings for the escape room game.
"""

# Screen settings
SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 800
FPS = 60
TITLE = "Mystery Manor - Escape Room"

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)
LIGHT_GRAY = (200, 200, 200)
DARK_GRAY = (64, 64, 64)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
PURPLE = (128, 0, 128)
ORANGE = (255, 165, 0)
PINK = (255, 192, 203)
BROWN = (139, 69, 19)
GOLD = (255, 215, 0)
DARK_BLUE = (30, 30, 80)
DARK_PURPLE = (50, 20, 80)

# Room colors
ROOM_COLORS = {
    'room1': (80, 60, 40),      # Brownish - Living Room
    'room2': (40, 60, 80),      # Bluish - Study Room
    'room3': (60, 80, 40),      # Greenish - Kitchen
    'room4': (80, 40, 60),      # Reddish - Bedroom
    'room5': (40, 40, 60)       # Dark - Basement
}

# Button colors
BUTTON_COLOR = (100, 100, 150)
BUTTON_HOVER = (150, 150, 200)
BUTTON_CLICK = (80, 80, 120)

# Inventory
INVENTORY_SIZE = 12
INVENTORY_SLOT_SIZE = 60
INVENTORY_MARGIN = 10

# Timer settings
INITIAL_TIME = 600  # 10 minutes in seconds

# Hint settings
MAX_HINTS = 3
HINT_COOLDOWN = 30  # seconds

# Asset paths
ASSETS_DIR = "assets"
IMAGES_DIR = f"{ASSETS_DIR}/images"
ROOMS_DIR = f"{IMAGES_DIR}/rooms"
ITEMS_DIR = f"{IMAGES_DIR}/items"
FURNITURE_DIR = f"{IMAGES_DIR}/furniture"
UI_DIR = f"{IMAGES_DIR}/ui"

# Item definitions
ITEMS = {
    'key_bronze': {
        'name': 'Bronze Key',
        'description': 'A small bronze key, possibly for a cabinet.',
        'combinable': []
    },
    'key_silver': {
        'name': 'Silver Key',
        'description': 'A shiny silver key, looks important.',
        'combinable': []
    },
    'key_gold': {
        'name': 'Golden Key',
        'description': 'A magnificent golden key, the final one.',
        'combinable': []
    },
    'note1': {
        'name': 'Torn Note (1/3)',
        'description': 'A torn piece of paper with "7" written on it.',
        'combinable': ['note2', 'note3']
    },
    'note2': {
        'name': 'Torn Note (2/3)',
        'description': 'A torn piece of paper with "4" written on it.',
        'combinable': ['note1', 'note3']
    },
    'note3': {
        'name': 'Torn Note (3/3)',
        'description': 'A torn piece of paper with "2" written on it.',
        'combinable': ['note1', 'note2']
    },
    'complete_note': {
        'name': 'Complete Note',
        'description': 'The combined notes show: 7-4-2, the safe combination!',
        'combinable': []
    },
    'flashlight': {
        'name': 'Flashlight',
        'description': 'A flashlight, but it needs batteries.',
        'combinable': ['batteries']
    },
    'batteries': {
        'name': 'Batteries',
        'description': 'A pair of AA batteries.',
        'combinable': ['flashlight']
    },
    'working_flashlight': {
        'name': 'Working Flashlight',
        'description': 'A working flashlight that can illuminate dark areas.',
        'combinable': []
    },
    'crowbar': {
        'name': 'Crowbar',
        'description': 'A heavy-duty crowbar for prying things open.',
        'combinable': []
    },
    'rope': {
        'name': 'Rope',
        'description': 'A sturdy rope, about 10 feet long.',
        'combinable': ['hook']
    },
    'hook': {
        'name': 'Metal Hook',
        'description': 'A sharp metal hook.',
        'combinable': ['rope']
    },
    'grappling_hook': {
        'name': 'Grappling Hook',
        'description': 'A rope with a hook attached, perfect for climbing.',
        'combinable': []
    },
    'magnifier': {
        'name': 'Magnifying Glass',
        'description': 'A magnifying glass for examining small details.',
        'combinable': []
    },
    'map_piece1': {
        'name': 'Map Piece (1/2)',
        'description': 'A piece of an old map showing the west wing.',
        'combinable': ['map_piece2']
    },
    'map_piece2': {
        'name': 'Map Piece (2/2)',
        'description': 'A piece of an old map showing the east wing.',
        'combinable': ['map_piece1']
    },
    'complete_map': {
        'name': 'Complete Map',
        'description': 'The complete map shows a secret passage to the exit!',
        'combinable': []
    },
    'journal_page': {
        'name': 'Journal Page',
        'description': 'A page from the owner\'s journal: "The colors reveal all - Red first, then Blue, finally Green."',
        'combinable': []
    },
    'symbol_card': {
        'name': 'Symbol Card',
        'description': 'A card with symbols: ★ ○ △ □',
        'combinable': []
    }
}

# Combination recipes
COMBINATIONS = {
    ('note1', 'note2', 'note3'): 'complete_note',
    ('flashlight', 'batteries'): 'working_flashlight',
    ('rope', 'hook'): 'grappling_hook',
    ('map_piece1', 'map_piece2'): 'complete_map'
}

# Puzzle definitions
PUZZLES = {
    'safe_combination': {
        'type': 'number',
        'solution': '742',
        'description': 'Enter the 3-digit combination',
        'reward': 'key_silver'
    },
    'color_sequence': {
        'type': 'color',
        'solution': ['red', 'blue', 'green'],
        'description': 'Press the colors in the correct order',
        'reward': 'map_piece1'
    },
    'pattern_match': {
        'type': 'pattern',
        'solution': ['star', 'circle', 'triangle', 'square'],
        'description': 'Arrange the symbols in the correct order',
        'reward': 'journal_page'
    },
    'door_lock': {
        'type': 'key',
        'required_key': 'key_bronze',
        'description': 'This door needs a bronze key',
        'unlocks': 'room2'
    },
    'study_door': {
        'type': 'key',
        'required_key': 'key_silver',
        'description': 'This door needs a silver key',
        'unlocks': 'room3'
    },
    'final_door': {
        'type': 'key',
        'required_key': 'key_gold',
        'description': 'The final exit door needs a golden key',
        'unlocks': 'exit'
    }
}
