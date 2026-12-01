#!/usr/bin/env python3
import time

from PIL import ImageFont
from xdg import IconTheme

from .cell import Cell
from ..flag import Fill


class Button(Cell):
    """..."""
    def __init__(
            self, text: str = '', icon_name: str = 'document-edit',
            width: int = 100, height: int = 32, elided: bool = True,
            fill: Fill = Fill.X, *args, **kwargs) -> None:
        """..."""
        super().__init__(fill=fill, *args, **kwargs)
        self._type_class = 'Button'
        
        self.fill = fill
        self._invalidate_item = None

        self._text = text
        self._icon_name = icon_name
        self.width = width
        self.height = height
        self._elided = elided

        self._resize_width = 0
        self._resize_height = 0

        self._font_name = self.style['BASE']['font']
        self._font = ImageFont.truetype(
            self._font_name, self.style['BASE']['font-size'])
        
        self._txt_x = 0
        self._txt_y = 0
        self._txt_w = 0
        self._txt_h = 0

        self._tt_base = None
        self._tt_base_txt = None
        self._tt_hover = None
        self._tt_hover_txt = None
        self._tt_pressed = None
        self._tt_pressed_txt = None
        
        self._icon_path = IconTheme.getIconPath(
            iconname=self._icon_name,
            size=22,
            theme=self._platform.icon_theme,
            extensions=['png', 'svg', 'xpm'])
        
        if not self._icon_path:
            self._icon_path = (self._platform.style.EmptyIconSymbolic
                if self._platform.is_dark else self._platform.style.EmptyIcon)

        self._icon_x = 0
        self._icon_y = 0
        self._icon_w = 22
        self._icon_h = 22
        self._tt_icon = None
        self._icon_space = 13
        
        self._tt_width = 0
        self._tt_height = 0

        self._need_rebuild = False
        self._log_rebuild = False
    
    def __repr__(self) -> str:
        return f'{self.__class__.__name__}(text="{self._text}")'
    
    def __str__(self) -> str:
        return f'{self.__class__.__name__}("{self._text}")'
    
    @property
    def text(self) -> str:
        """..."""
        return self._text
    
    @text.setter
    def text(self, text: str) -> None:
        self._text = text
        self._invalidate_item = 'TEXT'
        self._invalidate()
    
    def _apply_textures(self) -> None:
        if self._state.value == 'BASE':
            self._drawer.apply_texture(
                self._tt_base,
                int(self._x), int(self._y), int(self.width), int(self.height))
            
            self._drawer.apply_texture(
                self._tt_base_txt,
                self._txt_x, self._txt_y, self._txt_w, self._txt_h)
            
            self._drawer.apply_texture(
                self._tt_icon,
                self._icon_x, self._icon_y, self._icon_w, self._icon_h)

        elif self._state.value == 'HOVER':
            if not self._tt_hover:
                self._draw_background_textures(state='HOVER')
                self._draw_text_textures(state='HOVER')
            
            self._drawer.apply_texture(
                self._tt_hover,
                int(self._x), int(self._y), int(self.width), int(self.height))
            
            self._drawer.apply_texture(
                self._tt_hover_txt,
                self._txt_x, self._txt_y, self._txt_w, self._txt_h)
            
            self._drawer.apply_texture(
                self._tt_icon,
                self._icon_x, self._icon_y, self._icon_w, self._icon_h)
        
        elif self._state.value == 'PRESSED':
            if not self._tt_pressed:
                self._draw_background_textures(state='PRESSED')
                self._draw_text_textures(state='PRESSED')
            
            self._drawer.apply_texture(
                self._tt_pressed,
                int(self._x), int(self._y), int(self.width), int(self.height))
            
            self._drawer.apply_texture(
                self._tt_pressed_txt,
                self._txt_x, self._txt_y, self._txt_w, self._txt_h)
            
            self._drawer.apply_texture(
                self._tt_icon,
                self._icon_x, self._icon_y, self._icon_w, self._icon_h)

    def _draw(self, mode: str = None) -> None:
        if not self._dirty: return

        if self.style['BASE']['font'] != self._font_name:
            self._font_name = self.style['BASE']['font']
            self._font = ImageFont.truetype(
                self._font_name, self.style['BASE']['font-size'])

        if mode == 'UNIT' and self._invalidate_item:
            self._draw_text_textures(state='BASE')
            self._draw_text_textures(state='HOVER')
            self._draw_text_textures(state='PRESSED')
            self._invalidate_item = None
            self._need_rebuild = True
            
        elif mode == 'REBUILD':
            self._need_rebuild = False
            self._set_state('BASE')

            self._tt_base = self._drawer.reset_texture(self._tt_base)
            self._tt_base_txt = self._drawer.reset_texture(self._tt_base_txt)
            self._tt_hover = self._drawer.reset_texture(self._tt_hover)
            self._tt_hover_txt = self._drawer.reset_texture(self._tt_hover_txt)
            self._tt_pressed = self._drawer.reset_texture(self._tt_pressed)
            self._tt_pressed_txt = self._drawer.reset_texture(
                self._tt_pressed_txt)

            self._draw_background_textures(state='BASE')
            self._draw_text_textures(state='BASE')

            self._resize_width = 0
            self._resize_height = 0
        
        elif mode in ('RESIZE', 'POSITION'):
            if mode == 'POSITION': self._need_rebuild = True
            
            if not self._resize_height:
                self._resize_width = int(self.width)
                self._resize_height = int(self.height)
            
            # if self.fill.value == 'X':
            #     self._resize_width = int(self.width)

            self._drawer.apply_texture(
                self._tt_base, int(self._x), int(self._y),
                self._resize_width, self._resize_height)

            self._txt_x = self._x + (self._resize_width//2)-(self._txt_w//2) + self._icon_space
            self._txt_y = self._y + (self._resize_height//2)-(self._txt_h//2)

            self._drawer.apply_texture(
                self._tt_base_txt,
                self._txt_x, self._txt_y, self._txt_w, self._txt_h)
            
            # self._icon_x = self._x + (self.width//2)-(self._icon_w//2)
            # self._icon_y = self._y + (self.height//2)-(self._icon_h//2)

            self._drawer.apply_texture(
                self._tt_icon,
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
    
    def _draw_text_textures(self, state: str) -> None:
        padding = self.style['BASE']['padding'] * 2
        width = int(self.width - padding)

        self._tt_icon = self._drawer.icon(
            self._icon_path, self._icon_w, self._icon_h)
        
        if state == 'BASE':
            self._tt_base_txt, self._txt_w, self._txt_h = self._drawer.font(
                self._text, self._tt_base_txt, self._font,
                self.style['BASE']['font-size'],
                self.style['BASE']['font-color'], self._elided, width)
            if self._log_rebuild: print('BASE text', self, time.time())

        elif state == 'HOVER':
            self._tt_hover_txt, self._txt_w, self._txt_h = self._drawer.font(
                self._text, self._tt_hover_txt, self._font,
                self.style['BASE']['font-size'],
                self.style['HOVER']['font-color'], self._elided, width)
            if self._log_rebuild: print('HOVER text', self, time.time())

        elif state == 'PRESSED':
            self._tt_pressed_txt, self._txt_w, self._txt_h = self._drawer.font(
                self._text, self._tt_pressed_txt, self._font,
                self.style['BASE']['font-size'],
                self.style['CLICKED']['font-color'], self._elided, width)
            if self._log_rebuild: print('PRESSED text', self, time.time())
        
        self._txt_x = self._x + (self.width // 2) - (self._txt_w // 2)
        self._txt_y = self._y + (self.height // 2) - (self._txt_h // 2)

        self._icon_x = self._txt_x - self._icon_space
        self._icon_y = self._y + (self.height//2)-(self._icon_h//2)

        self._txt_x += self._icon_space
    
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
