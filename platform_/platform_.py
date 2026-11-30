#!/usr/bin/env python3
import os
from pathlib import Path
import subprocess
import sys

from .icon import Icon
from .os_desk import OSDesk
from .style import Style
from .sys_theme import SysTheme
from ..tools import color, DesktopEntry


class Platform(object):
    """..."""
    def __init__(self) -> None:
        self._os_desk = OSDesk()

        # Properties
        self._accent_color = '#FF3C8CBD'
        self._controls_order = None
        self._de = self._os_desk.desktop_environment
        self._de_mode = self._args('desktop')
        self._display_server = None
        self._global_menu = None
        self._icon_theme = None
        self._os = None
        self._theme = None
        self._is_dark = False

        # Set
        self._icon = Icon(self._de)
        self._breezerc = self._set_breezerc()
        self._kde_globals = self._set_kde_globals()
        self._kwinrc = self._set_kwinrc()
        self._lxqt_conf = self._set_lxqt_conf()
        self._set_themes()
        
        self._style = Style(self)

    @property
    def control_buttons_order(self) -> tuple:
        """XAI M -> (2, 1, 0), (3,)

        Close     Max       Min       Icon      Above all
        X = 2     A = 1     I = 0     M = 3     F = 4

        (2, 1, 0), (3,) -> [Close Max Min ............. Icon]
        """
        if self._controls_order:
            return self._controls_order

        self._controls_order = ('icon',), ('min', 'max', 'close')

        if self.de_mode == 'cinnamon':
            cmd = subprocess.run(
                'gsettings get org.cinnamon.desktop.wm.preferences '
                'button-layout', shell=True, capture_output=True, text=True)
            button_layout = cmd.stdout.strip().strip("'").strip('"')

            self._controls_order = ('',), ('min', 'max', 'close')
            if button_layout:
                buttons_l, buttons_r = button_layout.replace(
                    'minimize', 'min').replace(
                    'maximize', 'max').split(':')
                
                self._controls_order = tuple(
                    buttons_l.split(',')), tuple(buttons_r.split(','))

        elif self.de_mode == 'pantheon':
            self._controls_order = ('close',), ('max',)

        elif self.de_mode == 'plasma':
            if not self._kwinrc:
                self._controls_order = ('close', 'max', 'min'), ('icon',)

            left_buttons = 'M'  # M = icon, F = above all
            right_buttons = 'IAX'  # X = close, A = max, I = min

            kdecoration = '[org.kde.kdecoration2]'
            buttons_on_left = 'ButtonsOnLeft'
            buttons_on_right = 'ButtonsOnRight'
            if kdecoration in self._kwinrc:
                if buttons_on_left in self._kwinrc[kdecoration]:
                    left_buttons = self._kwinrc[kdecoration][buttons_on_left]

                if buttons_on_right in self._kwinrc[kdecoration]:
                    right_buttons = self._kwinrc[kdecoration][buttons_on_right]

            d = {'X': 'close', 'A': 'max', 'I': 'min', 'M': 'icon'}
            self._controls_order = tuple(
                d[x] for x in left_buttons
                if x == 'X' or x == 'A' or x == 'I' or x == 'M'), tuple(
                d[x] for x in right_buttons
                if x == 'X' or x == 'A' or x == 'I' or x == 'M')

        elif self.de_mode == 'glitch':
            self._controls_order = ('min',), ('close',)

        return self._controls_order

    @property
    def de(self) -> str:
        """..."""
        return self._de

    @de.setter
    def de(self, desktop_environment: str | None) -> None:
        self._de = desktop_environment
    
    @property
    def de_mode(self) -> str:
        """..."""
        return self._de_mode

    @de_mode.setter
    def de_mode(self, desktop_environment_mode: str | None) -> None:
        self._de_mode = desktop_environment_mode

    @property
    def display_server(self) -> str:
        if not self._display_server:
            self._display_server = self._os_desk.display_server

        return self._display_server

    @display_server.setter
    def display_server(self, display_server: str | None) -> None:
        self._display_server = display_server
    
    @property
    def global_menu(self) -> bool:
        """..."""
        if self._global_menu is not None: return self._global_menu
        self._global_menu = False

        if self._de == 'plasma':
            group, key = '[Windows]', 'BorderlessMaximizedWindows'
            if group in self._kwinrc and key in self._kwinrc[group]:
                if self._kwinrc[group][key] == 'true': self._global_menu = True

        return self._global_menu

    @global_menu.setter
    def global_menu(self, global_menu: bool) -> None:
        self._global_menu = global_menu

    @property
    def icon_theme(self) -> str | None:
        """..."""
        if not self._icon_theme:
            self._icon_theme = self._icon.icon_theme()
        
        return self._icon_theme

    @icon_theme.setter
    def icon_theme(self, icon_theme: str | None) -> None:
        self._icon_theme = icon_theme
    
    @property
    def is_dark(self) -> bool:
        """..."""
        return self._is_dark

    @is_dark.setter
    def is_dark(self, is_dark: bool) -> None:
        self._is_dark = is_dark

    @property
    def os(self) -> str:
        """..."""
        if not self._os:
            self._os = self._os_desk.operational_system

        return self._os

    @os.setter
    def os(self, operational_system: str | None) -> None:
        self._os = operational_system
    
    @property
    def style(self) -> dict:
        """..."""
        if not self._style:
            self._style = Style()
        return self._style

    @style.setter
    def style(self, style: dict | None) -> None:
        self._style = style
    
    @property
    def theme(self) -> str:
        """..."""
        return self._theme

    @theme.setter
    def theme(self, theme: str | None) -> None:
        self._theme = theme

    def icon_source(
            self, source: str | None, dark: bool = None, size: int = 16
            ) -> str:
        return self._icon.icon_source(source, dark=dark, size=size)

    def icon_theme_variant(
            self, icon_theme: str = None, dark: bool = None) -> str:
        """..."""
        if not icon_theme: icon_theme = self.icon_theme
        if dark is None:
            dark = False if self._dark_variant else True

        return self._icon.icon_theme_variant(icon_theme, dark)

    def _args(self, arg: str = None) -> str:
        desktop = None
        if arg == 'desktop':
            for arg in sys.argv:
                if '--desktop=' in arg:
                    desktop = arg.split('=')[1].strip('"').strip("'").strip()

            if desktop:
                if 'windows' in desktop:
                    desktop = 'windows-11'

                elif desktop not in [
                        'cinnamon', 'plasma', 'pantheon', 'lxqt']:
                    desktop = 'glitch'

            return desktop if desktop else self._os_desk.desktop_environment
        return None
    
    def _set_themes(self) -> None:
        cinnamon_themes = {
            'aqua':   '#FF1F9EDE', 'blue':   '#FF0C75DE', 'brown': '#FFB7865E',
            'grey':   '#FF70737A', 'orange': '#FFFF7139', 'pink':  '#FFE54980',
            'purple': '#FF8C5DD9', 'red':    '#FFE82127', 'sand':  '#FFC5A07C',
            'teal':   '#FF199CA8'}

        if self._de == 'cinnamon':
            # Name
            cmd = subprocess.run(
                'gsettings get org.cinnamon.theme name',
                shell=True, capture_output=True, text=True)
            theme = cmd.stdout.strip().strip("'").strip('"')
            self._theme = theme if theme else 'Mint-Y'

            # Accent
            theme_name_end = self._theme.lower().split('-')[-1]
            accent = '#FF35A854'
            if theme_name_end in cinnamon_themes:
                accent = cinnamon_themes[theme_name_end]
            self._accent_color = accent

            # Dark
            if 'dark' in self._theme.lower():
                self._is_dark = True

        elif self._de == 'lxqt':
            # Name
            self._theme = 'Greybird'

            # Accent
            if ('[Palette]' in self._lxqt_conf and
                    'highlight_color' in self._lxqt_conf['[Palette]']):
                accent = self._lxqt_conf['[Palette]']['highlight_color']

                if accent: self._accent_color = accent

            # Dark
            if ('[Palette]' in self._lxqt_conf and
                    'window_color' in self._lxqt_conf['[Palette]']):
                bg = self._lxqt_conf['[Palette]']['window_color']
                
                if bg: self._is_dark = color.is_dark(color.hex_to_rgba(bg))

        elif self._de == 'pantheon':
            self._theme = 'elementary'
            self._is_dark = True

        elif self._de == 'plasma':
            
            # Name
            if ('[General]' in self._kde_globals and
                    'ColorScheme' in self._kde_globals['[General]']):
                theme = self._kde_globals['[General]']['ColorScheme']
                self._theme = theme if theme else 'breeze'

            # Accent
            if ('[General]' in self._kde_globals and
                    'AccentColor' in self._kde_globals['[General]']):
                accent = color.plasma_color_to_hex(
                    self._kde_globals['[General]']['AccentColor'])

                if accent: self._accent_color = accent

            # Dark
            if ('[Colors:Window]' in self._kde_globals and
                    'BackgroundNormal' in self._kde_globals['[Colors:Window]']):
                bg = color.plasma_color_to_hex(
                    self._kde_globals['[Colors:Window]']['BackgroundNormal'])

                if bg: self._is_dark = color.is_dark(color.hex_to_rgba(bg))

        elif 'windows' in self._de:
            self._theme = 'windows'
            self._is_dark = False

        else: # Glitch
            self._theme = 'glitch'
            self._is_dark = True
    
    def _set_kwinrc(self) -> dict:
        path = Path(os.environ['HOME'])/'.config'/'kwinrc'
        if path.exists(): return DesktopEntry(url=path).content
        return None

    def _set_breezerc(self) -> dict:
        path = Path(os.environ['HOME'])/'.config'/'breezerc'
        if path.exists(): return DesktopEntry(url=path).content
        return None
    
    def _set_kde_globals(self) -> dict:
        path = Path(os.environ['HOME'])/'.config'/'kdeglobals'
        if path.exists(): return DesktopEntry(url=path).content
        return None
    
    def _set_lxqt_conf(self) -> dict:
        path = Path(os.environ['HOME'])/'.config'/'lxqt'/'lxqt.conf'
        if path.exists(): return DesktopEntry(url=path).content
        return None
