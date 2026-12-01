#!/usr/bin/env python3
from pathlib import Path


PATH = Path(__file__).resolve().parent.parent


class StyleGlitch(object):
    """..."""
    def __init__(self, platform) -> None:
        self.accent_color = (60, 100, 150, 255)
        
        # Frame
        self.frame_bg_color = (20, 20, 20, 250)
        self.frame_bd = 1
        self.frame_bd_color = (55, 55, 55, 200)
        self.frame_rd = 8, 8, 8, 8

        self.frame_in_bg_color = (20, 20, 20, 240)
        self.frame_in_bd_color = (55, 55, 55, 200)
    
        # SysFrame
        self.sys_frame_bg_color = (20, 20, 20, 240)
        self.sys_frame_bd = 1
        self.sys_frame_bd_color = (55, 55, 55, 200)
        self.sys_frame_rd = 8, 8, 8, 8

        self.sys_frame_in_bg_color = (20, 20, 20, 240)
        self.sys_frame_in_bd_color = (55, 55, 55, 200)
    
        # AppFrame
        self.app_frame_bg_color = (20, 20, 20, 240)
        self.app_frame_bd = 1
        self.app_frame_bd_color = (55, 55, 55, 200)
        self.app_frame_rd = 8, 8, 8, 8

        self.app_frame_in_bg_color = (20, 20, 20, 240)
        self.app_frame_in_bd_color = (55, 55, 55, 200)

        # Layout
        self.layout_bg_color = (10, 10, 10, 240)
        self.layout_bd = 1
        self.layout_bd_color = (10, 10, 10, 240)
        self.layout_rd = 4

        # DragArea
        self.drag_area_bg_color = (0, 0, 0, 0)  # (35, 35, 35, 100)
        self.drag_area_font_color = (200, 200, 200, 255)
        self.drag_area_font = 'DejaVuSans.ttf'
        self.drag_area_font_size = 12
        
        # Button
        self.button_font_color = (200, 200, 200, 255)
        self.button_bg_color = (35, 35, 35, 255)
        self.button_bd_color = (55, 55, 55, 200)
        self.button_bd = 1
        self.button_font = 'DejaVuSans.ttf'
        self.button_font_size = 12
        self.button_pd = 10
        self.button_rd = 6, 6, 6, 6

        self.button_hv_font_color = (200, 200, 200, 255)
        self.button_hv_bg_color = (40, 45, 55, 255)
        self.button_hv_bd_color = (45, 70, 100, 255)

        self.button_ck_font_color = (200, 200, 200, 255)
        self.button_ck_bg_color = (50, 63, 88, 255)
        self.button_ck_bd_color = (60, 100, 150, 255)
        
        # ToolButton
        self.tool_button_bg_color = (35, 35, 35, 255)
        self.tool_button_bd_color = (35, 35, 35, 255)  # (55, 55, 55, 200)
        self.tool_button_bd = 1
        self.tool_button_pd = 10
        self.tool_button_rd = 6, 6, 6, 6

        self.tool_button_hv_bg_color = (40, 45, 55, 255)
        self.tool_button_hv_bd_color = (45, 70, 100, 255)

        self.tool_button_ck_bg_color = (50, 63, 88, 255)
        self.tool_button_ck_bd_color = (60, 100, 150, 255)

        # ControlButton
        self.control_button_bg_color = (0, 0, 0, 0)
        self.control_button_bd_color = (0, 0, 0, 0)
        self.control_button_bd = 1
        self.control_button_pd = 10
        self.control_button_rd = 6, 6, 6, 6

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
        self.input_rd = 6, 6, 6, 6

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
