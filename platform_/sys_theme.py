#!/usr/bin/env python3
import os
from pathlib import Path

from ..tools import color


class SysTheme(object):
    """..."""
    def __init__(
            self, desktop: str, theme: str, dark: bool, accent: str,
            kde_globals, lxqt_conf) -> None:
        self._desktop = desktop
        self._theme = theme
        self._dark = dark
        self.accent_color = accent
        self._kde_globals = kde_globals
        self._lxqt_conf = lxqt_conf
        self._symbolic = ''

        # Needs to have this order. The settings below need the settings above.
        if self._desktop == 'cinnamon':
            self._cinnamon_app_frame()
            self._cinnamon_frame()
            self._cinnamon_label()
            self._cinnamon_button()
            self._cinnamon_tool_button()
        elif self._desktop == 'lxqt':
            self._lxqt_app_frame()
            self._plasma_frame()
            self._plasma_label()
            self._lxqt_button()
            self._cinnamon_tool_button()
        elif self._desktop == 'pantheon':
            self._pantheon_app_frame()
            self._plasma_frame()
            self._plasma_label()
            self._pantheon_button()
            self._cinnamon_tool_button()
        elif self._desktop == 'plasma':
            self._plasma_app_frame()
            self._plasma_frame()
            self._plasma_label()
            self._plasma_button()
            self._plasma_tool_button()
        elif 'windows' in self._desktop:
            self._windows11_app_frame()
            self._plasma_frame()
            self._plasma_label()
            self._glitch_button()
            self._cinnamon_tool_button()
        else:
            self._glitch_app_frame()
            self._plasma_frame()
            self._plasma_label()
            self._glitch_button()
            self._cinnamon_tool_button()

    def _cinnamon_app_frame(self) -> None:
        if self._dark:
            self.app_frame_fg = (204, 204, 204, 255)
            self.app_frame_bg = (34, 34, 38, 255)
            self.app_frame_bd = (17, 17, 17, 255)
        else:
            self.app_frame_fg = (51, 51, 51, 255)
            self.app_frame_bg = (235, 235, 237, 255)
            self.app_frame_bd = (170, 170, 170, 255)

        self.app_frame_rd = '8, 8, 0, 0'

        # Inactive
        self.app_frame_in_fg = self.app_frame_fg
        self.app_frame_in_bg = self.app_frame_bg
        self.app_frame_in_bd = self.app_frame_bd

    def _cinnamon_button(self) -> None:
        self.button_fg = self.app_frame_fg

        self.button_bg = self.app_frame_bg
        if self._dark:
            self.button_bg = color.lighten_rgba(self.app_frame_bg, 3)

        self.button_bd = color.darken_rgba(self.button_bg, 35)
        if self._dark: self.button_bd = (24, 24, 24, 255)
        
        self.button_rd = '6'

        # Hover
        self.button_hv_fg = self.button_fg
        self.button_hv_bg = self.button_bg
        self.button_hv_bd = self.button_bd

        if 'dark' in self._theme.lower():
            self.button_hv_bg = color.lighten_rgba(self.button_bg, 5)
        else:
            self.button_hv_bg = color.darken_rgba(self.button_bg, 4)

        # Clicked
        self.button_ck_fg = self.button_fg
        self.button_ck_bg = self.button_hv_bd
        self.button_ck_bd = self.button_hv_bd

        # Checked
        self.button_ch_fg = self.button_fg
        self.button_ch_bg = self.button_bd
        self.button_ch_bd = self.button_bd
        
        # Checked hover
        self.button_ch_hv_fg = self.button_ch_fg
        self.button_ch_hv_bg = self.button_ch_bg
        self.button_ch_hv_bd = self.button_hv_bd

    def _cinnamon_frame(self) -> None:
        self.frame_fg = self.app_frame_fg
        self.frame_bg = self.app_frame_bg
        self.frame_bd = self.app_frame_bd
        self.frame_rd = (self.app_frame_rd.split(',')[0] + ',') * 4

        self.frame_in_fg = self.app_frame_in_fg
        self.frame_in_bg = self.app_frame_in_bg
        self.frame_in_bd = self.app_frame_in_bd

    def _cinnamon_label(self) -> None:
        self.label_fg = self.app_frame_fg
        self.label_bg = self.app_frame_bg

    def _cinnamon_tool_button(self) -> None:
        self.tool_button_bg = self.app_frame_bg
        self.tool_button_bd = self.app_frame_bg
        self.tool_button_rd = self.button_rd
        
        # Hover
        self.tool_button_hv_bg = self.tool_button_bg
        self.tool_button_hv_bd = self.button_hv_bd

        # Clicked
        self.tool_button_ck_bg = self.button_ck_bg
        self.tool_button_ck_bd = self.button_ck_bd

        # Checked
        self.tool_button_ch_bg = self.button_ch_bg
        self.tool_button_ch_bd = self.button_ch_bd

        # Checked hover
        self.tool_button_ch_hv_bg = self.tool_button_ch_bg
        self.tool_button_ch_hv_bd = self.tool_button_hv_bd

    def _glitch_app_frame(self) -> None:
        if self._dark:
            self.app_frame_fg = (204, 204, 204, 255)
            self.app_frame_bg = (32, 32, 32, 255)
            self.app_frame_bd = (153, 153, 153, 100)
        else:
            self.app_frame_fg = (51, 51, 51, 255)
            self.app_frame_bg = (235, 235, 237, 255)
            self.app_frame_bd = (0, 0, 0, 100)

        self.app_frame_rd = '8, 8, 8, 8'
        
        # Inactive
        self.app_frame_in_fg = self.app_frame_fg
        self.app_frame_in_bg = self.app_frame_bg
        self.app_frame_in_bd = self.app_frame_bd

    def _glitch_button(self) -> None:
        self.button_fg = self.app_frame_fg

        self.button_bg = self.app_frame_bg
        if self._dark:
            self.button_bg = color.lighten_rgba(self.app_frame_bg, 5)    

        self.button_bd = color.darken_rgba(self.button_bg, 35)
        if self._dark: self.button_bd = self.button_bg
        
        self.button_rd = '6'

        # Hover
        self.button_hv_fg = self.button_fg
        self.button_hv_bg = self.button_bg
        self.button_hv_bd = self.button_bd

        self.button_hv_bg = color.darken_rgba(self.button_bg, 4)
        if self._dark:
            self.button_hv_bg = color.lighten_rgba(self.button_bg, 5)

        # Clicked
        self.button_ck_fg = self.button_fg
        self.button_ck_bg = self.button_hv_bd
        self.button_ck_bd = self.button_hv_bd

        # Checked
        self.button_ch_fg = self.button_fg
        self.button_ch_bg = self.button_bd
        self.button_ch_bd = self.button_bd
        
        # Checked hover
        self.button_ch_hv_fg = self.button_ch_fg
        self.button_ch_hv_bg = self.button_ch_bg
        self.button_ch_hv_bd = self.button_hv_bd

    def _lxqt_app_frame(self) -> None:
        self.app_frame_fg = (204, 204, 204, 255)
        self.app_frame_bg = (39, 39, 39, 255)

        if '[Palette]' in self._lxqt_conf:    
            if 'window_text_color' in self._lxqt_conf['[Palette]']:
                self.app_frame_fg = color.hex_to_rgba(self._lxqt_conf[
                    '[Palette]']['window_text_color'])

            if 'window_color' in self._lxqt_conf['[Palette]']:
                self.app_frame_bg = color.hex_to_rgba(self._lxqt_conf[
                    '[Palette]']['window_color'])

        if self.app_frame_fg == (255, 255, 255, 255):
            self.app_frame_fg = (170, 170, 170, 255)
        if self.app_frame_fg == (0, 0, 0, 0):
            self.app_frame_fg = (51, 51, 51, 255)

        self.app_frame_bd = self.accent_color
        self.app_frame_rd = '0, 0, 0, 0'

        # Inactive
        self.app_frame_in_fg = self.app_frame_fg
        self.app_frame_in_bg = color.darken_rgba(self.app_frame_bg, 4)
        self.app_frame_in_bd = (45, 48, 54, 255)

    def _lxqt_button(self) -> None:
        self.button_fg = self.app_frame_fg
        
        self.button_bg = self.app_frame_bg
        if self._dark:
            self.button_bg = color.lighten_rgba(self.app_frame_bg, 5)
        
        self.button_bd = color.darken_rgba(self.button_bg, 35)
        if self._dark: self.button_bd = self.button_bg
        
        self.button_rd = '6'

        # Hover
        self.button_hv_fg = (0, 0, 0, 0)
        if self._dark: self.button_hv_fg = (255, 255, 255, 255)

        self.button_hv_bg = self.button_bg
        self.button_hv_bd = self.button_bd

        self.button_hv_bg = color.darken_rgba(self.button_bg, 4)
        if self._dark:
            self.button_hv_bg = color.lighten_rgba(self.button_bg, 5)

        # Clicked
        self.button_ck_fg = self.button_fg
        self.button_ck_bg = self.button_hv_bd
        self.button_ck_bd = self.button_hv_bd

        # Checked
        self.button_ch_fg = self.button_fg
        self.button_ch_bg = self.button_bd
        self.button_ch_bd = self.button_bd
        
        # Checked hover
        self.button_ch_hv_fg = self.button_ch_fg
        self.button_ch_hv_bg = self.button_ch_bg
        self.button_ch_hv_bd = self.button_hv_bd

    def _pantheon_app_frame(self) -> None:
        self.app_frame_fg = (254, 254, 254, 255)
        self.app_frame_bg = (48, 48, 48, 255)
        self.app_frame_bd = (17, 17, 17, 255)
        self.app_frame_rd = '7, 7, 7, 7'

        # Inactive
        self.app_frame_in_fg = self.app_frame_fg
        self.app_frame_in_bg = color.lighten_rgba(self.app_frame_bg, 2)
        self.app_frame_in_bd = self.app_frame_bd

    def _pantheon_button(self) -> None:
        self.button_fg = self.app_frame_fg

        self.button_bg = self.app_frame_bg
        if self._dark: self.button_bg = (64, 64, 64, 255)

        self.button_bd = color.darken_rgba(self.button_bg, 35)
        if self._dark: self.button_bd = (34, 34, 34, 255)
        
        self.button_rd = '3'

        # Hover
        self.button_hv_fg = self.button_fg
        self.button_hv_bg = self.button_bg
        self.button_hv_bd = self.button_bd

        # Clicked
        self.button_ck_fg = self.button_fg
        self.button_ck_bg = (44, 44, 44, 255)
        self.button_ck_bd = self.button_hv_bd

        # Checked
        self.button_ch_fg = self.button_fg
        self.button_ch_bg = self.button_bd
        self.button_ch_bd = self.button_bd
        
        # Checked hover
        self.button_ch_hv_fg = self.button_ch_fg
        self.button_ch_hv_bg = self.button_ch_bg
        self.button_ch_hv_bd = self.button_hv_bd

    def _plasma_app_frame(self) -> None:
        self.app_frame_fg = color.plasma_color_to_rgba(
            self._kde_globals['[Colors:Window]']['ForegroundNormal'],
            (255, 255, 255, 255))
        
        self.app_frame_bg = color.plasma_color_to_rgba(
            self._kde_globals['[Colors:Window]']['BackgroundNormal'],
            (42, 42, 42, 255))

        self.app_frame_bd = color.darken_rgba(self.app_frame_bg, 100)
        if self._dark:
            self.app_frame_bd = color.lighten_rgba(self.app_frame_bg, 50)

        self.app_frame_rd = '6, 6, 6, 6'

        # Inactive
        self.app_frame_in_fg = self.app_frame_fg
        self.app_frame_in_bg = color.darken_rgba(self.app_frame_bg, 4)
        self.app_frame_in_bd = self.app_frame_bd

    def _plasma_button(self) -> None:
        self.button_fg = self.app_frame_fg
        self.button_bg = color.plasma_color_to_rgba(
            self._kde_globals['[Colors:Button]']['BackgroundNormal'],
            (51, 51, 51, 51))

        self.button_bd = color.darken_rgba(self.button_bg, 35)
        if self._dark:
            self.button_bd = color.lighten_rgba(self.button_bg, 35)
        
        self.button_rd = '6'

        # Hover
        self.button_hv_fg = self.button_fg
        self.button_hv_bg = self.button_bg

        self.button_hv_bd = color.plasma_color_to_rgba(
            self._kde_globals['[Colors:Button]']['DecorationHover'],
            (60, 140, 189, 150))

        # Clicked
        self.button_ck_fg = self.button_fg
        self.button_ck_bg = self.button_hv_bd
        self.button_ck_bd = self.button_hv_bd

        # Checked
        self.button_ch_fg = self.button_fg
        self.button_ch_bg = self.button_bd
        self.button_ch_bd = self.button_bd
        
        # Checked hover
        self.button_ch_hv_fg = self.button_ch_fg
        self.button_ch_hv_bg = self.button_ch_bg
        self.button_ch_hv_bd = self.button_hv_bd

    def _plasma_frame(self) -> None:
        self.frame_fg = self.app_frame_fg
        self.frame_bg = self.app_frame_bg
        self.frame_bd = self.app_frame_bd
        self.frame_rd = (self.app_frame_rd.split(',')[0] + ',') * 4
        self.frame_in_fg = self.app_frame_in_fg
        self.frame_in_bg = self.app_frame_in_bg
        self.frame_in_bd = self.app_frame_in_bd

    def _plasma_label(self) -> None:
        self.label_fg = self.app_frame_fg
        self.label_bg = self.app_frame_bg

    def _plasma_tool_button(self) -> None:
        self.tool_button_bg = self.app_frame_bg
        self.tool_button_bd = color.lighten_rgba(self.app_frame_bg, 20)
        self.tool_button_rd = self.button_rd
        
        # Hover
        self.tool_button_hv_bg = self.tool_button_bg
        self.tool_button_hv_bd = self.button_hv_bd

        # Clicked
        self.tool_button_ck_bg = self.button_ck_bg
        self.tool_button_ck_bd = self.button_ck_bd

        # Checked
        self.tool_button_ch_bg = self.button_ch_bg
        self.tool_button_ch_bd = self.button_ch_bd

        # Checked hover
        self.tool_button_ch_hv_bg = self.tool_button_ch_bg
        self.tool_button_ch_hv_bd = self.tool_button_hv_bd

    def _windows11_app_frame(self) -> None:
        if self._dark:
            self.app_frame_fg = (204, 204, 204, 255)
            self.app_frame_bg = (32, 32, 32, 255)
            self.app_frame_bd = (153, 153, 153, 100)
        else:
            self.app_frame_fg = (51, 51, 51, 255)
            self.app_frame_bg = (235, 235, 237, 255)
            self.app_frame_bd = (0, 0, 0, 100)

        self.app_frame_rd = '8, 8, 8, 8'
        
        # Inactive
        self.app_frame_in_fg = self.app_frame_fg
        self.app_frame_in_bg = self.app_frame_bg
        self.app_frame_in_bd = self.app_frame_bd
