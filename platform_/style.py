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
                'background-color': self.stl.frame_bg_color,
                'border': self.stl.frame_bd,
                'border-color': self.stl.frame_bd_color,
                'radius': self.stl.frame_rd,
                'accent-color': self.stl.accent_color,
                },
            'INACTIVE': {
                'background-color': self.stl.frame_in_bg_color,
                'border-color': self.stl.frame_in_bd_color,
                },
            }
        
        self.SysFrame = {
            'BASE': {
                'background-color': self.stl.sys_frame_bg_color,
                'border': self.stl.sys_frame_bd,
                'border-color': self.stl.sys_frame_bd_color,
                'radius': self.stl.sys_frame_rd,
                'accent-color': self.stl.accent_color,
                },
            'INACTIVE': {
                'background-color': self.stl.sys_frame_in_bg_color,
                'border-color': self.stl.sys_frame_in_bd_color,
                },
            }
        
        self.AppFrame = {
            'BASE': {
                'background-color': self.stl.app_frame_bg_color,
                'border': self.stl.app_frame_bd,
                'border-color': self.stl.app_frame_bd_color,
                'radius': self.stl.app_frame_rd,
                'accent-color': self.stl.accent_color,
                },
            'INACTIVE': {
                'background-color': self.stl.app_frame_in_bg_color,
                'border-color': self.stl.app_frame_in_bd_color,
                },
            }
        
        self.Layout = {
            'BASE': {
                'background-color': self.stl.layout_bg_color,
                'border': self.stl.layout_bd,
                'border-color': self.stl.layout_bd_color,
                'radius': self.stl.layout_rd,
                },
            }
        
        self.DragArea = {
            'BASE': {
                'background-color': self.stl.drag_area_bg_color,
                'font-color': self.stl.drag_area_font_color,
                'font': self.stl.drag_area_font,
                'font-size': self.stl.drag_area_font_size,
                },
            }
        
        self.Button = {
            'BASE': {
                'font-color': self.stl.button_font_color,
                'background-color': self.stl.button_bg_color,
                'border-color': self.stl.button_bd_color,
                'border': self.stl.button_bd,
                'font': self.stl.button_font,
                'font-size': self.stl.button_font_size,
                'padding': self.stl.button_pd,
                'radius': self.stl.button_rd,
                },
            'HOVER': {
                'font-color': self.stl.button_hv_font_color,
                'background-color': self.stl.button_hv_bg_color,
                'border-color': self.stl.button_hv_bd_color,
                },
            'CLICKED': {
                'font-color': self.stl.button_ck_font_color,
                'background-color': self.stl.button_ck_bg_color,
                'border-color': self.stl.button_ck_bd_color,
                },
            }
        
        self.ToolButton = {
            'BASE': {
                'background-color': self.stl.tool_button_bg_color,
                'border-color': self.stl.tool_button_bd_color,
                'border': self.stl.tool_button_bd,
                'padding': self.stl.tool_button_pd,
                'radius': self.stl.tool_button_rd,
                },
            'HOVER': {
                'background-color': self.stl.tool_button_hv_bg_color,
                'border-color': self.stl.tool_button_hv_bd_color,
                },
            'CLICKED': {
                'background-color': self.stl.tool_button_ck_bg_color,
                'border-color': self.stl.tool_button_ck_bd_color,
                },
            }
        
        self.ControlButton = {
            'BASE': {
                'background-color': self.stl.control_button_bg_color,
                'border-color': self.stl.control_button_bd_color,
                'border': self.stl.control_button_bd,
                'padding': self.stl.control_button_pd,
                'radius': self.stl.control_button_rd,
                },
            'HOVER': {
                'background-color': self.stl.control_button_hv_bg_color,
                'border-color': self.stl.control_button_hv_bd_color,
                },
            'CLICKED': {
                'background-color': self.stl.control_button_ck_bg_color,
                'border-color': self.stl.control_button_ck_bd_color,
                },
            }
        
        self.Input = {
            'BASE': {
                'font-color': self.stl.input_font_color,
                'selection-color': self.stl.input_selection_color,
                'background-color': self.stl.input_bg_color,
                'border-color': self.stl.input_bd_color,
                'border': self.stl.input_bd,
                'font': self.stl.input_font,
                'font-size': self.stl.input_font_size,
                'padding': self.stl.input_pd,
                'radius': self.stl.input_rd,
                },
            'HOVER': {
                'font-color': self.stl.input_hv_font_color,
                'background-color': self.stl.input_hv_bg_color,
                'border-color': self.stl.input_hv_bd_color,
                },
            'CLICKED': {
                'font-color': self.stl.input_ck_font_color,
                'background-color': self.stl.input_ck_bg_color,
                'border-color': self.stl.input_ck_bd_color,
                },
            }
        
        self.Icon = {
            'BASE': {
                'padding': self.stl.icon_pd,
                },
            }
        
        self.classes = {
            'CHECKED': {
                'BASE': {
                    'font-color': self.stl.cls_checked_font_color,
                    'background-color': self.stl.cls_checked_bg_color,
                    'border-color': self.stl.cls_checked_bd_color,
                    },
                'HOVER': {
                    'font-color': self.stl.cls_checked_hv_font_color,
                    'background-color': self.stl.cls_checked_hv_bg_color,
                    'border-color': self.stl.cls_checked_hv_bd_color,
                    },
                'CLICKED': {
                    'font-color': self.stl.cls_checked_ck_font_color,
                    'background-color': self.stl.cls_checked_ck_bg_color,
                    'border-color': self.stl.cls_checked_ck_bd_color,
                    },
                },

            'DEFAULT': {
                'BASE': {
                    'font-color': self.stl.cls_default_font_color,
                    'background-color': self.stl.cls_default_bg_color,
                    'border-color': self.stl.cls_default_bd_color,
                    'border': self.stl.cls_default_bd,
                    },
                'HOVER': {
                    'font-color': self.stl.cls_default_hv_font_color,
                    'background-color': self.stl.cls_default_hv_bg_color,
                    'border-color': self.stl.cls_default_hv_bd_color,
                    },
                'CLICKED': {
                    'font-color': self.stl.cls_default_ck_font_color,
                    'background-color': self.stl.cls_default_ck_bg_color,
                    'border-color': self.stl.cls_default_ck_bd_color,
                    },
                },
            
            'DISABLED': {
                'BASE': {
                    'font-color': self.stl.cls_disabled_font_color,
                    'background-color': self.stl.cls_disabled_bg_color,
                    'border-color': self.stl.cls_disabled_bd_color,
                    },
                'HOVER': {
                    'font-color': self.stl.cls_disabled_hv_font_color,
                    'background-color': self.stl.cls_disabled_hv_bg_color,
                    'border-color': self.stl.cls_disabled_hv_bd_color,
                    },
                'CLICKED': {
                    'font-color': self.stl.cls_disabled_ck_font_color,
                    'background-color': self.stl.cls_disabled_ck_bg_color,
                    'border-color': self.stl.cls_disabled_ck_bd_color,
                    },
                },
            
            'ERROR': {
                'BASE': {
                    'font-color': self.stl.cls_error_font_color,
                    'background-color': self.stl.cls_error_bg_color,
                    'border-color': self.stl.cls_error_bd_color,
                    },
                'HOVER': {
                    'font-color': self.stl.cls_error_hv_font_color,
                    'background-color': self.stl.cls_error_hv_bg_color,
                    'border-color': self.stl.cls_error_hv_bd_color,
                    },
                'CLICKED': {
                    'font-color': self.stl.cls_error_ck_font_color,
                    'background-color': self.stl.cls_error_ck_bg_color,
                    'border-color': self.stl.cls_error_ck_bd_color,
                    },
                },
            
            'SUCCESS': {
                'BASE': {
                    'font-color': self.stl.cls_success_font_color,
                    'background-color': self.stl.cls_success_bg_color,
                    'border-color': self.stl.cls_success_bd_color,
                    },
                'HOVER': {
                    'font-color': self.stl.cls_success_hv_font_color,
                    'background-color': self.stl.cls_success_hv_bg_color,
                    'border-color': self.stl.cls_success_hv_bd_color,
                    },
                'CLICKED': {
                    'font-color': self.stl.cls_success_ck_font_color,
                    'background-color': self.stl.cls_success_ck_bg_color,
                    'border-color': self.stl.cls_success_ck_bd_color,
                    },
                },
            
            'WARNING': {
                'BASE': {
                    'font-color': self.stl.cls_warning_font_color,
                    'background-color': self.stl.cls_warning_bg_color,
                    'border-color': self.stl.cls_warning_bd_color,
                    },
                'HOVER': {
                    'font-color': self.stl.cls_warning_hv_font_color,
                    'background-color': self.stl.cls_warning_hv_bg_color,
                    'border-color': self.stl.cls_warning_hv_bd_color,
                    },
                'CLICKED': {
                    'font-color': self.stl.cls_warning_ck_font_color,
                    'background-color': self.stl.cls_warning_ck_bg_color,
                    'border-color': self.stl.cls_warning_ck_bd_color,
                    },
                },
            }
    
    def _plasma_style(self) -> None:
        from .style_plasma import StylePlasma
        self.stl = StylePlasma(self.platform)
    
    def _windows_style(self) -> None:
        self._glitch_style()
    
    def _glitch_style(self) -> None:
        from .style_glitch import StyleGlitch
        self.stl = StyleGlitch(self.platform)
