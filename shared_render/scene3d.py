"""true 3d geometry projection, automatic hidden-line removal, and vector rendering via typst."""

from __future__ import annotations

import math
from pathlib import Path
from typing import Iterable, Sequence

import numpy as np

from .typst_core import BLACK, BLUE, GRAY, INK, RED, SLATE, TEAL, TypstCanvas


Vec3 = tuple[float, float, float]


def _norm(v: np.ndarray) -> np.ndarray:
    n = float(np.linalg.norm(v))
    return v / n if n > 1e-12 else v


class Scene3D:
    """3d vector scene with face-normal hidden-line removal and clean oxyz rendering."""

    def __init__(
        self,
        width_pt: float = 280.0,
        height_pt: float = 225.0,
        mode: str = "oblique",
        elev_deg: float = 22.0,
        azim_deg: float = -56.0,
        oblique_alpha: float = 0.45,
        oblique_beta: float = 0.34,
        font: str = "New Computer Modern",
        font_size_pt: float = 9.5,
        pad_pt: float = 16.0,
    ) -> None:
        self.width_pt = float(width_pt)
        self.height_pt = float(height_pt)
        self.mode = mode
        self.elev_deg = float(elev_deg)
        self.azim_deg = float(azim_deg)
        self.oblique_alpha = float(oblique_alpha)
        self.oblique_beta = float(oblique_beta)
        self.font = font
        self.font_size_pt = float(font_size_pt)
        self.pad_pt = float(pad_pt)

        self._ops: list[tuple[float, str, tuple]] = []
        self._projected_pts: list[tuple[float, float]] = []
        self._setup_camera()

    def _setup_camera(self) -> None:
        if self.mode == "oblique":
            self._cam_dir = _norm(np.array([1.0, self.oblique_alpha, self.oblique_beta], dtype=float))
        else:
            el = math.radians(self.elev_deg)
            az = math.radians(self.azim_deg)
            # standard matplotlib/tikz right-handed camera vector pointing from origin toward viewer
            self._cam_dir = np.array(
                [math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)],
                dtype=float,
            )
            world_up = np.array([0.0, 0.0, 1.0], dtype=float)
            self._cam_right = _norm(np.cross(world_up, self._cam_dir))
            if np.linalg.norm(self._cam_right) < 1e-8:
                self._cam_right = np.array([0.0, 1.0, 0.0], dtype=float)
            self._cam_up = _norm(np.cross(self._cam_dir, self._cam_right))

    def project(self, pt: Vec3) -> tuple[float, float, float]:
        """return (screen_x, screen_y, depth_towards_camera)."""
        p = np.array(pt, dtype=float)
        if self.mode == "oblique":
            sx = float(p[1] - self.oblique_alpha * p[0])
            sy = float(p[2] - self.oblique_beta * p[0])
            depth = float(np.dot(p, self._cam_dir))
            return sx, sy, depth
        sx = float(np.dot(p, self._cam_right))
        sy = float(np.dot(p, self._cam_up))
        depth = float(np.dot(p, self._cam_dir))
        return sx, sy, depth

    def _track_pts(self, *pts: Vec3) -> None:
        for p in pts:
            sx, sy, _ = self.project(p)
            self._projected_pts.append((sx, sy))

    def add_line(
        self,
        p1: Vec3,
        p2: Vec3,
        color: str = BLACK,
        lw: float = 0.95,
        ls: str = "-",
        alpha: float = 1.0,
        depth_bias: float = 0.0,
    ) -> None:
        self._track_pts(p1, p2)
        _, _, d1 = self.project(p1)
        _, _, d2 = self.project(p2)
        self._ops.append((0.5 * (d1 + d2) + depth_bias, "line", (p1, p2, color, lw, ls, alpha)))

    def add_vector(
        self,
        p1: Vec3,
        p2: Vec3,
        color: str = BLUE,
        lw: float = 1.25,
        ls: str = "-",
        head_len_pt: float = 6.0,
        head_hw_pt: float = 2.1,
        depth_bias: float = 0.5,
    ) -> None:
        self._track_pts(p1, p2)
        _, _, d1 = self.project(p1)
        _, _, d2 = self.project(p2)
        self._ops.append((0.5 * (d1 + d2) + depth_bias, "arrow", (p1, p2, color, lw, ls, head_len_pt, head_hw_pt)))

    def add_polygon_3d(
        self,
        pts: Sequence[Vec3],
        fill: str | None = "#dbeafe",
        fill_alpha: float = 0.42,
        edge: str | None = BLACK,
        lw: float = 0.75,
        ls: str = "-",
        depth_bias: float = -2.0,
    ) -> None:
        self._track_pts(*pts)
        avg_d = sum(self.project(p)[2] for p in pts) / len(pts)
        self._ops.append((avg_d + depth_bias, "poly", (list(pts), fill, fill_alpha, edge, lw, ls)))

    def add_point(
        self,
        pt: Vec3,
        color: str = BLACK,
        r_pt: float = 1.9,
        hollow: bool = False,
        depth_bias: float = 2.0,
    ) -> None:
        self._track_pts(pt)
        _, _, d = self.project(pt)
        self._ops.append((d + depth_bias, "dot", (pt, color, r_pt, hollow)))

    def add_label(
        self,
        pt: Vec3,
        text: str,
        dx_pt: float = 0.0,
        dy_pt: float = 0.0,
        ha: str = "center",
        va: str = "center",
        color: str = BLACK,
        size_pt: float | None = None,
        bold: bool = False,
        halo: bool = True,
    ) -> None:
        self._track_pts(pt)
        self._ops.append((1e6, "text", (pt, text, dx_pt, dy_pt, ha, va, color, size_pt, bold, halo)))

    def add_right_angle(
        self,
        vertex: Vec3,
        p1: Vec3,
        p2: Vec3,
        size_3d: float = 0.25,
        color: str = BLACK,
        lw: float = 0.7,
        ls: str = "-",
    ) -> None:
        v = np.array(vertex, dtype=float)
        u1 = _norm(np.array(p1, dtype=float) - v) * size_3d
        u2 = _norm(np.array(p2, dtype=float) - v) * size_3d
        q1 = tuple((v + u1).tolist())
        q2 = tuple((v + u1 + u2).tolist())
        q3 = tuple((v + u2).tolist())
        self.add_line(q1, q2, color=color, lw=lw, ls=ls, depth_bias=0.3)
        self.add_line(q2, q3, color=color, lw=lw, ls=ls, depth_bias=0.3)

    def add_polyhedron(
        self,
        vertices: Sequence[Vec3],
        faces: Sequence[Sequence[int]],
        edge_color: str = BLACK,
        hidden_color: str = SLATE,
        solid_lw: float = 0.95,
        dashed_lw: float = 0.75,
        outward_ccw: bool = True,
        fill_faces: bool = False,
    ) -> None:
        """add convex polyhedron with automatic outward face-normal hidden-line removal."""
        verts = [np.array(v, dtype=float) for v in vertices]
        centroid = np.mean(verts, axis=0)
        edge_front: dict[tuple[int, int], bool] = {}

        for face in faces:
            if len(face) < 3:
                continue
            p0, p1, p2 = verts[face[0]], verts[face[1]], verts[face[2]]
            normal = np.cross(p1 - p0, p2 - p0)
            # ensure normal truly points outward from polyhedron centroid
            face_center = np.mean([verts[idx] for idx in face], axis=0)
            if np.dot(normal, face_center - centroid) < 0:
                normal = -normal
            if not outward_ccw:
                normal = -normal
            is_front = float(np.dot(normal, self._cam_dir)) > 1e-9

            if fill_faces and is_front:
                self.add_polygon_3d(
                    [tuple(verts[i].tolist()) for i in face],
                    fill="#f8fafc",
                    fill_alpha=0.35,
                    edge=None,
                    depth_bias=-3.0,
                )

            m = len(face)
            for k in range(m):
                a, b = face[k], face[(k + 1) % m]
                key = (min(a, b), max(a, b))
                edge_front[key] = edge_front.get(key, False) or is_front

        for (a, b), visible in edge_front.items():
            pa = tuple(verts[a].tolist())
            pb = tuple(verts[b].tolist())
            if visible:
                self.add_line(pa, pb, color=edge_color, lw=solid_lw, ls="-", depth_bias=0.2)
            else:
                self.add_line(pa, pb, color=hidden_color, lw=dashed_lw, ls="--", depth_bias=-0.4)

    def add_box(
        self,
        origin: Vec3 = (0.0, 0.0, 0.0),
        dims: Vec3 = (1.0, 1.0, 1.0),
        edge_color: str = BLACK,
        hidden_color: str = SLATE,
        solid_lw: float = 0.95,
        dashed_lw: float = 0.75,
    ) -> list[Vec3]:
        """add axis-aligned box with automatic HLR and return 8 vertices [A,B,C,D,A',B',C',D']."""
        ox, oy, oz = origin
        dx, dy, dz = dims
        A = (ox + dx, oy, oz)
        B = (ox + dx, oy + dy, oz)
        C = (ox, oy + dy, oz)
        D = (ox, oy, oz)
        Ap = (ox + dx, oy, oz + dz)
        Bp = (ox + dx, oy + dy, oz + dz)
        Cp = (ox, oy + dy, oz + dz)
        Dp = (ox, oy, oz + dz)
        verts = [D, A, B, C, Dp, Ap, Bp, Cp]
        faces = [
            (0, 3, 2, 1),  # bottom
            (4, 5, 6, 7),  # top
            (1, 2, 6, 5),  # +x front
            (0, 4, 7, 3),  # -x back
            (2, 3, 7, 6),  # +y right
            (0, 1, 5, 4),  # -y left
        ]
        self.add_polyhedron(verts, faces, edge_color=edge_color, hidden_color=hidden_color, solid_lw=solid_lw, dashed_lw=dashed_lw)
        return verts

    def add_ellipse_3d(
        self,
        center: Vec3,
        u_vec: Vec3,
        v_vec: Vec3,
        color: str = BLACK,
        lw: float = 0.95,
        dashed_back: bool = True,
        n_pts: int = 160,
        plane_normal: Vec3 | None = None,
    ) -> None:
        """draw 3d ellipse with analytical front-solid / back-dashed splitting."""
        c = np.array(center, dtype=float)
        u = np.array(u_vec, dtype=float)
        v = np.array(v_vec, dtype=float)
        n = _norm(np.array(plane_normal, dtype=float)) if plane_normal is not None else _norm(np.cross(u, v))
        thetas = np.linspace(0, 2 * math.pi, n_pts)
        pts3 = [c + u * math.cos(t) + v * math.sin(t) for t in thetas]
        for p in pts3:
            self._track_pts(tuple(p.tolist()))

        if not dashed_back:
            self._ops.append((self.project(center)[2], "polyline3", (pts3, color, lw, "-")))
            return

        # tangent-plane depth criterion along radial vector from center
        depths = [float(np.dot(p - c, self._cam_dir)) for p in pts3]
        # when plane is viewed horizontally, front half has positive dot with cam_dir
        front_seg: list[np.ndarray] = []
        back_seg: list[np.ndarray] = []
        for p, d in zip(pts3, depths):
            if d >= 0:
                if len(back_seg) >= 2:
                    self._ops.append((self.project(center)[2] - 0.3, "polyline3", (back_seg, color, lw * 0.85, "--")))
                back_seg = []
                front_seg.append(p)
            else:
                if len(front_seg) >= 2:
                    self._ops.append((self.project(center)[2] + 0.3, "polyline3", (front_seg, color, lw, "-")))
                front_seg = []
                back_seg.append(p)
        if len(front_seg) >= 2:
            self._ops.append((self.project(center)[2] + 0.3, "polyline3", (front_seg, color, lw, "-")))
        if len(back_seg) >= 2:
            self._ops.append((self.project(center)[2] - 0.3, "polyline3", (back_seg, color, lw * 0.85, "--")))

    def add_oxyz_axes(
        self,
        origin: Vec3 = (0.0, 0.0, 0.0),
        lengths: Vec3 = (4.0, 4.0, 3.5),
        solid_from: Vec3 | None = None,
        color: str = BLACK,
        lw: float = 0.85,
        labels: tuple[str, str, str] = ("$x$", "$y$", "$z$"),
        origin_label: str | None = "$O$",
    ) -> None:
        ox, oy, oz = origin
        lx, ly, lz = lengths
        px = (ox + lx, oy, oz)
        py = (ox, oy + ly, oz)
        pz = (ox, oy, oz + lz)
        if solid_from is not None:
            sx, sy, sz = solid_from
            self.add_vector((sx, oy, oz), px, color=color, lw=lw, head_len_pt=5.5, head_hw_pt=1.9, depth_bias=0.3)
            self.add_vector((ox, sy, oz), py, color=color, lw=lw, head_len_pt=5.5, head_hw_pt=1.9, depth_bias=0.3)
            self.add_vector((ox, oy, sz), pz, color=color, lw=lw, head_len_pt=5.5, head_hw_pt=1.9, depth_bias=0.3)
        else:
            self.add_vector(origin, px, color=color, lw=lw, head_len_pt=5.5, head_hw_pt=1.9, depth_bias=-0.1)
            self.add_vector(origin, py, color=color, lw=lw, head_len_pt=5.5, head_hw_pt=1.9, depth_bias=-0.1)
            self.add_vector(origin, pz, color=color, lw=lw, head_len_pt=5.5, head_hw_pt=1.9, depth_bias=-0.1)
        self.add_label(px, labels[0], dx_pt=-6.0, dy_pt=6.0, color=color, size_pt=9.8)
        self.add_label(py, labels[1], dx_pt=7.0, dy_pt=1.0, color=color, size_pt=9.8)
        self.add_label(pz, labels[2], dx_pt=6.0, dy_pt=-5.0, color=color, size_pt=9.8)
        if origin_label:
            self.add_label(origin, origin_label, dx_pt=-7.5, dy_pt=-5.5, color=color, size_pt=9.5)

    def add_curve_3d(
        self,
        pts: Sequence[Vec3],
        color: str = BLUE,
        lw: float = 1.3,
        ls: str = "-",
        depth_bias: float = 0.2,
    ) -> None:
        arr = [np.array(p, dtype=float) for p in pts]
        for p in arr:
            self._track_pts(tuple(p.tolist()))
        avg_d = sum(self.project(tuple(p.tolist()))[2] for p in arr) / max(1, len(arr))
        self._ops.append((avg_d + depth_bias, "polyline3", (arr, color, lw, ls)))

    def to_canvas(self, margin_frac: float = 0.14) -> TypstCanvas:
        if not self._projected_pts:
            xlim, ylim = (-1.0, 1.0), (-1.0, 1.0)
        else:
            xs = [p[0] for p in self._projected_pts]
            ys = [p[1] for p in self._projected_pts]
            x0, x1 = min(xs), max(xs)
            y0, y1 = min(ys), max(ys)
            dx = max(1e-3, x1 - x0)
            dy = max(1e-3, y1 - y0)
            xlim = (x0 - margin_frac * dx, x1 + margin_frac * dx)
            ylim = (y0 - margin_frac * dy, y1 + margin_frac * dy)

        canvas = TypstCanvas(
            width_pt=self.width_pt,
            height_pt=self.height_pt,
            xlim=xlim,
            ylim=ylim,
            equal_aspect=True,
            pad=(self.pad_pt, self.pad_pt, self.pad_pt, self.pad_pt),
            font=self.font,
            font_size_pt=self.font_size_pt,
        )

        for _, kind, args in sorted(self._ops, key=lambda op: op[0]):
            if kind == "line":
                p1, p2, col, lw, ls, alpha = args
                u1, u2 = self.project(p1)[:2], self.project(p2)[:2]
                canvas.line(u1, u2, color=col, lw=lw, ls=ls, alpha=alpha, zorder=3)
            elif kind == "arrow":
                p1, p2, col, lw, ls, hlen, hhw = args
                u1, u2 = self.project(p1)[:2], self.project(p2)[:2]
                canvas.arrow(u1, u2, color=col, lw=lw, ls=ls, head_len_pt=hlen, head_hw_pt=hhw, zorder=5)
            elif kind == "poly":
                pts, fill, fa, edge, lw, ls = args
                p2s = [self.project(p)[:2] for p in pts]
                canvas.polygon(p2s, fill=fill, fill_alpha=fa, edge=edge, lw=lw, ls=ls, zorder=1)
            elif kind == "polyline3":
                pts, col, lw, ls = args
                p2s = [self.project(tuple(p.tolist()))[:2] for p in pts]
                canvas.polyline([p[0] for p in p2s], [p[1] for p in p2s], color=col, lw=lw, ls=ls, zorder=4)
            elif kind == "dot":
                pt, col, r_pt, hollow = args
                u = self.project(pt)[:2]
                canvas.dot(u[0], u[1], r_pt=r_pt, color=col, hollow=hollow, zorder=7)
            elif kind == "text":
                pt, text, dx_pt, dy_pt, ha, va, col, sz, bold, halo = args
                u = self.project(pt)[:2]
                canvas.text(
                    u[0],
                    u[1],
                    text,
                    ha=ha,
                    va=va,
                    dx_pt=dx_pt,
                    dy_pt=dy_pt,
                    color=col,
                    size_pt=sz,
                    bold=bold,
                    halo=halo,
                    zorder=9,
                )
        return canvas

    def render(self, out_png: Path, dpi: int = 300, also_svg: bool = True, margin_frac: float = 0.14) -> tuple[Path, Path | None]:
        return self.to_canvas(margin_frac=margin_frac).render(out_png, dpi=dpi, also_svg=also_svg)
