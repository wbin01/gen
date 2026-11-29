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
        self.padding = 0
        self.height = 32
        self.margin = 0, 0, 3, 0

        order = self._platform.control_buttons_order

        desk_env = 'plasma'
        buttons_path = PATH/'static'/'control_button'
        base = buttons_path/desk_env
        default_app_icon = PATH/'static'/'icons'/'app.svg'

        icon_close = base/'window-close-b-symbolic.svg'
        icon_close_hover = base/'window-close-b-hover-symbolic.svg'
        icon_close_clicked = base/'window-close-clicked-symbolic.svg'
        self._close_control = self.add(
            ControlButton(icon_close, icon_close_hover, icon_close_clicked))
        self._close_control.released.connect(lambda _: frame.close())

        icon_max = base/'go-up-symbolic.svg'
        icon_max_hover = base/'go-up-hover-symbolic.svg'
        icon_max_clicked = base/'go-up-clicked-symbolic.svg'
        self._max_control = self.add(
            ControlButton(icon_max, icon_max_hover, icon_max_clicked))
        self._max_control.released.connect(lambda _: frame.toggle_maximize())
        
        icon_min = base/'go-down-symbolic.svg'
        icon_min_hover = base/'go-down-hover-symbolic.svg'
        icon_min_clicked = base/'go-down-clicked-symbolic.svg'
        self._min_control = self.add(
            ControlButton(icon_min, icon_min_hover, icon_min_clicked))
        self._min_control.released.connect(
            lambda _: setattr(frame, 'frame_state', FrameState.MIN))
        
        self._left = self.add(Row(fill=Fill.X, align=Align.START))
        self.add(DragArea('Title', center=frame))
        self._right = self.add(Row(fill=Fill.X, align=Align.END))

        self._r = self.add(Row(fill=Fill.NONE, align=Align.END))
        self._app_icon = self._r.add(Icon(default_app_icon))
    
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
        self._header = self.add(Header(self))
    
    @property
    def header(self) -> Header:
        """..."""
        return self._header
    
    def __repr__(self) -> str:
        return f'{self.__class__.__name__}()'

    def __str__(self) -> str:
        return self.__class__.__name__
