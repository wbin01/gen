#!/usr/bin/env python3
import ctypes
import io
import math

from PIL import Image, ImageDraw
import cairosvg
import sdl3


class Drawer(object):
    """..."""
    def __init__(self, renderer, *args, **kwargs) -> None:
        """..."""
        self._renderer = renderer
        self._visual_level = 0

    def __repr__(self) -> str:
        return f'{self.__class__.__name__}()'

    def __str__(self) -> str:
        return self.__class__.__name__
    
    def apply_texture(self, texture, x, y, w, h) -> None:
        dest = sdl3.SDL_FRect(x, y, w, h)
        sdl3.SDL_RenderTexture(self._renderer, texture, None, dest)

    def clip_start(self, obj, scroll) -> None:
        sdl3.SDL_RenderClipEnabled(self._renderer)
        clip = sdl3.SDL_Rect(
            int(scroll.x) + obj.padding[3], int(scroll.y) + obj.padding[0],
            scroll.width - obj._padding_x, scroll.height - obj._padding_y)
        sdl3.SDL_SetRenderClipRect(self._renderer, ctypes.byref(clip))

    def clip_end(self) -> None:
        sdl3.SDL_SetRenderClipRect(
            self._renderer, ctypes.POINTER(sdl3.SDL_Rect)())
    
    def font(
            self, text, texture, font, size, color, elided=False, total_width=0
            ) -> tuple:
        font_hide = 'Hhqg'
        font_hide_box = font.getbbox(font_hide)

        text += font_hide
        bbox = font.getbbox(text if text else ' ')
        w = bbox[2] - bbox[0]
        h = bbox[3] - bbox[1]
        if h < size: h = size
        w -= font_hide_box[2] - font_hide_box[0]

        if elided:
            if w > total_width: w = total_width
        
        if h < 1: h = 1
        if w < 1: w = 1
        img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)

        draw.text((-bbox[0], -bbox[1]), text, font=font, fill=color)

        raw_bytes = img.tobytes()

        surface = sdl3.SDL_CreateSurfaceFrom(
            w, h, sdl3.SDL_PIXELFORMAT_RGBA32, raw_bytes, w * 4)

        if texture:
            sdl3.SDL_DestroyTexture(texture)

        texture = sdl3.SDL_CreateTextureFromSurface(self._renderer, surface)
        sdl3.SDL_DestroySurface(surface)

        return texture, w, h
    
    def font_cursor(self, x, y, size, cursor_x, color) -> None:
        sdl3.SDL_SetRenderDrawColor(
            self._renderer, color[0], color[1], color[2], color[3])
        
        cursor_x = x + cursor_x
        sdl3.SDL_RenderLine(
            self._renderer, cursor_x, y, cursor_x, y + size)

    def icon(self, path, w=None, h=None):
        png_data = cairosvg.svg2png(
            url=path,
            output_width=w,
            output_height=h,
        )

        img = Image.open(io.BytesIO(png_data)).convert("RGBA")

        w, h = img.size
        raw_bytes = img.tobytes()

        surface = sdl3.SDL_CreateSurfaceFrom(
            w,
            h,
            sdl3.SDL_PIXELFORMAT_RGBA32,
            raw_bytes,
            w * 4,
        )

        texture = sdl3.SDL_CreateTextureFromSurface(
            self._renderer,
            surface,
        )

        sdl3.SDL_DestroySurface(surface)

        return texture  # , w, h

    def icon_bkp(self, path, size):
        png_data = cairosvg.svg2png(
            url=path,
            output_width=size,
            output_height=size,
        )

        img = Image.open(io.BytesIO(png_data)).convert('RGBA')

        raw_bytes = img.tobytes()

        surface = sdl3.SDL_CreateSurfaceFrom(
            size,
            size,
            sdl3.SDL_PIXELFORMAT_RGBA32,
            raw_bytes,
            size * 4,
        )

        texture = sdl3.SDL_CreateTextureFromSurface(
            self._renderer,
            surface,
        )

        sdl3.SDL_DestroySurface(surface)

        return texture

    def image(self) -> None:
        """..."""
        pass

    def rect(
            self, x: int, y: int, w: int, h: int,
            color=(0, 0, 0, 255), r: int = 8, aa: int = 1) -> None:
        """..."""
        if h < 1: h = 1
        if w < 1: w = 1
        if self._visual_level >= 1:
            self._rounded_rect_antialiasing(x, y, w, h, color, r)
        else:
            self._rounded_rect(x, y, w, h, color, r)
    
    def texture(self, texture, w, h, draw, state = None) -> None:
        if h < 1: h = 1
        if w < 1: w = 1

        if texture: sdl3.SDL_DestroyTexture(texture)

        texture = sdl3.SDL_CreateTexture(
            self._renderer,
            sdl3.SDL_PIXELFORMAT_RGBA32,
            sdl3.SDL_TEXTUREACCESS_TARGET,
            w, h)
        
        sdl3.SDL_SetTextureScaleMode(texture, sdl3.SDL_SCALEMODE_LINEAR)

        old_target = sdl3.SDL_GetRenderTarget(self._renderer)
        sdl3.SDL_SetRenderTarget(self._renderer, texture)

        sdl3.SDL_SetRenderDrawColor(self._renderer, 0, 0, 0, 0)
        sdl3.SDL_RenderClear(self._renderer)

        # if blend:
        #     sdl3.SDL_SetRenderDrawBlendMode(
        #         self._renderer, sdl3.SDL_BLENDMODE_AD)
        if state:
            draw(state)
        else:
            draw()
        # sdl3.SDL_SetRenderDrawBlendMode(
        #     self._renderer, sdl3.SDL_BLENDMODE_NONE)

        sdl3.SDL_SetRenderTarget(self._renderer, old_target)
        
        return texture
    
    def reset_texture(self, texture) -> None:
        if texture: sdl3.SDL_DestroyTexture(texture)
        return None
    
    def _corner_filled_circle(self, cx, cy, r):
        r = int(r)
        for dy in range(-r, r + 1):
            dx = int((r*r - dy*dy) ** 0.5)
            sdl3.SDL_RenderLine(
                self._renderer, cx - dx, cy + dy, cx + dx, cy + dy)

    def _rounded_rect_antialiasing(
            self, x: float, y: float, w: float, h: float, 
            # r_tl: float, r_tr: float, r_br: float, r_bl: float, 
            color=(255, 255, 255, 255), r: int = 8, segments: int = 16, aa_width: float = 0.5):
        """
        Desenha um retângulo arredondado com cantos individuais, antialiasing suave
        e ZERO halo/sombra quando sobreposto à mesma cor (via Alpha Pré-Multiplicado).
        """
        r_tl = r
        r_tr = r
        r_br = r
        r_bl = r
        # Correção: acessando os índices da tupla color corretamente
        a_raw = color[3] if len(color) > 3 else 255
        if a_raw <= 0:
            return  # Totalmente invisível, não precisa desenhar nada

        max_r = min(w / 2.0, h / 2.0)
        r_tl = max(0.0, min(r_tl, max_r))
        r_tr = max(0.0, min(r_tr, max_r))
        r_br = max(0.0, min(r_br, max_r))
        r_bl = max(0.0, min(r_bl, max_r))

        # Normaliza 0.0 - 1.0
        a_norm = a_raw / 255.0
        # Pré-multiplica RGB pelo Alpha para evitar o escurecimento nas bordas
        r_pre = (color[0] / 255.0) * a_norm
        g_pre = (color[1] / 255.0) * a_norm
        b_pre = (color[2] / 255.0) * a_norm

        inner_color = sdl3.SDL_FColor(r_pre, g_pre, b_pre, a_norm)
        # Na borda externa, RGB também precisa ser 0.0 no modo pré-multiplicado!
        # outer_color = sdl3.SDL_FColor(0.0, 0.0, 0.0, 0.0)
        outer_color = sdl3.SDL_FColor(r_pre, g_pre, b_pre, 0.0)

        inner_points = []
        outer_points = []
        half_aa = aa_width / 2.0

        corners = [
            (x + w - r_tr, y + r_tr,     r_tr, -math.pi / 2, 0.0),            # Top-Right
            (x + w - r_br, y + h - r_br, r_br, 0.0,          math.pi / 2),    # Bottom-Right
            (x + r_bl,     y + h - r_bl, r_bl, math.pi / 2,  math.pi),        # Bottom-Left
            (x + r_tl,     y + r_tl,     r_tl, math.pi,      3 * math.pi / 2) # Top-Left
        ]

        for cx, cy, r, start_angle, end_angle in corners:
            if r <= 0:
                mid_angle = (start_angle + end_angle) / 2.0
                dx = math.cos(mid_angle) * half_aa * math.sqrt(2)
                dy = math.sin(mid_angle) * half_aa * math.sqrt(2)
                inner_points.append((cx - dx, cy - dy))
                outer_points.append((cx + dx, cy + dy))
            else:
                for i in range(segments + 1):
                    angle = start_angle + (end_angle - start_angle) * (i / segments)
                    cos_a = math.cos(angle)
                    sin_a = math.sin(angle)
                    
                    r_in = max(0.0, r - half_aa)
                    r_out = r + half_aa
                    
                    inner_points.append((cx + cos_a * r_in, cy + sin_a * r_in))
                    outer_points.append((cx + cos_a * r_out, cy + sin_a * r_out))

        n = len(inner_points)
        total_vertices = 1 + (n * 2)
        vertices = (sdl3.SDL_Vertex * total_vertices)()

        # Vértice 0: Centro
        vertices[0].position.x = x + w / 2.0
        vertices[0].position.y = y + h / 2.0
        vertices[0].color = inner_color

        # Preenche os anéis interno e externo
        for i in range(n):
            vertices[1 + i].position.x = inner_points[i][0]
            vertices[1 + i].position.y = inner_points[i][1]
            vertices[1 + i].color = inner_color

            vertices[1 + n + i].position.x = outer_points[i][0]
            vertices[1 + n + i].position.y = outer_points[i][1]
            vertices[1 + n + i].color = outer_color

        total_indices = n * 9
        indices = (ctypes.c_int * total_indices)()

        for i in range(n):
            next_i = (i + 1) % n
            in_curr, in_next = 1 + i, 1 + next_i
            out_curr, out_next = 1 + n + i, 1 + n + next_i

            base = i * 9
            indices[base + 0], indices[base + 1], indices[base + 2] = 0, in_curr, in_next
            indices[base + 3], indices[base + 4], indices[base + 5] = in_curr, out_curr, in_next
            indices[base + 6], indices[base + 7], indices[base + 8] = in_next, out_curr, out_next

        # Guarda o blend mode atual para restaurar depois
        old_blend = sdl3.SDL_BlendMode()
        sdl3.SDL_GetRenderDrawBlendMode(self._renderer, ctypes.byref(old_blend))

        # Ativa o Blend Pré-Multiplicado
        sdl3.SDL_SetRenderDrawBlendMode(self._renderer, sdl3.SDL_BLENDMODE_BLEND_PREMULTIPLIED)
        # sdl3.SDL_SetRenderDrawBlendMode(self._renderer, sdl3.SDL_BLENDMODE_BLEND)
        
        sdl3.SDL_RenderGeometry(self._renderer, None, vertices, total_vertices, indices, total_indices)

        # Restaura o blend mode original
        sdl3.SDL_SetRenderDrawBlendMode(self._renderer, old_blend)
        # sdl3.SDL_SetRenderDrawBlendMode(self._renderer, sdl3.SDL_BLENDMODE_NONE)

    def _rounded_rect(
            self, x: float, y: float, w: float, h: float, 
            # r_tl: float, r_tr: float, r_br: float, r_bl: float, 
            color=(255, 255, 255, 255), r: int = 8, segments: int = 12):
        """
        Desenha um retângulo preenchido com raios individuais para cada canto usando SDL_RenderGeometry.
        
        Parâmetros:
        - renderer: O ponteiro SDL_Renderer.
        - x, y, w, h: Posição e dimensões do retângulo.
        - r_tl: Raio superior esquerdo (Top-Left).
        - r_tr: Raio superior direito (Top-Right).
        - r_br: Raio inferior direito (Bottom-Right).
        - r_bl: Raio inferior esquerdo (Bottom-Left).
        - color: Tupla RGBA (0-255).
        - segments: Quantidade de subdivisões por canto (maior = mais suave).
        """
        r_tl = r
        r_tr = r
        r_br = r
        r_bl = r
        # Limita os raios para não ultrapassarem a metade da largura ou altura
        max_r = min(w / 2.0, h / 2.0)
        r_tl = max(0.0, min(r_tl, max_r))
        r_tr = max(0.0, min(r_tr, max_r))
        r_br = max(0.0, min(r_br, max_r))
        r_bl = max(0.0, min(r_bl, max_r))

        # Converte cor de 0-255 para SDL_FColor (0.0 - 1.0)
        fcolor = sdl3.SDL_FColor(
            color[0] / 255.0,
            color[1] / 255.0,
            color[2] / 255.0,
            (color[3] if len(color) > 3 else 255) / 255.0
        )

        # Lista de pontos do contorno
        perimeter_points = []

        # Configuração dos 4 cantos: (centro_x, centro_y, raio, angulo_inicial, angulo_final)
        corners = [
            (x + w - r_tr, y + r_tr,     r_tr, -math.pi / 2, 0.0),          # Superior Direito
            (x + w - r_br, y + h - r_br, r_br, 0.0,          math.pi / 2),  # Inferior Direito
            (x + r_bl,     y + h - r_bl, r_bl, math.pi / 2,  math.pi),      # Inferior Esquerdo
            (x + r_tl,     y + r_tl,     r_tl, math.pi,      3 * math.pi / 2) # Superior Esquerdo
        ]

        for cx, cy, r, start_angle, end_angle in corners:
            if r <= 0:
                perimeter_points.append((cx, cy))
            else:
                for i in range(segments + 1):
                    angle = start_angle + (end_angle - start_angle) * (i / segments)
                    px = cx + math.cos(angle) * r
                    py = cy + math.sin(angle) * r
                    perimeter_points.append((px, py))

        # Prepara os vértices para o SDL_RenderGeometry
        num_perimeter = len(perimeter_points)
        total_vertices = num_perimeter + 1  # +1 para o vértice central

        VertexArray = sdl3.SDL_Vertex * total_vertices
        vertices = VertexArray()

        # Vértice 0: Centro do retângulo (pivô do leque de triângulos)
        vertices[0].position.x = x + w / 2.0
        vertices[0].position.y = y + h / 2.0
        vertices[0].color = fcolor

        # Demais vértices: Contorno
        for i, (px, py) in enumerate(perimeter_points):
            vertices[i + 1].position.x = px
            vertices[i + 1].position.y = py
            vertices[i + 1].color = fcolor

        # Cria os índices para formar os triângulos conectando o centro ao contorno
        num_indices = num_perimeter * 3
        IndexArray = ctypes.c_int * num_indices
        indices = IndexArray()

        for i in range(num_perimeter):
            next_i = (i + 1) % num_perimeter
            indices[i * 3 + 0] = 0           # Centro
            indices[i * 3 + 1] = i + 1       # Ponto atual
            indices[i * 3 + 2] = next_i + 1  # Próximo ponto

        # Renderiza a geometria na tela
        sdl3.SDL_RenderGeometry(
            self._renderer,
            None,             # Sem textura (cor sólida)
            vertices,
            total_vertices,
            indices,
            num_indices
        )

    def _rounded_rect_antialiasing_bkp(
            self, x: int, y: int, w: int, h: int,
            color=(0, 0, 0, 255), r: int = 8, aa: int = 1) -> None:

        w, h = int(w), int(h)
        r = int(min(r, (w - 1)/2, (h - 1)/2))
        if (w - 2*r) % 2 != 0: w -= 1

        cr, cg, cb, ca = color
        r = min(r, w / 2, h / 2)
        sdl3.SDL_SetRenderDrawColor(self._renderer, cr, cg, cb, ca)

        # Body
        sdl3.SDL_RenderFillRect(
            self._renderer, sdl3.SDL_FRect(x + r, y, w - 2*r, h))

        sdl3.SDL_RenderFillRect(
            self._renderer,sdl3.SDL_FRect(x, y + r, w, h - 2*r))

        # Center
        corners = [
            (x + r,         y + r,         -1, -1),  # TL
            (x + w - r - 1, y + r,          1, -1),  # TR
            (x + r,         y + h - r - 1, -1,  1),  # BL
            (x + w - r - 1, y + h - r - 1,  1,  1)]  # BR

        # Circle (1/4 fill)
        for cx, cy, sx, sy in corners:
            for dy in range(0, r):  # range(0, r+1):
                for dx in range(0, r):  # range(0, r+1):
                    if dx*dx + dy*dy <= r*r:
                        px = cx + dx * sx
                        py = cy + dy * sy
                        sdl3.SDL_RenderPoint(self._renderer, px, py)
        # AA
        if aa > 0:
            sdl3.SDL_SetRenderDrawBlendMode(
                self._renderer, sdl3.SDL_BLENDMODE_BLEND)

            for cx, cy, sx, sy in corners:
                for dy in range(0, r+aa+1):
                    for dx in range(0, r+aa+1):

                        dist2 = dx*dx + dy*dy
                        r2 = r*r
                        outer2 = (r+aa)*(r+aa)

                        if r2 < dist2 <= outer2:
                            dist = math.sqrt(dist2)
                            edge = (r + aa) - dist
                            alpha = int(ca * (edge / aa))

                            if alpha > 0:
                                sdl3.SDL_SetRenderDrawColor(
                                    self._renderer, cr, cg, cb, alpha)
                                px = cx + dx * sx
                                py = cy + dy * sy
                                sdl3.SDL_RenderPoint(self._renderer, px, py)

            sdl3.SDL_SetRenderDrawBlendMode(
                self._renderer, sdl3.SDL_BLENDMODE_NONE)
        # SDL2
        #     SDL_RenderDrawLine
        #     SDL_RenderDrawPoint
        # SDL3 (float)
        #     SDL_RenderLine
        #     SDL_RenderPoint
        #     SDL_RenderLines
        #     SDL_RenderPoints

    def _rounded_rect_bkp(
            self, x, y, w, h, color, r: int = 0,
            top_left: int = None, top_right: int = None,
            bottom_right: int = None, bottom_left: int = None):

        tl = tr = br = bl = r
        rmax = min(w / 2, h / 2)
        tl = min(tl, rmax)
        tr = min(tr, rmax)
        br = min(br, rmax)
        bl = min(bl, rmax)

        sdl3.SDL_SetRenderDrawColor(self._renderer, *color)

        # Middle
        sdl3.SDL_RenderFillRect(
            self._renderer, sdl3.SDL_FRect(x + tl, y, w - tl - tr, h))
        
        # Left
        sdl3.SDL_RenderFillRect(
            self._renderer, sdl3.SDL_FRect(x, y + tl, tl, h - tl - bl))
        
        # Right
        sdl3.SDL_RenderFillRect(
            self._renderer,
            sdl3.SDL_FRect(x + w - tr, y + tr, tr, h - tr - br))

        # Corners circles
        if tl:
            self._corner_filled_circle(x + tl, y + tl, tl)
        if tr:
            self._corner_filled_circle(x + w - tr - 1, y + tr, tr)
        if br:
            self._corner_filled_circle(x + w - br - 1, y + h - br - 1, br)
        if bl:
            self._corner_filled_circle(x + bl, y + h - bl - 1, bl)
