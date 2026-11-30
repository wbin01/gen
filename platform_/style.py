#!/usr/bin/env python3
from pathlib import Path


PATH = Path(__file__).resolve().parent.parent


class Style(object):
    """..."""
    EmptyIcon = PATH/'static/icons/empty.svg'
    EmptyIconSymbolic = PATH/'static/icons/empty-symbolic.svg'
    Frame = None
    SysFrame = None
    AppFrame = None
    Layout = None
    DragArea = None
    Button = None
    ToolButton = None
    ControlButton = None
    Input = None
    Icon = None
    classes = None

    def __init__(self, platform) -> None:
        self.platform = platform
        if self.platform.de_mode == 'plasma':
            self._plasma_style()
        elif self.platform.de_mode == 'glitch':
            self._glitch_style()
        elif 'windows' in self.platform.de_mode:
            self._windows_style()
        
        self.Frame = {
            'BASE': {
                'background-color': self.frame_bg_color,
                'border': self.frame_bd,
                'border-color': self.frame_bd_color,
                'radius': self.frame_rd,
                'accent-color': self.accent_color,
                },
            'INACTIVE': {
                'background-color': self.frame_in_bg_color,
                'border-color': self.frame_in_bd_color,
                },
            }
        
        self.SysFrame = {
            'BASE': {
                'background-color': self.sys_frame_bg_color,
                'border': self.sys_frame_bd,
                'border-color': self.sys_frame_bd_color,
                'radius': self.sys_frame_rd,
                'accent-color': self.accent_color,
                },
            'INACTIVE': {
                'background-color': self.sys_frame_in_bg_color,
                'border-color': self.sys_frame_in_bd_color,
                },
            }
        
        self.AppFrame = {
            'BASE': {
                'background-color': self.app_frame_bg_color,
                'border': self.app_frame_bd,
                'border-color': self.app_frame_bd_color,
                'radius': self.app_frame_rd,
                'accent-color': self.accent_color,
                },
            'INACTIVE': {
                'background-color': self.app_frame_in_bg_color,
                'border-color': self.app_frame_in_bd_color,
                },
            }
        
        self.Layout = {
            'BASE': {
                'background-color': self.layout_bg_color,
                'border': self.layout_bd,
                'border-color': self.layout_bd_color,
                'radius': self.layout_rd,
                },
            }
        
        self.DragArea = {
            'BASE': {
                'background-color': self.drag_area_bg_color,
                'font-color': self.drag_area_font_color,
                'font': self.drag_area_font,
                'font-size': self.drag_area_font_size,
                },
            }
        
        self.Button = {
            'BASE': {
                # 'font-color': (18, 18, 18, 255),
                # 'background-color': (229, 229, 229, 255),
                'font-color': self.button_font_color,
                'background-color': self.button_bg_color,
                'border-color': self.button_bd_color,
                'border': self.button_bd,
                'font': self.button_font,
                'font-size': self.button_font_size,
                'padding': self.button_pd,
                'radius': self.button_rd,
                },
            'HOVER': {
                'font-color': self.button_hv_font_color,
                'background-color': self.button_hv_bg_color,
                'border-color': self.button_hv_bd_color,
                },
            'CLICKED': {
                'font-color': self.button_ck_font_color,
                'background-color': self.button_ck_bg_color,
                'border-color': self.button_ck_bd_color,
                },
            }
        
        self.ToolButton = {
            'BASE': {
                'background-color': self.tool_button_bg_color,
                'border-color': self.tool_button_bd_color,
                'border': self.tool_button_bd,
                'padding': self.tool_button_pd,
                'radius': self.tool_button_rd,
                },
            'HOVER': {
                'background-color': self.tool_button_hv_bg_color,
                'border-color': self.tool_button_hv_bd_color,
                },
            'CLICKED': {
                'background-color': self.tool_button_ck_bg_color,
                'border-color': self.tool_button_ck_bd_color,
                },
            }
        
        self.ControlButton = {
            'BASE': {
                'background-color': self.control_button_bg_color,
                'border-color': self.control_button_bd_color,
                'border': self.control_button_bd,
                'padding': self.control_button_pd,
                'radius': self.control_button_rd,
                },
            'HOVER': {
                'background-color': self.control_button_hv_bg_color,
                'border-color': self.control_button_hv_bd_color,
                },
            'CLICKED': {
                'background-color': self.control_button_ck_bg_color,
                'border-color': self.control_button_ck_bd_color,
                },
            }
        
        self.Input = {
            'BASE': {
                'font-color': (200, 200, 200, 255),
                'selection-color': (60, 100, 150, 100),
                'background-color': (17, 17, 17, 240),
                'border-color': (55, 55, 55, 200),
                'border': 1,
                'font': 'DejaVuSans.ttf',
                'font-size': 14,
                'padding': 8,
                'radius': 6,
                },
            'HOVER': {
                'font-color': (200, 200, 200, 255),
                'background-color': (10, 10, 10, 240),
                'border-color': (60, 100, 150, 255),
                },
            'CLICKED': {
                'font-color': (200, 200, 200, 255),
                'background-color': (10, 10, 10, 240),
                'border-color': (80, 120, 170, 255),
                },
            }
        
        self.Icon = {
            'BASE': {
                'padding': 10,
                },
            }
        
        self.classes = {
            'CHECKED': {
                'BASE': {
                    'font-color': (200, 200, 200, 255),
                    'background-color': (30, 35, 40, 255),
                    'border-color': (40, 70, 120, 255),
                    },
                'HOVER': {
                    'font-color': (200, 200, 200, 255),
                    'background-color': (30, 35, 40, 255),
                    'border-color': (60, 100, 150, 255),
                    },
                'CLICKED': {
                    'font-color': (200, 200, 200, 255),
                    'background-color': (50, 63, 88, 255),
                    'border-color': (60, 100, 150, 255),
                    },
                },

            'DEFAULT': {
                'BASE': {
                    'font-color': (200, 200, 200, 255),
                    'background-color': (40, 50, 70, 255),
                    'border-color': (60, 100, 150, 255),
                    'border': 2,
                    },
                'HOVER': {
                    'font-color': (200, 200, 200, 255),
                    'background-color': (50, 63, 88, 255),
                    'border-color': (60, 100, 150, 255),
                    },
                'CLICKED': {
                    'font-color': (200, 200, 200, 255),
                    'background-color': (60, 80, 100, 255),
                    'border-color': (60, 100, 150, 255),
                    },
                },
            
            'DISABLED': {
                'BASE': {
                    'font-color': (100, 100, 100, 255),
                    'background-color': (40, 40, 40, 255),
                    'border-color': (60, 60, 60, 255),
                    },
                'HOVER': {
                    'font-color': (100, 100, 100, 255),
                    'background-color': (40, 40, 40, 255),
                    'border-color': (60, 60, 60, 255),
                    },
                'CLICKED': {
                    'font-color': (100, 100, 100, 255),
                    'background-color': (40, 40, 40, 255),
                    'border-color': (60, 60, 60, 255),
                    },
                },
            
            'ERROR': {
                'BASE': {
                    'font-color': (200, 200, 200, 255),
                    'background-color': (90, 40, 45, 255),
                    'border-color': (150, 70, 70, 255),
                    },
                'HOVER': {
                    'font-color': (200, 200, 200, 255),
                    'background-color': (98, 52, 60, 255),
                    'border-color': (150, 70, 70, 255),
                    },
                'CLICKED': {
                    'font-color': (200, 200, 200, 255),
                    'background-color': (120, 60, 75, 255),
                    'border-color': (150, 70, 70, 255),
                    },
                },
            
            'SUCCESS': {
                'BASE': {
                    'font-color': (200, 200, 200, 255),
                    'background-color': (40, 70, 50, 255),
                    'border-color': (60, 150, 100, 255),
                    },
                'HOVER': {
                    'font-color': (200, 200, 200, 255),
                    'background-color': (50, 88, 63, 255),
                    'border-color': (60, 150, 100, 255),
                    },
                'CLICKED': {
                    'font-color': (200, 200, 200, 255),
                    'background-color': (60, 100, 80, 255),
                    'border-color': (60, 150, 100, 255),
                    },
                },
            
            'WARNING': {
                'BASE': {
                    'font-color': (200, 200, 200, 255),
                    'background-color': (55, 55, 30, 255),
                    'border-color': (110, 95, 35, 255),
                    },
                'HOVER': {
                    'font-color': (200, 200, 200, 255),
                    'background-color': (65, 65, 32, 255),
                    'border-color': (110, 95, 35, 255),
                    },
                'CLICKED': {
                    'font-color': (200, 200, 200, 255),
                    'background-color': (80, 80, 40, 255),
                    'border-color': (110, 95, 35, 255),
                    },
                },
            }
    
    def _plasma_style(self) -> None:
        self._glitch_style()
    
    def _windows_style(self) -> None:
        self._glitch_style()
    
    def _glitch_style(self) -> None:
        self.accent_color = (60, 100, 150, 255)
        
        # Frame
        self.frame_bg_color = (20, 20, 20, 240)
        self.frame_bd = 1
        self.frame_bd_color = (55, 55, 55, 200)
        self.frame_rd = 8

        self.frame_in_bg_color = (20, 20, 20, 240)
        self.frame_in_bd_color = (55, 55, 55, 200)
    
        # SysFrame
        self.sys_frame_bg_color = (20, 20, 20, 240)
        self.sys_frame_bd = 1
        self.sys_frame_bd_color = (55, 55, 55, 200)
        self.sys_frame_rd = 8

        self.sys_frame_in_bg_color = (20, 20, 20, 240)
        self.sys_frame_in_bd_color = (55, 55, 55, 200)
    
        # AppFrame
        self.app_frame_bg_color = (20, 20, 20, 240)
        self.app_frame_bd = 1
        self.app_frame_bd_color = (55, 55, 55, 200)
        self.app_frame_rd = 8

        self.app_frame_in_bg_color = (20, 20, 20, 240)
        self.app_frame_in_bd_color = (55, 55, 55, 200)

        # Layout
        self.layout_bg_color = (10, 10, 10, 240)
        self.layout_bd = 1
        self.layout_bd_color = (10, 10, 10, 240)
        self.layout_rd = 4

        # DragArea
        self.drag_area_bg_color = (35, 35, 35, 100)
        self.drag_area_font_color = (200, 200, 200, 255)
        self.drag_area_font = 'DejaVuSans.ttf'
        self.drag_area_font_size = 12
        
        # Button
        # 'font-color': (18, 18, 18, 255)
        # 'background-color': (229, 229, 229, 255)
        self.button_font_color = (200, 200, 200, 255)
        self.button_bg_color = (35, 35, 35, 255)
        self.button_bd_color = (55, 55, 55, 200)
        self.button_bd = 1
        self.button_font = 'DejaVuSans.ttf'
        self.button_font_size = 12
        self.button_pd = 10
        self.button_rd = 6

        self.button_hv_font_color = (200, 200, 200, 255)
        self.button_hv_bg_color = (40, 45, 55, 255)
        self.button_hv_bd_color = (45, 70, 100, 255)

        self.button_ck_font_color = (200, 200, 200, 255)
        self.button_ck_bg_color = (50, 63, 88, 255)
        self.button_ck_bd_color = (60, 100, 150, 255)
        
        # ToolButton
        self.tool_button_bg_color = (35, 35, 35, 255)
        self.tool_button_bd_color = (55, 55, 55, 200)
        self.tool_button_bd = 1
        self.tool_button_pd = 10
        self.tool_button_rd = 6

        self.tool_button_hv_bg_color = (40, 45, 55, 255)
        self.tool_button_hv_bd_color = (45, 70, 100, 255)

        self.tool_button_ck_bg_color = (50, 63, 88, 255)
        self.tool_button_ck_bd_color = (60, 100, 150, 255)

        # ControlButton
        self.control_button_bg_color = (0, 0, 0, 0)
        self.control_button_bd_color = (0, 0, 0, 0)
        self.control_button_bd = 1
        self.control_button_pd = 10
        self.control_button_rd = 6

        self.control_button_hv_bg_color = (0, 0, 0, 0)
        self.control_button_hv_bd_color = (0, 0, 0, 0)

        self.control_button_ck_bg_color = (0, 0, 0, 0)
        self.control_button_ck_bd_color = (0, 0, 0, 0)

        # Input
        self.input_font_color = (200, 200, 200, 255)
        self.input_selection_color = (60, 100, 150, 100)
        self.input_bg_color = (17, 17, 17, 240)
        self.input_bd_color = (55, 55, 55, 200)
        self.input_bd = 1
        self.input_font = 'DejaVuSans.ttf'
        self.input_font_size = 14
        self.input_pd = 8
        self.input_rd = 6

        self.input_hv_font_color = (200, 200, 200, 255)
        self.input_hv_bg_color = (10, 10, 10, 240)
        self.input_hv_bd_color = (60, 100, 150, 255)

        self.input_ck_font_color = (200, 200, 200, 255)
        self.input_ck_bg_color = (10, 10, 10, 240)
        self.input_ck_bd_color = (80, 120, 170, 255)
        
        # Icon
        self.icon_pd = 10

        # CHECKED class
        self.cls_checked_font_color = (200, 200, 200, 255)
        self.cls_checked_bg_color = (30, 35, 40, 255)
        self.cls_checked_bd_color = (40, 70, 120, 255)

        self.cls_checked_hv_font_color = (200, 200, 200, 255)
        self.cls_checked_hv_bg_color = (30, 35, 40, 255)
        self.cls_checked_hv_bd_color = (60, 100, 150, 255)
    
        self.cls_checked_ck_font_color = (200, 200, 200, 255)
        self.cls_checked_ck_bg_color = (50, 63, 88, 255)
        self.cls_checked_ck_bd_color = (60, 100, 150, 255)


        # DEFAULT class
        self.cls_default_font_color = (200, 200, 200, 255)
        self.cls_default_bg_color = (40, 50, 70, 255)
        self.cls_default_bd_color = (60, 100, 150, 255)
        self.cls_default_bd = 2

        self.cls_default_hv_font_color = (200, 200, 200, 255)
        self.cls_default_hv_bg_color = (50, 63, 88, 255)
        self.cls_default_hv_bd_color = (60, 100, 150, 255)

        self.cls_default_ck_font_color = (200, 200, 200, 255)
        self.cls_default_ck_bg_color = (60, 80, 100, 255)
        self.cls_default_ck_bd_color = (60, 100, 150, 255)
            
        # DISABLED class
        self.cls_disabled_font_color = (100, 100, 100, 255)
        self.cls_disabled_bg_color = (40, 40, 40, 255)
        self.cls_disabled_bd_color = (60, 60, 60, 255)
        
        self.cls_disabled_hv_font_color = (100, 100, 100, 255)
        self.cls_disabled_hv_bg_color = (40, 40, 40, 255)
        self.cls_disabled_hv_bd_color = (60, 60, 60, 255)
        
        self.cls_disabled_ck_font_color = (100, 100, 100, 255)
        self.cls_disabled_ck_bg_color = (40, 40, 40, 255)
        self.cls_disabled_ck_bd_color = (60, 60, 60, 255)

        # ERROR class
        self.cls_error_font_color = (200, 200, 200, 255)
        self.cls_error_bg_color = (90, 40, 45, 255)
        self.cls_error_bd_color = (150, 70, 70, 255)
        
        self.cls_error_hv_font_color = (200, 200, 200, 255)
        self.cls_error_hv_bg_color = (98, 52, 60, 255)
        self.cls_error_hv_bd_color = (150, 70, 70, 255)
        
        self.cls_error_ck_font_color = (200, 200, 200, 255)
        self.cls_error_ck_bg_color = (120, 60, 75, 255)
        self.cls_error_ck_bd_color = (150, 70, 70, 255)
            
        # SUCCESS class
        self.cls_success_font_color = (200, 200, 200, 255)
        self.cls_success_bg_color = (40, 70, 50, 255)
        self.cls_success_bd_color = (60, 150, 100, 255)

        self.cls_success_hv_font_color = (200, 200, 200, 255)
        self.cls_success_hv_bg_color = (50, 88, 63, 255)
        self.cls_success_hv_bd_color = (60, 150, 100, 255)

        self.cls_success_ck_font_color = (200, 200, 200, 255)
        self.cls_success_ck_bg_color = (60, 100, 80, 255)
        self.cls_success_ck_bd_color = (60, 150, 100, 255)
            
        # WARNING class
        self.cls_warning_font_color = (200, 200, 200, 255)
        self.cls_warning_bg_color = (55, 55, 30, 255)
        self.cls_warning_bd_color = (110, 95, 35, 255)

        self.cls_warning_hv_font_color = (200, 200, 200, 255)
        self.cls_warning_hv_bg_color = (65, 65, 32, 255)
        self.cls_warning_hv_bd_color = (110, 95, 35, 255)

        self.cls_warning_ck_font_color = (200, 200, 200, 255)
        self.cls_warning_ck_bg_color = (80, 80, 40, 255)
        self.cls_warning_ck_bd_color = (110, 95, 35, 255)

