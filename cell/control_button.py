#!/usr/bin/env python3
import time

from xdg import IconTheme

from .cell import Cell
from ..flag import Fill


class ControlButton(Cell):
    """..."""
    def __init__(self,
            desktop: str,
            icon_base: str = '', icon_hover: str = '', icon_pressed: str = '',
            *args, **kwargs) -> None:
        """..."""
        super().__init__(fill=Fill.NONE, *args, **kwargs)
        self._type_class = 'ControlButton'
        self._invalidate_item = None

        self._desktop = desktop
        self._icon_base_path = icon_base
        self._icon_hover_path = icon_hover
        self._icon_pressed_path = icon_pressed

        width, height, icon_w, icon_h = 22, 22, 18, 18
        if 'windows' in desktop or 'glitch' in desktop:
            width, height, icon_w, icon_h = 46, 29, 46, 29

        self.width = width
        self.height = height
        self._base_width = width
        self._base_height = height
        self._elided = None

        self._resize_width = 0
        self._resize_height = 0

        self._icon_x = 0
        self._icon_y = 0
        self._icon_w = icon_w
        self._icon_h = icon_h

        self._tt_icon_base = None
        self._tt_icon_hover = None
        self._tt_icon_pressed = None
        
        self._tt_base = None
        self._tt_hover = None
        self._tt_pressed = None

        self._tt_width = 0
        self._tt_height = 0

        self._need_rebuild = False
        self._log_rebuild = False
    
    def __repr__(self) -> str:
        return f'{self.__class__.__name__}(text="{self._icon_base_path}")'
    
    def __str__(self) -> str:
        return f'{self.__class__.__name__}("{self._icon_base_path}")'
    
    @property
    def icon_name(self) -> str:
        """..."""
        return self._icon_base_path
    
    @icon_name.setter
    def icon_name(self, icon_name: str) -> None:
        self._icon_base_path = icon_name
        self._invalidate_item = 'TEXT'
        self._invalidate()
    
    def _apply_textures(self) -> None:
        
        if self._state.value == 'BASE':
            self._drawer.apply_texture(
                self._tt_base,
                int(self._x), int(self._y), int(self.width), int(self.height))
            
            self._drawer.apply_texture(
                self._tt_icon_base,
                self._icon_x, self._icon_y, self._icon_w, self._icon_h)

        elif self._state.value == 'HOVER':
            if not self._tt_hover:
                self._draw_background_textures(state='HOVER')
                self._draw_icon_textures(state='HOVER')
            
            self._drawer.apply_texture(
                self._tt_hover,
                int(self._x), int(self._y), int(self.width), int(self.height))
            
            self._drawer.apply_texture(
                self._tt_icon_hover,
                self._icon_x, self._icon_y, self._icon_w, self._icon_h)
        
        elif self._state.value == 'PRESSED':
            if not self._tt_pressed:
                self._draw_background_textures(state='PRESSED')
                self._draw_icon_textures(state='PRESSED')
            
            self._drawer.apply_texture(
                self._tt_pressed,
                int(self._x), int(self._y), int(self.width), int(self.height))
            
            self._drawer.apply_texture(
                self._tt_icon_pressed,
                self._icon_x, self._icon_y, self._icon_w, self._icon_h)

    def _draw(self, mode: str = None) -> None:
        if not self._dirty: return

        if mode == 'UNIT' and self._invalidate_item:
            self._draw_icon_textures(state='BASE')
            self._draw_icon_textures(state='HOVER')
            self._draw_icon_textures(state='PRESSED')
            self._invalidate_item = None
            self._need_rebuild = True
            
        elif mode == 'REBUILD':
            self._need_rebuild = False
            self._set_state('BASE')

            self._tt_base = self._drawer.reset_texture(self._tt_base)
            self._tt_hover = self._drawer.reset_texture(self._tt_hover)
            self._tt_pressed = self._drawer.reset_texture(self._tt_pressed)

            self._draw_background_textures(state='BASE')
            self._draw_icon_textures(state='BASE')

            self._resize_width = 0
            self._resize_height = 0
        
        elif mode in ('RESIZE', 'POSITION'):
            if mode == 'POSITION': self._need_rebuild = True
            
            if not self._resize_height:
                self._resize_width = int(self.width)
                self._resize_height = int(self.height)

            self._drawer.apply_texture(
                self._tt_base, int(self._x), int(self._y),
                self._resize_width, self._resize_height)
            
            self._icon_x = self._x + (self.width//2)-(self._icon_w//2)
            self._icon_y = self._y + (self.height//2)-(self._icon_h//2)

            self._drawer.apply_texture(
                self._tt_icon_base,
                self._icon_x, self._icon_y, self._icon_w, self._icon_h)
            return
        
        self._apply_textures()
    
    def _draw_background_textures(self, state: str) -> None:
        self._tt_width = int(self.width)
        self._tt_height = int(self.height)

        if state == 'BASE':
            self._tt_base = self._drawer.texture(self._tt_base,
                self._tt_width, self._tt_height, self._draw_rects, 'BASE')
            if self._log_rebuild: print('BASE bg', self, time.time())
        
        elif state == 'HOVER':
            self._tt_hover = self._drawer.texture(self._tt_hover,
                self._tt_width, self._tt_height, self._draw_rects, 'HOVER')
            if self._log_rebuild: print('HOVER bg', self, time.time())
        
        elif state == 'PRESSED':
            self._tt_pressed = self._drawer.texture(self._tt_pressed,
                self._tt_width, self._tt_height, self._draw_rects, 'CLICKED')
            if self._log_rebuild: print('PRESSED bg', self, time.time())
    
    def _draw_icon_textures(self, state: str) -> None:
        padding = self.style['BASE']['padding'] * 2
        width = int(self.width - padding)
        
        if state == 'BASE':
            self._tt_icon_base = self._drawer.icon(
                self._icon_base_path, self._icon_w, self._icon_h)
            if self._log_rebuild: print('BASE text', self, time.time())

        elif state == 'HOVER':
            self._tt_icon_hover = self._drawer.icon(
                self._icon_hover_path, self._icon_w, self._icon_h)
            if self._log_rebuild: print('HOVER text', self, time.time())

        elif state == 'PRESSED':
            self._tt_icon_pressed = self._drawer.icon(
                self._icon_pressed_path, self._icon_w, self._icon_h)
            if self._log_rebuild: print('PRESSED text', self, time.time())

        self._icon_x = self._x + (self.width//2)-(self._icon_w//2)
        self._icon_y = self._y + (self.height//2)-(self._icon_h//2)
    
    def _draw_rects(self, state: str = 'BASE'):
        rd = self.style['BASE']['radius']
        bd = self.style['BASE']['border']
        bg_color = self.style[state]['background-color']
        bd_color = self.style[state]['border-color']
        bd_space = bd * 2

        if bd: self._drawer.rect(0, 0, self.width, self.height, bd_color, rd)
        r = rd[0] - bd, rd[1] - bd, rd[2] - bd, rd[3] - bd
        self._drawer.rect(
            bd, bd, self.width - bd_space, self.height - bd_space, bg_color, r)
