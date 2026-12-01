#!/usr/bin/env python3
from pathlib import Path

from .sys_frame import SysFrame
from ..flag.fill import Fill
from ..flag.align import Align
from ..flag.frame_state import FrameState
from ..layout.box import Box
from ..layout.col import Col
from ..layout.row import Row
from ..cell.control_button import ControlButton
from ..cell.drag_area import DragArea
from ..cell.tool_button import ToolButton
from ..cell.icon import Icon


PATH = Path(__file__).resolve().parent.parent


class Header(Box):
    def __init__(self, frame, *args, **kwargs) -> None:
        super().__init__(frame=frame, horizontal=True, *args, **kwargs)
        self.fill = Fill.X
        #self.padding = 0

        self.margin = -2, 4, 5, 4
        self._control_spacing = 3
        desktop, alt, dark = frame._platform.de_mode, '', ''

        if frame._platform.is_dark: dark = '-symbolic'

        if 'plasma' in desktop:
            alt = '-b'
        elif 'windows' in desktop or 'glitch' in desktop:
            alt = ''
            self.margin = -2, 0, 5, 0
            self._control_spacing = 0
        
        buttons_path = PATH/'static'/'control_button'
        base = buttons_path/desktop
        default_app_icon = PATH/'static'/'icons'/'app.svg'
        
        close_icon = base/f'window-close{alt}{dark}.svg'
        close_hover_icon = base/f'window-close{alt}-hover{dark}.svg'
        close_clicked_icon = base/f'window-close-clicked{dark}.svg'

        max_icon = base/f'go-up{dark}.svg'
        max_hover_icon = base/f'go-up-hover{dark}.svg'
        max_clicked_icon = base/f'go-up-clicked{dark}.svg'

        min_icon = base/f'go-down{dark}.svg'
        min_hover_icon = base/f'go-down-hover{dark}.svg'
        min_clicked_icon = base/f'go-down-clicked{dark}.svg'
            
        self._close_control = ControlButton(
            desktop, close_icon, close_hover_icon, close_clicked_icon)
        self._close_control.released.connect(lambda _: frame.close())

        self._max_control = ControlButton(
            desktop, max_icon, max_hover_icon, max_clicked_icon)
        self._max_control.released.connect(lambda _: frame.toggle_maximize())
        
        self._min_control = ControlButton(
            desktop, min_icon, min_hover_icon, min_clicked_icon)
        self._min_control.released.connect(
            lambda _: setattr(frame, 'frame_state', FrameState.MIN))
        
        self._app_icon = Icon(default_app_icon)

        self._left_container = self.add(Row(fill=Fill.NONE, align=Align.START))
        self._left_container.spacing = self._control_spacing
        self._left = self.add(Row(fill=Fill.X, align=Align.START))
        self._left.margin = 2, 0, 0, 4
        self._left.spacing = 2
        self.add(DragArea('Title', center=frame))
        self._right = self.add(Row(fill=Fill.X, align=Align.END))
        self._right.margin = 2, 4, 0, 0
        self._right.spacing = 2
        self._right_container = self.add(Row(fill=Fill.NONE, align=Align.END))
        self._right_container.spacing = self._control_spacing

        left, right = self._platform.control_buttons_order
        self._add_controls(left)
        self._add_controls(right, True)
    
    def _add_controls(self, items: tuple, is_right: bool = False) -> None:
        adder = self._right_container if is_right else self._left_container
        w = 0
        for item in items:
            if item == 'close':
                adder.add(self._close_control)
                w += self._close_control.width + self._control_spacing
            elif item == 'max':
                adder.add(self._max_control)
                w += self._max_control.width + self._control_spacing
            elif item == 'min':
                adder.add(self._min_control)
                w += self._min_control.width + self._control_spacing
            else:
                adder.add(self._app_icon)
                w += self._app_icon.width + self._control_spacing
        
        adder.width = w - self._control_spacing
    
    @property
    def left(self) -> Row:
        """..."""
        return self._left
    
    @property
    def right(self) -> Row:
        """..."""
        return self._right


class AppFrame(SysFrame):
    def __init__(
            self, width: int = 400, height: int = 400,
            *args, **kwargs) -> None:
        super().__init__(width=width, height=height, *args, **kwargs)
        self._type_class = 'AppFrame'
        self._header = self.add(Header(self))
    
    @property
    def header(self) -> Header:
        """..."""
        return self._header
    
    def __repr__(self) -> str:
        return f'{self.__class__.__name__}()'

    def __str__(self) -> str:
        return self.__class__.__name__
