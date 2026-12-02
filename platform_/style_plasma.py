#!/usr/bin/env python3
from pathlib import Path
from ..tools import color

PATH = Path(__file__).resolve().parent.parent


class StylePlasma(object):
    """..."""
    def __init__(self, platform) -> None:
        self.accent_color = (60, 100, 150, 255)
        accent = self.accent_color
        font = 'DejaVuSans.ttf'
        font_size = 12
        font_color = color.plasma_color_to_rgba(
            platform._kde_globals['[Colors:Window]']['ForegroundNormal'],
            (200, 200, 200, 255))
        
        frame_bg_color = color.plasma_color_to_rgba(
            platform._kde_globals['[Colors:Window]']['BackgroundNormal'],
            (35, 35, 35, 255))
        frame_bd_color = color.lighten_rgba(frame_bg_color, 35)
        frame_rd = 6, 6, 6, 6

        cell_bg = color.lighten_rgba(frame_bg_color, 8)
        cell_hv_bg = color.mix_rgba(
            cell_bg, (accent[0], accent[1], accent[2], 10))
        cell_hv_bd = color.mix_rgba(
            frame_bd_color, (accent[0], accent[1], accent[2], 150))
        cell_rd = 6, 6, 6, 6

        cell_alt_bg = color.darken_rgba(frame_bg_color, 10)
        cell_alt_hv_bg = color.darken_rgba(frame_bg_color, 20)
        
        # Frame
        self.frame_bg_color = frame_bg_color
        self.frame_bd = 1
        self.frame_bd_color = frame_bd_color
        self.frame_rd = frame_rd

        self.frame_in_bg_color = frame_bd_color
        self.frame_in_bd_color = frame_bd_color
    
        # SysFrame
        self.sys_frame_bg_color = frame_bg_color
        self.sys_frame_bd = 1
        self.sys_frame_bd_color = frame_bd_color
        self.sys_frame_rd = frame_rd

        self.sys_frame_in_bg_color = frame_bd_color
        self.sys_frame_in_bd_color = frame_bd_color
    
        # AppFrame
        self.app_frame_bg_color = frame_bg_color
        self.app_frame_bd = 1
        self.app_frame_bd_color = frame_bd_color
        self.app_frame_rd = frame_rd

        self.app_frame_in_bg_color = frame_bd_color
        self.app_frame_in_bd_color = frame_bd_color

        # Layout
        self.layout_bg_color = frame_bg_color
        self.layout_bd = 1
        self.layout_bd_color = (10, 10, 10, 240)
        self.layout_rd = 2

        # DragArea
        self.drag_area_bg_color = (0, 0, 0, 0)  # (35, 35, 35, 100)
        self.drag_area_font_color = font_color
        self.drag_area_font = font
        self.drag_area_font_size = font_size
        
        # Button
        self.button_font_color = font_color
        self.button_bg_color = cell_bg
        self.button_bd_color = frame_bd_color
        self.button_bd = 1
        self.button_font = font
        self.button_font_size = font_size
        self.button_pd = 10
        self.button_rd = cell_rd

        self.button_hv_font_color = font_color
        self.button_hv_bg_color = cell_hv_bg
        self.button_hv_bd_color = cell_hv_bd

        self.button_ck_font_color = font_color
        self.button_ck_bg_color = (50, 63, 88, 255)
        self.button_ck_bd_color = (60, 100, 150, 255)
        
        # ToolButton
        self.tool_button_bg_color = cell_bg
        self.tool_button_bd_color = (0, 0, 0, 0)
        self.tool_button_bd = 1
        self.tool_button_pd = 10
        self.tool_button_rd = cell_rd

        self.tool_button_hv_bg_color = cell_hv_bg
        self.tool_button_hv_bd_color = cell_hv_bd

        self.tool_button_ck_bg_color = (50, 63, 88, 255)
        self.tool_button_ck_bd_color = (60, 100, 150, 255)

        # ControlButton
        self.control_button_bg_color = (0, 0, 0, 0)
        self.control_button_bd_color = (0, 0, 0, 0)
        self.control_button_bd = 1
        self.control_button_pd = 10
        self.control_button_rd = cell_rd

        self.control_button_hv_bg_color = (0, 0, 0, 0)
        self.control_button_hv_bd_color = (0, 0, 0, 0)

        self.control_button_ck_bg_color = (0, 0, 0, 0)
        self.control_button_ck_bd_color = (0, 0, 0, 0)

        # Input
        self.input_font_color = font_color
        self.input_selection_color = (60, 100, 150, 100)
        self.input_bg_color = cell_alt_bg
        self.input_bd_color = frame_bd_color
        self.input_bd = 1
        self.input_font = font
        self.input_font_size = font_size + 2
        self.input_pd = 8
        self.input_rd = cell_rd

        self.input_hv_font_color = font_color
        self.input_hv_bg_color = cell_alt_hv_bg
        self.input_hv_bd_color = cell_hv_bd

        self.input_ck_font_color = font_color
        self.input_ck_bg_color = cell_alt_hv_bg
        self.input_ck_bd_color = cell_hv_bd
        
        # Icon
        self.icon_pd = 10

        # CHECKED class
        self.cls_checked_font_color = font_color
        self.cls_checked_bg_color = (30, 35, 40, 255)
        self.cls_checked_bd_color = (40, 70, 120, 255)

        self.cls_checked_hv_font_color = font_color
        self.cls_checked_hv_bg_color = (30, 35, 40, 255)
        self.cls_checked_hv_bd_color = (60, 100, 150, 255)
    
        self.cls_checked_ck_font_color = font_color
        self.cls_checked_ck_bg_color = (50, 63, 88, 255)
        self.cls_checked_ck_bd_color = (60, 100, 150, 255)

        # DEFAULT class
        self.cls_default_font_color = font_color
        self.cls_default_bg_color = (40, 50, 70, 255)
        self.cls_default_bd_color = (60, 100, 150, 255)
        self.cls_default_bd = 2

        self.cls_default_hv_font_color = font_color
        self.cls_default_hv_bg_color = (50, 63, 88, 255)
        self.cls_default_hv_bd_color = (60, 100, 150, 255)

        self.cls_default_ck_font_color = font_color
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
        self.cls_error_font_color = font_color
        self.cls_error_bg_color = (90, 40, 45, 255)
        self.cls_error_bd_color = (150, 70, 70, 255)
        
        self.cls_error_hv_font_color = font_color
        self.cls_error_hv_bg_color = (98, 52, 60, 255)
        self.cls_error_hv_bd_color = (150, 70, 70, 255)
        
        self.cls_error_ck_font_color = font_color
        self.cls_error_ck_bg_color = (120, 60, 75, 255)
        self.cls_error_ck_bd_color = (150, 70, 70, 255)
            
        # SUCCESS class
        self.cls_success_font_color = font_color
        self.cls_success_bg_color = (40, 70, 50, 255)
        self.cls_success_bd_color = (60, 150, 100, 255)

        self.cls_success_hv_font_color = font_color
        self.cls_success_hv_bg_color = (50, 88, 63, 255)
        self.cls_success_hv_bd_color = (60, 150, 100, 255)

        self.cls_success_ck_font_color = font_color
        self.cls_success_ck_bg_color = (60, 100, 80, 255)
        self.cls_success_ck_bd_color = (60, 150, 100, 255)
            
        # WARNING class
        self.cls_warning_font_color = font_color
        self.cls_warning_bg_color = (55, 55, 30, 255)
        self.cls_warning_bd_color = (110, 95, 35, 255)

        self.cls_warning_hv_font_color = font_color
        self.cls_warning_hv_bg_color = (65, 65, 32, 255)
        self.cls_warning_hv_bd_color = (110, 95, 35, 255)

        self.cls_warning_ck_font_color = font_color
        self.cls_warning_ck_bg_color = (80, 80, 40, 255)
        self.cls_warning_ck_bd_color = (110, 95, 35, 255)
