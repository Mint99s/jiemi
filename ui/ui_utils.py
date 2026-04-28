#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
UI Utilities
Provides helper functions for creating beautiful UI elements.
"""

import pygame
import math

def draw_gradient_rect(surface, rect, start_color, end_color, vertical=True):
    """
    Draw a rectangle with gradient color.
    
    Args:
        surface: Pygame surface to draw on
        rect: Rectangle area (pygame.Rect)
        start_color: Starting RGB color
        end_color: Ending RGB color
        vertical: True for vertical gradient, False for horizontal
    """
    rect = pygame.Rect(rect)
    
    if vertical:
        height = rect.height
        for y in range(height):
            ratio = y / height
            color = (
                int(start_color[0] * (1 - ratio) + end_color[0] * ratio),
                int(start_color[1] * (1 - ratio) + end_color[1] * ratio),
                int(start_color[2] * (1 - ratio) + end_color[2] * ratio)
            )
            pygame.draw.line(surface, color, (rect.left, rect.top + y), (rect.right - 1, rect.top + y))
    else:
        width = rect.width
        for x in range(width):
            ratio = x / width
            color = (
                int(start_color[0] * (1 - ratio) + end_color[0] * ratio),
                int(start_color[1] * (1 - ratio) + end_color[1] * ratio),
                int(start_color[2] * (1 - ratio) + end_color[2] * ratio)
            )
            pygame.draw.line(surface, color, (rect.left + x, rect.top), (rect.left + x, rect.bottom - 1))

def draw_rounded_rect(surface, rect, color, radius=10, border_width=0, border_color=None):
    """
    Draw a rounded rectangle with optional border.
    
    Args:
        surface: Pygame surface to draw on
        rect: Rectangle area
        color: Fill color
        radius: Corner radius
        border_width: Border width (0 for no border)
        border_color: Border color
    """
    rect = pygame.Rect(rect)
    
    shape_surf = pygame.Surface(rect.size, pygame.SRCALPHA)
    
    pygame.draw.rect(shape_surf, color, (radius, 0, rect.width - 2*radius, rect.height))
    pygame.draw.rect(shape_surf, color, (0, radius, rect.width, rect.height - 2*radius))
    pygame.draw.circle(shape_surf, color, (radius, radius), radius)
    pygame.draw.circle(shape_surf, color, (rect.width - radius, radius), radius)
    pygame.draw.circle(shape_surf, color, (radius, rect.height - radius), radius)
    pygame.draw.circle(shape_surf, color, (rect.width - radius, rect.height - radius), radius)
    
    surface.blit(shape_surf, rect.topleft)
    
    if border_width > 0 and border_color:
        border_surf = pygame.Surface((rect.width + 2*border_width, rect.height + 2*border_width), pygame.SRCALPHA)
        border_rect = pygame.Rect(border_width, border_width, rect.width, rect.height)
        
        pygame.draw.rect(border_surf, border_color, (border_width + radius, border_width, border_rect.width - 2*radius, border_rect.height))
        pygame.draw.rect(border_surf, border_color, (border_width, border_width + radius, border_rect.width, border_rect.height - 2*radius))
        pygame.draw.circle(border_surf, border_color, (border_width + radius, border_width + radius), radius)
        pygame.draw.circle(border_surf, border_color, (border_rect.width + border_width - radius, border_width + radius), radius)
        pygame.draw.circle(border_surf, border_color, (border_width + radius, border_rect.height + border_width - radius), radius)
        pygame.draw.circle(border_surf, border_color, (border_rect.width + border_width - radius, border_rect.height + border_width - radius), radius)
        
        inner_surf = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
        inner_surf.fill((0, 0, 0, 0))
        border_surf.blit(inner_surf, (border_width, border_width))
        
        surface.blit(border_surf, (rect.left - border_width, rect.top - border_width))

def draw_glow_effect(surface, rect, glow_color, intensity=50):
    """
    Draw a glow effect around a rectangle.
    
    Args:
        surface: Pygame surface to draw on
        rect: Rectangle area
        glow_color: Color of the glow
        intensity: Intensity of the glow
    """
    glow_size = intensity
    glow_surf = pygame.Surface((rect.width + glow_size*2, rect.height + glow_size*2), pygame.SRCALPHA)
    
    for i in range(glow_size):
        alpha = int(255 * (1 - i / glow_size) * 0.3)
        color = (*glow_color[:3], alpha)
        offset_rect = pygame.Rect(
            glow_size - i,
            glow_size - i,
            rect.width + i*2,
            rect.height + i*2
        )
        pygame.draw.rect(glow_surf, color, offset_rect, border_radius=10 + i//2)
    
    surface.blit(glow_surf, (rect.left - glow_size, rect.top - glow_size))

def draw_shadow(surface, rect, offset=(5, 5), alpha=100):
    """
    Draw a shadow effect for a rectangle.
    
    Args:
        surface: Pygame surface to draw on
        rect: Rectangle area
        offset: Shadow offset (x, y)
        alpha: Transparency of the shadow
    """
    shadow_rect = pygame.Rect(
        rect.left + offset[0],
        rect.top + offset[1],
        rect.width,
        rect.height
    )
    shadow_surf = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
    shadow_surf.fill((0, 0, 0, alpha))
    surface.blit(shadow_surf, shadow_rect.topleft)

def draw_circular_progress(surface, center, radius, progress, color, background_color=(50, 50, 50)):
    """
    Draw a circular progress indicator.
    
    Args:
        surface: Pygame surface to draw on
        center: Center position (x, y)
        radius: Radius of the circle
        progress: Progress value (0.0 to 1.0)
        color: Color of the progress
        background_color: Color of the background circle
    """
    pygame.draw.circle(surface, background_color, center, radius)
    pygame.draw.circle(surface, (30, 30, 30), center, radius - 5)
    
    if progress > 0:
        start_angle = math.radians(-90)
        end_angle = start_angle + math.radians(360 * progress)
        
        points = [center]
        steps = int(360 * progress)
        for i in range(steps + 1):
            angle = start_angle + math.radians(i)
            x = center[0] + int((radius - 3) * math.cos(angle))
            y = center[1] + int((radius - 3) * math.sin(angle))
            points.append((x, y))
        
        if len(points) > 2:
            pygame.draw.polygon(surface, color, points)

def draw_text_with_shadow(surface, text, font, position, color, shadow_color=(0, 0, 0), shadow_offset=(2, 2)):
    """
    Draw text with a shadow effect.
    
    Args:
        surface: Pygame surface to draw on
        text: Text to render
        font: Font to use
        position: Position (x, y)
        color: Text color
        shadow_color: Shadow color
        shadow_offset: Shadow offset (x, y)
    """
    text_surface = font.render(text, True, color)
    shadow_surface = font.render(text, True, shadow_color)
    
    text_rect = text_surface.get_rect(center=position)
    shadow_rect = shadow_surface.get_rect(center=(position[0] + shadow_offset[0], position[1] + shadow_offset[1]))
    
    surface.blit(shadow_surface, shadow_rect)
    surface.blit(text_surface, text_rect)

def create_button_surface(width, height, color, hover_color=None, border_color=(255, 255, 255)):
    """
    Create a button surface with gradient effect.
    
    Args:
        width: Button width
        height: Button height
        color: Button color
        hover_color: Hover color (optional)
        border_color: Border color
        
    Returns:
        Tuple of (normal_surface, hover_surface)
    """
    normal_surf = pygame.Surface((width, height), pygame.SRCALPHA)
    hover_surf = pygame.Surface((width, height), pygame.SRCALPHA)
    
    lighter = tuple(min(255, c + 30) for c in color)
    darker = tuple(max(0, c - 30) for c in color)
    
    draw_gradient_rect(normal_surf, pygame.Rect(0, 0, width, height), lighter, darker, vertical=True)
    draw_rounded_rect(normal_surf, pygame.Rect(0, 0, width, height), (0, 0, 0, 0), radius=10, border_width=2, border_color=border_color)
    
    if hover_color:
        hover_lighter = tuple(min(255, c + 50) for c in hover_color)
        hover_darker = tuple(max(0, c - 10) for c in hover_color)
        draw_gradient_rect(hover_surf, pygame.Rect(0, 0, width, height), hover_lighter, hover_darker, vertical=True)
    else:
        highlight_lighter = tuple(min(255, c + 50) for c in lighter)
        highlight_darker = tuple(max(0, c - 10) for c in darker)
        draw_gradient_rect(hover_surf, pygame.Rect(0, 0, width, height), highlight_lighter, highlight_darker, vertical=True)
    
    draw_rounded_rect(hover_surf, pygame.Rect(0, 0, width, height), (0, 0, 0, 0), radius=10, border_width=3, border_color=(255, 215, 0))
    
    return normal_surf, hover_surf
