#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Game State Management
Manages the game states and transitions between them.
"""

from enum import Enum, auto

class GameState(Enum):
    """Enumeration of all possible game states."""
    MAIN_MENU = auto()
    INTRO = auto()
    ROOM_1 = auto()      # Living Room
    ROOM_2 = auto()      # Study Room
    ROOM_3 = auto()      # Kitchen
    ROOM_4 = auto()      # Bedroom
    ROOM_5 = auto()      # Basement
    PUZZLE = auto()
    INVENTORY = auto()
    GOOD_ENDING = auto()
    BAD_ENDING = auto()
    TRUE_ENDING = auto()

class GameStateManager:
    """Manages the current game state and provides state transition logic."""
    
    def __init__(self):
        """Initialize the state manager."""
        self._current_state = GameState.MAIN_MENU
        self._previous_state = None
    
    def set_state(self, new_state: GameState):
        """
        Set the current game state.
        
        Args:
            new_state: The new game state to set.
        """
        self._previous_state = self._current_state
        self._current_state = new_state
    
    def get_current_state(self) -> GameState:
        """
        Get the current game state.
        
        Returns:
            The current game state.
        """
        return self._current_state
    
    def get_previous_state(self) -> GameState:
        """
        Get the previous game state.
        
        Returns:
            The previous game state.
        """
        return self._previous_state
    
    def go_to_previous(self):
        """Return to the previous state."""
        if self._previous_state:
            temp = self._current_state
            self._current_state = self._previous_state
            self._previous_state = temp
    
    def is_in_room(self) -> bool:
        """
        Check if the current state is a room state.
        
        Returns:
            True if current state is a room, False otherwise.
        """
        room_states = [
            GameState.ROOM_1,
            GameState.ROOM_2,
            GameState.ROOM_3,
            GameState.ROOM_4,
            GameState.ROOM_5
        ]
        return self._current_state in room_states
    
    def get_room_number(self) -> int:
        """
        Get the current room number.
        
        Returns:
            The room number (1-5) or 0 if not in a room.
        """
        room_map = {
            GameState.ROOM_1: 1,
            GameState.ROOM_2: 2,
            GameState.ROOM_3: 3,
            GameState.ROOM_4: 4,
            GameState.ROOM_5: 5
        }
        return room_map.get(self._current_state, 0)
    
    def is_ending(self) -> bool:
        """
        Check if the current state is an ending state.
        
        Returns:
            True if current state is an ending, False otherwise.
        """
        ending_states = [
            GameState.GOOD_ENDING,
            GameState.BAD_ENDING,
            GameState.TRUE_ENDING
        ]
        return self._current_state in ending_states
