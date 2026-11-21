import os
import math
from PIL import Image, ImageDraw, ImageFilter

def cubic_bezier(p0, p1, p2, p3, steps=30):
    points = []
    for i in range(steps + 1):
        t = i / steps
        t2 = t * t
        t3 = t2 * t
        mt = 1 - t
        mt2 = mt * mt
        mt3 = mt2 * mt
        x = mt3 * p0[0] + 3 * mt2 * t * p1[0] + 3 * mt * t2 * p2[0] + t3 * p3[0]
        y = mt3 * p0[1] + 3 * mt2 * t * p1[1] + 3 * mt * t2 * p2[1] + t3 * p3[1]
        points.append((x, y))
    return points

def create_mossy_master_icon(output_path, target_size=1024):
    scale = 2
    size = target_size * scale # 2048x2048 canvas
    cx, cy = size // 2, size // 2

    # 1. Warm organic cream ivory background with soft botanical gradient
    bg = Image.new("RGBA", (size, size), (252, 249, 242, 255))
    g_draw = ImageDraw.Draw(bg)
    
    # Soft mint-sage radial glow in center
    max_r = int(size * 0.72)
    for r in range(max_r, 0, -6):
        t = r / max_r
        # #FAF6ED -> #EBF4E7 (fresh light botanical cream)
        cr = int(238 + (252 - 238) * t)
        cg = int(248 + (249 - 248) * t)
        cb = int(235 + (242 - 235) * t)
        g_draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(cr, cg, cb, 255))
    
    # Elegant botanical circular badge ring
    badge_r = int(size * 0.435)
    g_draw.ellipse(
        [cx - badge_r, cy - badge_r, cx + badge_r, cy + badge_r],
        outline=(210, 228, 202, 190),
        width=int(7 * scale)
    )
    # Subtle decorative leaf accent dots along the ring
    num_dots = 24
    for i in range(num_dots):
        ang = i * (2 * math.pi / num_dots)
        dx = cx + int((badge_r + 18 * scale) * math.cos(ang))
        dy = cy + int((badge_r + 18 * scale) * math.sin(ang))
        g_draw.ellipse([dx - 4 * scale, dy - 4 * scale, dx + 4 * scale, dy + 4 * scale], fill=(182, 208, 172, 160))

    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    img.paste(bg, (0, 0))

    # Mascot coordinate space: 160x160 grid mapped to center
    S = (size * 0.73) / 160.0
    ox = cx - 80.0 * S
    oy = (cy + 28 * scale) - 80.0 * S

    def M(x, y):
        return (ox + x * S, oy + y * S)

    # 2. Soft Drop Shadow beneath Mossy
    shadow_layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    sh_draw = ImageDraw.Draw(shadow_layer)
    shadow_center = M(80, 144)
    sw, sh = 114.0 * S, 24.0 * S
    sh_draw.ellipse(
        [shadow_center[0] - sw / 2, shadow_center[1] - sh / 2,
         shadow_center[0] + sw / 2, shadow_center[1] + sh / 2],
        fill=(38, 55, 36, 75)
    )
    shadow_layer = shadow_layer.filter(ImageFilter.GaussianBlur(16 * scale))
    img.alpha_composite(shadow_layer)

    # 3. Fluffy Body: Pear-dumpling blob shape with soft cloud-like perimeter puffs
    body_poly = []
    body_poly += cubic_bezier(M(80, 36), M(106, 36), M(126, 54), M(128, 76))
    body_poly += cubic_bezier(M(128, 76), M(130, 92), M(138, 108), M(134, 124))
    body_poly += cubic_bezier(M(134, 124), M(130, 138), M(114, 144), M(98, 144))
    body_poly += cubic_bezier(M(98, 144), M(88, 144), M(72, 144), M(62, 144))
    body_poly += cubic_bezier(M(62, 144), M(46, 144), M(30, 138), M(26, 124))
    body_poly += cubic_bezier(M(26, 124), M(22, 108), M(30, 92), M(32, 76))
    body_poly += cubic_bezier(M(32, 76), M(34, 54), M(54, 36), M(80, 36))

    body_mask = Image.new("L", (size, size), 0)
    bm_draw = ImageDraw.Draw(body_mask)
    bm_draw.polygon(body_poly, fill=255)

    # Soft fluffy texture puffs along the edge
    puff_coords = [
        (80, 36), (94, 40), (108, 48), (120, 60), (127, 74), (130, 90),
        (134, 106), (134, 120), (126, 134), (112, 142), (98, 144), (80, 145),
        (62, 144), (48, 142), (34, 134), (26, 120), (26, 106), (30, 90),
        (33, 74), (40, 60), (52, 48), (66, 40)
    ]
    for px, py in puff_coords:
        pt = M(px, py)
        pr = 10.5 * S
        bm_draw.ellipse([pt[0] - pr, pt[1] - pr, pt[0] + pr, pt[1] + pr], fill=255)

    # Rich 3D gradient fill for body:
    # Vibrant Moss: #A8D196 (top highlight) -> #82A475 (mid sage) -> #53744A (rich base shadow)
    body_grad = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    bg_grad_draw = ImageDraw.Draw(body_grad)
    
    min_y = int(M(80, 24)[1])
    max_y = int(M(80, 156)[1])
    for y in range(size):
        if y < min_y:
            f = 0.0
        elif y > max_y:
            f = 1.0
        else:
            f = (y - min_y) / (max_y - min_y)
        
        if f < 0.48:
            lf = f / 0.48
            cr = int(168 + (130 - 168) * lf)
            cg = int(209 + (164 - 209) * lf)
            cb = int(150 + (117 - 150) * lf)
        else:
            lf = (f - 0.48) / 0.52
            cr = int(130 + (83 - 130) * lf)
            cg = int(164 + (116 - 164) * lf)
            cb = int(117 + (74 - 117) * lf)
            
        bg_grad_draw.line([(0, y), (size, y)], fill=(cr, cg, cb, 255))

    body_layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    body_layer.paste(body_grad, (0, 0), mask=body_mask)

    bl_draw = ImageDraw.Draw(body_layer)
    # Crisp outer outline
    bl_draw.polygon(body_poly, outline=(83, 116, 74, 180), width=int(2.5 * scale))

    # Stipple velvet moss dots
    dots = [
        (42.0, 58.0, 2.2, True), (48.0, 64.0, 1.8, False), (36.0, 72.0, 2.5, False),
        (38.0, 84.0, 2.0, True), (32.0, 98.0, 2.4, False), (36.0, 114.0, 2.8, True),
        (46.0, 128.0, 2.0, False), (118.0, 58.0, 2.0, True), (122.0, 70.0, 2.6, False),
        (126.0, 88.0, 2.2, True), (124.0, 106.0, 2.8, False), (116.0, 122.0, 2.4, True),
        (106.0, 132.0, 2.0, False), (68.0, 44.0, 1.6, True), (92.0, 44.0, 1.6, False),
    ]
    for dx, dy, dr, is_light in dots:
        dpt = M(dx, dy)
        rad = dr * S
        col = (195, 230, 182, 180) if is_light else (65, 95, 56, 160)
        bl_draw.ellipse([dpt[0] - rad, dpt[1] - rad, dpt[0] + rad, dpt[1] + rad], fill=col)

    # 4. Cute resting little arms on sides of body
    # Left nub
    l_arm_c = M(31, 98)
    l_arm_w, l_arm_h = 10.0 * S, 14.0 * S
    bl_draw.ellipse(
        [l_arm_c[0] - l_arm_w/2, l_arm_c[1] - l_arm_h/2, l_arm_c[0] + l_arm_w/2, l_arm_c[1] + l_arm_h/2],
        fill=(135, 172, 122, 255),
        outline=(83, 116, 74, 220),
        width=int(2 * scale)
    )
    # Right nub
    r_arm_c = M(129, 98)
    r_arm_w, r_arm_h = 10.0 * S, 14.0 * S
    bl_draw.ellipse(
        [r_arm_c[0] - r_arm_w/2, r_arm_c[1] - r_arm_h/2, r_arm_c[0] + r_arm_w/2, r_arm_c[1] + r_arm_h/2],
        fill=(135, 172, 122, 255),
        outline=(83, 116, 74, 220),
        width=int(2 * scale)
    )

    img.alpha_composite(body_layer)

    # 5. Sprout & Leaves on Head (Lush botanical sprout)
    sprout_layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    sp_draw = ImageDraw.Draw(sprout_layer)

    # Stem
    stem_start = M(80, 39)
    stem_end = M(78, 23)
    sp_draw.line([stem_start, stem_end], fill=(75, 118, 50, 255), width=int(5.5 * scale))

    def draw_sprout_leaf(draw_obj, base_pt, rot_deg, length, width, fill_col, outline_col, spine_col):
        ang = math.radians(rot_deg)
        cos_a = math.cos(ang)
        sin_a = math.sin(ang)

        p0 = (0, 0)
        p1 = (-width * 0.95, -length * 0.18)
        p2 = (-width * 1.05, -length * 0.88)
        p3 = (0, -length)
        left_side = cubic_bezier(p0, p1, p2, p3, steps=18)

        p4 = (width * 0.75, -length * 0.75)
        p5 = (width * 0.6, -length * 0.18)
        p6 = (0, 0)
        right_side = cubic_bezier(p3, p4, p5, p6, steps=18)

        poly = []
        for lx, ly in (left_side + right_side):
            gx = base_pt[0] + (lx * cos_a - ly * sin_a)
            gy = base_pt[1] + (lx * sin_a + ly * cos_a)
            poly.append((gx, gy))

        draw_obj.polygon(poly, fill=fill_col, outline=outline_col)

        # Spine highlight
        spine = []
        for i in range(12):
            t = i / 11.0
            ly = -length * 0.85 * t
            gx = base_pt[0] - ly * sin_a
            gy = base_pt[1] + ly * cos_a
            spine.append((gx, gy))
        draw_obj.line(spine, fill=spine_col, width=max(2, int(2.8 * scale)))

    # Left Leaf (curving gracefully left)
    draw_sprout_leaf(
        sp_draw, stem_end, -26,
        length=32 * S, width=15 * S,
        fill_col=(102, 160, 68, 255),
        outline_col=(62, 98, 42, 255),
        spine_col=(165, 218, 128, 230)
    )
    # Right Leaf (curving right)
    draw_sprout_leaf(
        sp_draw, M(81, 25), 28,
        length=28 * S, width=13 * S,
        fill_col=(116, 178, 78, 255),
        outline_col=(62, 98, 42, 255),
        spine_col=(176, 228, 138, 230)
    )

    # Translucent Dewdrop on right leaf
    dew_center = M(93, 11)
    dew_r = 2.8 * S
    sp_draw.ellipse(
        [dew_center[0] - dew_r, dew_center[1] - dew_r, dew_center[0] + dew_r, dew_center[1] + dew_r],
        fill=(220, 248, 255, 235),
        outline=(135, 195, 215, 220),
        width=int(1.2 * scale)
    )
    sp_draw.ellipse(
        [dew_center[0] - dew_r * 0.45, dew_center[1] - dew_r * 0.45, dew_center[0], dew_center[1]],
        fill=(255, 255, 255, 255)
    )

    img.alpha_composite(sprout_layer)

    # 6. Face: Rosy Cheeks, Big Shiny Kawaii Eyes & Sweet Curved Smile
    face_layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    f_draw = ImageDraw.Draw(face_layer)

    # Rosy Cheeks: Soft peach blushing ovals
    lc = M(46, 92)
    rc = M(114, 92)
    cw = 15.0 * S
    ch = 10.5 * S
    for step in range(12, 0, -1):
        frac = step / 12.0
        alpha = int(145 * (1 - frac * 0.6))
        w = cw * frac
        h = ch * frac
        f_draw.ellipse([lc[0] - w/2, lc[1] - h/2, lc[0] + w/2, lc[1] + h/2], fill=(248, 172, 154, alpha))
        f_draw.ellipse([rc[0] - w/2, rc[1] - h/2, rc[0] + w/2, rc[1] + h/2], fill=(248, 172, 154, alpha))

    # Eyes: Solid dark glossy eyes with expressive white glints
    left_eye = M(62, 75)
    right_eye = M(98, 75)
    eye_r = 8.5 * S

    for ec in [left_eye, right_eye]:
        # Glossy dark pupil
        f_draw.ellipse(
            [ec[0] - eye_r, ec[1] - eye_r, ec[0] + eye_r, ec[1] + eye_r],
            fill=(38, 52, 38, 255)
        )
        # Big sparkle glint (top-left)
        g1_r = eye_r * 0.46
        g1_pos = (ec[0] - eye_r * 0.32, ec[1] - eye_r * 0.32)
        f_draw.ellipse(
            [g1_pos[0] - g1_r, g1_pos[1] - g1_r, g1_pos[0] + g1_r, g1_pos[1] + g1_r],
            fill=(255, 255, 255, 255)
        )
        # Small sparkle glint (bottom-right)
        g2_r = eye_r * 0.22
        g2_pos = (ec[0] + eye_r * 0.38, ec[1] + eye_r * 0.38)
        f_draw.ellipse(
            [g2_pos[0] - g2_r, g2_pos[1] - g2_r, g2_pos[0] + g2_r, g2_pos[1] + g2_r],
            fill=(255, 255, 255, 235)
        )

    # Smile: Adorable curved happy smile ᴗ
    # Path curving smoothly downwards from (72, 93) -> (80, 102) -> (88, 93)
    p_start = M(72, 93)
    p_mid = M(80, 102)
    p_end = M(88, 93)

    smile_curve = []
    steps = 24
    for i in range(steps + 1):
        t = i / steps
        # Quadratic bezier
        mt = 1 - t
        sx = mt * mt * p_start[0] + 2 * mt * t * p_mid[0] + t * t * p_end[0]
        sy = mt * mt * p_start[1] + 2 * mt * t * p_mid[1] + t * t * p_end[1]
        smile_curve.append((sx, sy))

    # Stroke the sweet smile
    f_draw.line(smile_curve, fill=(38, 52, 38, 255), width=max(3, int(3.6 * scale)))

    img.alpha_composite(face_layer)

    # 7. Subtle Golden Discovery Sparkles
    spk_layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    spk_draw = ImageDraw.Draw(spk_layer)

    def draw_star(draw_obj, center, r, color):
        x, y = center
        pts = [
            (x, y - r), (x + r * 0.28, y - r * 0.28),
            (x + r, y), (x + r * 0.28, y + r * 0.28),
            (x, y + r), (x - r * 0.28, y + r * 0.28),
            (x - r, y), (x - r * 0.28, y - r * 0.28),
        ]
        draw_obj.polygon(pts, fill=color)

    draw_star(spk_draw, (cx + int(310 * scale), cy - int(240 * scale)), int(22 * scale), (239, 207, 121, 240))
    draw_star(spk_draw, (cx - int(320 * scale), cy - int(180 * scale)), int(16 * scale), (180, 220, 165, 210))
    draw_star(spk_draw, (cx + int(160 * scale), cy - int(350 * scale)), int(13 * scale), (255, 245, 180, 240))

    img.alpha_composite(spk_layer)

    # Downsample with LANCZOS to 1024x1024
    final_icon = img.resize((target_size, target_size), Image.Resampling.LANCZOS)
    
    # Flatten to pure RGB (no transparency, required by iOS App Store)
    final_rgb = Image.new("RGB", (target_size, target_size), (252, 249, 242))
    final_rgb.paste(final_icon, mask=final_icon.split()[3])

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    final_rgb.save(output_path, "PNG")
    print(f"Generated {output_path} ({target_size}x{target_size})")
    return final_rgb

if __name__ == "__main__":
    create_mossy_master_icon("assets/icons/app_icon.png", 1024)
