"""
chip_layout.py — Draws the fabrication-style superconducting chip layout.
Produces a Plotly figure with transmon qubit pads, CPW resonators, bond pads.
"""
import math
import numpy as np
import plotly.graph_objects as go


def draw_superconducting_chip(design: dict) -> go.Figure:
    n        = design["n_qubits"]
    BG       = "#071020"
    DIE      = "#0a1830"
    METAL    = "#b8dff5"
    PAD_FILL = "#0d2245"
    RES_FILL = "#0a1c3a"
    BOND_COL = "#7ac8e8"

    fig = go.Figure()

    fig.add_shape(type="rect", x0=-5.2, x1=5.2, y0=-4.2, y1=4.2,
                  fillcolor=BG, line_color=BG, layer="below")
    fig.add_shape(type="rect", x0=-4.5, x1=4.5, y0=-3.6, y1=3.6,
                  fillcolor=DIE, line=dict(color=METAL, width=2), layer="below")

    def striped_box(x0, x1, y0, y1, n_lines, orient="h", fill=PAD_FILL, lw=0.9):
        fig.add_shape(type="rect", x0=x0, x1=x1, y0=y0, y1=y1,
                      fillcolor=fill, line=dict(color=METAL, width=1.6))
        margin = 0.05
        if orient == "h":
            for k in range(1, n_lines + 1):
                y = y0 + k * (y1 - y0) / (n_lines + 1)
                fig.add_shape(type="line", x0=x0+margin, x1=x1-margin,
                    y0=y, y1=y, line=dict(color=METAL, width=lw))
        else:
            for k in range(1, n_lines + 1):
                x = x0 + k * (x1 - x0) / (n_lines + 1)
                fig.add_shape(type="line", x0=x, x1=x,
                    y0=y0+margin, y1=y1-margin,
                    line=dict(color=METAL, width=lw))

    def transmon_pad(cx, cy, w=1.1, h=0.75, lbl="Q"):
        striped_box(cx-w/2, cx+w/2, cy-h/2, cy+h/2, n_lines=10, orient="h", fill=PAD_FILL)
        js = 0.07
        fig.add_shape(type="rect", x0=cx-js, x1=cx+js,
                      y0=cy-js*0.4, y1=cy+js*0.4, fillcolor=METAL, line_color=METAL)
        fig.add_shape(type="rect", x0=cx-js*0.4, x1=cx+js*0.4,
                      y0=cy-js, y1=cy+js, fillcolor=METAL, line_color=METAL)
        fig.add_annotation(x=cx, y=cy+h/2+0.14, text=lbl, showarrow=False,
            font=dict(size=10, color=METAL, family="monospace"))

    def comb_resonator(cx, cy, w, h, n_lines, orient="h"):
        striped_box(cx-w/2, cx+w/2, cy-h/2, cy+h/2,
                    n_lines=n_lines, orient=orient, fill=RES_FILL, lw=0.8)

    def wire(x0, y0, x1, y1, w=1.2):
        fig.add_trace(go.Scatter(x=[x0, x1], y=[y0, y1], mode="lines",
            line=dict(color=METAL, width=w), hoverinfo="none", showlegend=False))

    def bond_pad(bx, by, orient="h"):
        s = 0.18
        fig.add_shape(type="rect", x0=bx-s, x1=bx+s, y0=by-s*0.7, y1=by+s*0.7,
                      fillcolor=PAD_FILL, line=dict(color=BOND_COL, width=1.5))
        nf = 4
        if orient == "h":
            for k in range(1, nf):
                x = bx - s + k * (2*s/nf)
                fig.add_shape(type="line", x0=x, x1=x,
                    y0=by-s*0.55, y1=by+s*0.55, line=dict(color=BOND_COL, width=0.9))
        else:
            for k in range(1, nf):
                y = by - s*0.7 + k * (2*s*0.7/nf)
                fig.add_shape(type="line", x0=bx-s*0.85, x1=bx+s*0.85,
                    y0=y, y1=y, line=dict(color=BOND_COL, width=0.9))

    def alignment_mark(mx, my):
        s, t = 0.28, 0.07
        for x0,x1,y0,y1 in [(mx-t,mx+t,my-s,my+s),(mx-s,mx+s,my-t,my+t)]:
            fig.add_shape(type="rect", x0=x0, x1=x1, y0=y0, y1=y1,
                          fillcolor=METAL, line_color=METAL)

    for mx, my in [(-4.0,-3.1),(-4.0,3.1),(4.0,-3.1),(4.0,3.1)]:
        alignment_mark(mx, my)

    fig.add_annotation(x=-4.2, y=3.35,
        text=f"QuantumChip AI  ·  {n}Q  ·  {design['qubits_type']}",
        showarrow=False, xanchor="left",
        font=dict(size=9, color="#3a6a9c", family="monospace"))

    if n <= 2:
        qx = [(-2.8, 0), (2.8, 0)]
        for i in range(n):
            transmon_pad(qx[i][0], qx[i][1], lbl=f"Q{i}")
        if n == 2:
            comb_resonator(0, 0, w=1.2, h=0.55, n_lines=8, orient="h")
            wire(-2.25, 0, -0.6, 0); wire(2.25, 0, 0.6, 0)
        for qxi, qyi in qx[:n]:
            wire(qxi, qyi+0.375, qxi, 3.0); bond_pad(qxi, 3.2, "h")
        wire(-2.8-0.55, 0, -4.2, 0); bond_pad(-4.3, 0, "v")
        if n == 2:
            wire(2.8+0.55, 0, 4.2, 0); bond_pad(4.3, 0, "v")

    elif n <= 4:
        qpos = [(-1.8,1.5),(1.8,1.5),(-1.8,-1.5),(1.8,-1.5)]
        qw, qh = 1.05, 0.70
        for i in range(n):
            transmon_pad(qpos[i][0], qpos[i][1], w=qw, h=qh, lbl=f"Q{i}")
        if n >= 2:
            comb_resonator(0, 1.5, w=1.0, h=0.45, n_lines=7, orient="h")
            wire(-1.8+qw/2,1.5,-0.5,1.5); wire(1.8-qw/2,1.5,0.5,1.5)
        if n >= 4:
            comb_resonator(0,-1.5, w=1.0, h=0.45, n_lines=7, orient="h")
            wire(-1.8+qw/2,-1.5,-0.5,-1.5); wire(1.8-qw/2,-1.5,0.5,-1.5)
        if n >= 3:
            comb_resonator(-1.8,0,w=0.45,h=1.0,n_lines=7,orient="v")
            wire(-1.8,1.5-qh/2,-1.8,0.5); wire(-1.8,-1.5+qh/2,-1.8,-0.5)
        if n >= 4:
            comb_resonator(1.8,0,w=0.45,h=1.0,n_lines=7,orient="v")
            wire(1.8,1.5-qh/2,1.8,0.5); wire(1.8,-1.5+qh/2,1.8,-0.5)
        for i in range(min(n,2)):
            wire(qpos[i][0],qpos[i][1]+qh/2,qpos[i][0],3.1); bond_pad(qpos[i][0],3.25,"h")
        for i in range(2,n):
            wire(qpos[i][0],qpos[i][1]-qh/2,qpos[i][0],-3.1); bond_pad(qpos[i][0],-3.25,"h")
        wire(-1.8-qw/2,1.5,-4.2,1.5);  bond_pad(-4.3,1.5,"v")
        wire(-1.8-qw/2,-1.5,-4.2,-1.5);bond_pad(-4.3,-1.5,"v")
        if n >= 2: wire(1.8+qw/2,1.5,4.2,1.5);  bond_pad(4.3,1.5,"v")
        if n >= 4: wire(1.8+qw/2,-1.5,4.2,-1.5); bond_pad(4.3,-1.5,"v")

    elif n <= 8:
        xs = [-3.0,-1.0,1.0,3.0]; ys = [1.5,-1.5]
        qw, qh = 0.85, 0.56
        qpos = [(xs[c],ys[r]) for r in range(2) for c in range(4)]
        for i in range(min(n,8)):
            transmon_pad(qpos[i][0],qpos[i][1],w=qw,h=qh,lbl=f"Q{i}")
        for r in range(2):
            for c in range(3):
                i1,i2 = r*4+c,r*4+c+1
                if i1<n and i2<n:
                    mx=(xs[c]+xs[c+1])/2; my=ys[r]
                    comb_resonator(mx,my,w=0.7,h=0.38,n_lines=5,orient="h")
                    wire(xs[c]+qw/2,my,mx-0.35,my); wire(xs[c+1]-qw/2,my,mx+0.35,my)
        for c in range(4):
            i1,i2=c,c+4
            if i1<n and i2<n:
                comb_resonator(xs[c],0,w=0.38,h=0.7,n_lines=5,orient="v")
                wire(xs[c],ys[0]-qh/2,xs[c],0.35); wire(xs[c],ys[1]+qh/2,xs[c],-0.35)
        for c in range(4):
            if c<n: wire(xs[c],ys[0]+qh/2,xs[c],3.1); bond_pad(xs[c],3.25,"h")
            if c+4<n: wire(xs[c],ys[1]-qh/2,xs[c],-3.1); bond_pad(xs[c],-3.25,"h")
        wire(-3.0-qw/2,ys[0],-4.2,ys[0]); bond_pad(-4.3,ys[0],"v")
        if n>4: wire(-3.0-qw/2,ys[1],-4.2,ys[1]); bond_pad(-4.3,ys[1],"v")

    else:
        cols=4; rows=math.ceil(n/cols)
        xs=np.linspace(-3.0,3.0,cols)
        ys=np.linspace(2.4,-2.4,rows) if rows>1 else [0.0]
        qw,qh=0.75,0.48
        qpos=[(xs[c],ys[r]) for r in range(rows) for c in range(cols)]
        for i in range(min(n,len(qpos))):
            transmon_pad(qpos[i][0],qpos[i][1],w=qw,h=qh,lbl=f"Q{i}")
        for r in range(rows):
            for c in range(cols-1):
                i1,i2=r*cols+c,r*cols+c+1
                if i1<n and i2<n:
                    mx=(xs[c]+xs[c+1])/2
                    comb_resonator(mx,ys[r],w=0.55,h=0.30,n_lines=4,orient="h")
                    wire(xs[c]+qw/2,ys[r],mx-0.275,ys[r])
                    wire(xs[c+1]-qw/2,ys[r],mx+0.275,ys[r])
        for r in range(rows-1):
            for c in range(cols):
                i1,i2=r*cols+c,(r+1)*cols+c
                if i1<n and i2<n:
                    my=(ys[r]+ys[r+1])/2
                    comb_resonator(xs[c],my,w=0.30,h=0.55,n_lines=4,orient="v")
                    wire(xs[c],ys[r]-qh/2,xs[c],my+0.275)
                    wire(xs[c],ys[r+1]+qh/2,xs[c],my-0.275)
        for c in range(cols):
            if c<n: wire(xs[c],ys[0]+qh/2,xs[c],3.2); bond_pad(xs[c],3.3,"h")
            last=(rows-1)*cols+c
            if last<n: wire(xs[c],ys[-1]-qh/2,xs[c],-3.2); bond_pad(xs[c],-3.3,"h")
        for r in range(rows):
            if r*cols<n: wire(xs[0]-qw/2,ys[r],-4.2,ys[r]); bond_pad(-4.3,ys[r],"v")

    fig.update_layout(
        height=600,
        plot_bgcolor=BG, paper_bgcolor=BG,
        font=dict(color=METAL),
        xaxis=dict(showticklabels=False, showgrid=False, zeroline=False,
                   range=[-5.0, 5.0], scaleanchor="y", scaleratio=1),
        yaxis=dict(showticklabels=False, showgrid=False, zeroline=False,
                   range=[-3.9, 3.9]),
        margin=dict(l=5, r=5, t=5, b=5),
        showlegend=False,
    )
    return fig


def draw_schematic_chip(design: dict) -> go.Figure:
    """
    Schematic-style chip layout — white background, gray qubit boxes,
    sinusoidal CPW meander resonators. Matches the reference image style.
    """
    n   = design["n_qubits"]
    BG  = "#f0f4f8"       # light background
    SUB = "#e2e8f0"       # slightly darker die area
    LINE= "#2d3748"       # dark traces
    BOX = "#cbd5e0"       # qubit box fill
    BOX_LINE = "#4a5568"  # qubit box border
    RES = "#4a90d9"       # resonator blue lines inside qubit
    AXS = "#a0aec0"       # axis/tick color

    fig = go.Figure()

    # Background
    fig.add_shape(type="rect", x0=-5.5, x1=5.5, y0=-2.8, y1=2.8,
                  fillcolor=BG, line_color=BG, layer="below")
    fig.add_shape(type="rect", x0=-5.0, x1=5.0, y0=-2.4, y1=2.4,
                  fillcolor=SUB, line=dict(color=AXS, width=1), layer="below")

    def qubit_box(cx, cy, w=0.7, h=0.5, lbl="Q"):
        """Gray qubit box with blue internal lines + junction cross."""
        # Outer box
        fig.add_shape(type="rect", x0=cx-w/2, x1=cx+w/2,
                      y0=cy-h/2, y1=cy+h/2,
                      fillcolor=BOX, line=dict(color=BOX_LINE, width=1.5))
        # Blue internal lines (interdigitated capacitor)
        nf = 6
        for k in range(1, nf):
            fy = cy - h/2 + k * h / nf
            fig.add_shape(type="line",
                x0=cx-w/2+0.05, x1=cx+w/2-0.05, y0=fy, y1=fy,
                line=dict(color=RES, width=1.0))
        # Junction cross
        js = 0.05
        fig.add_shape(type="rect", x0=cx-js, x1=cx+js,
                      y0=cy-js*0.4, y1=cy+js*0.4,
                      fillcolor=LINE, line_color=LINE)
        fig.add_shape(type="rect", x0=cx-js*0.4, x1=cx+js*0.4,
                      y0=cy-js, y1=cy+js,
                      fillcolor=LINE, line_color=LINE)
        fig.add_annotation(x=cx, y=cy+h/2+0.15, text=lbl, showarrow=False,
            font=dict(size=10, color=LINE, family="monospace"))

    def meander(x0, y0, x1, y1, n_loops=9, amp=0.35):
        """Sinusoidal CPW meander resonator — matches reference image exactly."""
        dx, dy = x1-x0, y1-y0
        dist   = math.sqrt(dx**2 + dy**2)
        if dist < 1e-6:
            return
        ux, uy = dx/dist, dy/dist
        px, py = -uy, ux   # perpendicular

        npts = n_loops * 100 + 1
        t    = np.linspace(0, 1, npts)

        # Fade in/out at ends so it connects cleanly
        env = np.sin(np.pi * t)
        env = np.clip(env * 1.4, 0, 1)

        osc  = np.sin(t * n_loops * 2 * np.pi)
        xp   = x0 + t*dx + amp * env * osc * px
        yp   = y0 + t*dy + amp * env * osc * py

        # Two parallel lines (CPW style — top and bottom conductor)
        gap = 0.018
        for side, lw in [(0, 2.0), (-1, 0.8), (1, 0.8)]:
            gx = xp + side * gap * px
            gy = yp + side * gap * py
            fig.add_trace(go.Scatter(x=gx, y=gy, mode="lines",
                line=dict(color=LINE if side == 0 else BG,
                          width=lw),
                hoverinfo="none", showlegend=False))
        # Redraw centre on top
        fig.add_trace(go.Scatter(x=xp, y=yp, mode="lines",
            line=dict(color=LINE, width=1.8),
            hoverinfo="none", showlegend=False))

    def wire(x0, y0, x1, y1):
        fig.add_trace(go.Scatter(x=[x0,x1], y=[y0,y1], mode="lines",
            line=dict(color=LINE, width=1.5),
            hoverinfo="none", showlegend=False))

    # ── Layout ────────────────────────────────────────────────────────────
    if n <= 2:
        # Linear: Q0 ~~meander~~ Q1
        qubit_box(-3.2, 0, lbl="Q0")
        qubit_box( 3.2, 0, lbl="Q1")
        meander(-2.85, 0, 2.85, 0, n_loops=10, amp=0.38)

    elif n <= 4:
        # Cruciform: left, right, top, bottom — exactly like reference image
        positions = [(-3.5, 0), (3.5, 0), (0, 1.6), (0, -1.6)]
        for i in range(n):
            qubit_box(positions[i][0], positions[i][1], lbl=f"Q{i}")

        # Horizontal meander Q0 ↔ Q1
        if n >= 2:
            meander(-3.15, 0, 3.15, 0, n_loops=10, amp=0.40)
        # Vertical meander Q2 ↔ Q3
        if n >= 4:
            meander(0, 1.35, 0, -1.35, n_loops=6, amp=0.38)

    elif n <= 8:
        xs = [-3.5, -1.2, 1.2, 3.5]
        ys = [1.4, -1.4]
        qpos = [(xs[c], ys[r]) for r in range(2) for c in range(4)]
        for i in range(min(n, 8)):
            qubit_box(qpos[i][0], qpos[i][1], w=0.6, h=0.42, lbl=f"Q{i}")
        for r in range(2):
            for c in range(3):
                i1, i2 = r*4+c, r*4+c+1
                if i1 < n and i2 < n:
                    meander(qpos[i1][0]+0.3, qpos[i1][1],
                            qpos[i2][0]-0.3, qpos[i2][1], n_loops=4, amp=0.28)
        for c in range(4):
            i1, i2 = c, c+4
            if i1 < n and i2 < n:
                meander(qpos[i1][0], qpos[i1][1]-0.21,
                        qpos[i2][0], qpos[i2][1]+0.21, n_loops=3, amp=0.25)

    else:
        cols = 4; rows = math.ceil(n/cols)
        xs = np.linspace(-3.5, 3.5, cols)
        ys = np.linspace(2.0, -2.0, rows) if rows > 1 else [0.0]
        qpos = [(xs[c], ys[r]) for r in range(rows) for c in range(cols)]
        for i in range(min(n, len(qpos))):
            qubit_box(qpos[i][0], qpos[i][1], w=0.5, h=0.36, lbl=f"Q{i}")
        for r in range(rows):
            for c in range(cols-1):
                i1, i2 = r*cols+c, r*cols+c+1
                if i1 < n and i2 < n:
                    meander(qpos[i1][0]+0.25, qpos[i1][1],
                            qpos[i2][0]-0.25, qpos[i2][1], n_loops=3, amp=0.20)
        for r in range(rows-1):
            for c in range(cols):
                i1, i2 = r*cols+c, (r+1)*cols+c
                if i1 < n and i2 < n:
                    meander(qpos[i1][0], qpos[i1][1]-0.18,
                            qpos[i2][0], qpos[i2][1]+0.18, n_loops=2, amp=0.18)

    # Label
    fig.add_annotation(x=-4.8, y=2.2,
        text=f"{n}Q · {design['qubits_type']} · Schematic View",
        showarrow=False, xanchor="left",
        font=dict(size=9, color=AXS, family="monospace"))

    fig.update_layout(
        height=500,
        plot_bgcolor=BG, paper_bgcolor=BG,
        font=dict(color=LINE),
        xaxis=dict(showticklabels=True, showgrid=True, zeroline=True,
                   range=[-5.2, 5.2], scaleanchor="y", scaleratio=1,
                   gridcolor="#d1dce8", tickcolor=AXS, tickfont=dict(color=AXS)),
        yaxis=dict(showticklabels=True, showgrid=True, zeroline=True,
                   range=[-2.6, 2.6],
                   gridcolor="#d1dce8", tickcolor=AXS, tickfont=dict(color=AXS)),
        margin=dict(l=30, r=10, t=10, b=30),
        showlegend=False,
    )
    return fig
