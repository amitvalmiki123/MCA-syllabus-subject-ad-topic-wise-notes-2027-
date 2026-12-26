"""Render the notes' mermaid diagrams as print-quality PNGs (matplotlib).

Specs keyed by (unit_file_stem, diagram_index_in_file).
Auto specs: {'dir': 'TD'|'LR', 'nodes': [(id, label, shape)], 'edges': [(a,b,label,kind)]}
Manual specs: {'manual': {id: (x, y)}, 'annotations': [(x, y, text)], ...}
Labels use <br/> for manual line breaks (same as the MD mermaid sources).
"""
import pathlib
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Polygon

FONT = "DejaVu Sans"
EDGE = "#64748B"
ROOT_FACE, ROOT_EDGE = "#DCE8FF", "#2F4AA8"
BOX_FACE, BOX_EDGE = "#EFF4FF", "#5B7BC7"
DIA_FACE, DIA_EDGE = "#FFF3D6", "#B45309"
TEXT = "#16233F"


def wrap_label(label, shape):
    width = 15 if shape == "diamond" else 23
    lines = []
    for seg in label.replace("<br/>", "\n").split("\n"):
        lines.extend(textwrap.wrap(seg, width=width) or [""])
    return lines


def box_size(lines, shape):
    w = max(len(x) for x in lines) * 0.115 + 0.55
    if shape == "diamond":
        w *= 1.35
    h = len(lines) * 0.30 + 0.30
    return w, h


def border_point(c, half, towards):
    dx, dy = towards[0] - c[0], towards[1] - c[1]
    ratios = []
    if abs(dx) > 1e-9:
        ratios.append(half[0] / abs(dx))
    if abs(dy) > 1e-9:
        ratios.append(half[1] / abs(dy))
    t = min(ratios) if ratios else 0
    return (c[0] + dx * t, c[1] + dy * t)


def arrow_head(ax, tip_dir, at):
    ux, uy = tip_dir
    px, py = -uy, ux
    tip = (at[0] + ux * 0.15, at[1] + uy * 0.15)
    b1 = (at[0] - ux * 0.03 + px * 0.095, at[1] - uy * 0.03 + py * 0.095)
    b2 = (at[0] - ux * 0.03 - px * 0.095, at[1] - uy * 0.03 - py * 0.095)
    ax.add_patch(Polygon([tip, b1, b2], closed=True, facecolor=EDGE, edgecolor=EDGE, zorder=5))


def draw_edge(ax, p1, p2, label=None, label_pos="above", kind="straight", direction="TD"):
    if kind == "curve":
        arr = FancyArrowPatch(p1, p2, connectionstyle="arc3,rad=-0.28",
                              arrowstyle="-|>", mutation_scale=15,
                              color=EDGE, lw=1.4, shrinkA=4, shrinkB=4, zorder=3)
        ax.add_patch(arr)
        mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2 - 0.88
    elif kind == "elbow":
        if direction == "TD":
            ym = (p1[1] + p2[1]) / 2
            pts = [(p1[0], p1[1]), (p1[0], ym), (p2[0], ym), (p2[0], p2[1])]
            d = (0, -1)
        else:
            xm = (p1[0] + p2[0]) / 2
            pts = [(p1[0], p1[1]), (xm, p1[1]), (xm, p2[1]), (p2[0], p2[1])]
            d = (-1, 0)
        xs, ys = zip(*pts)
        ax.plot(xs, ys, color=EDGE, lw=1.4, zorder=3, solid_capstyle="round")
        arrow_head(ax, d, p2)
        mx, my = pts[1][0] + (pts[2][0] - pts[1][0]) / 2, pts[1][1] + (pts[2][1] - pts[1][1]) / 2
        if direction == "TD":
            my = ym
        else:
            mx = xm
    else:  # straight border-to-border
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=EDGE, lw=1.4, zorder=3, solid_capstyle="round")
        dx, dy = p2[0] - p1[0], p2[1] - p1[1]
        ln = max((dx * dx + dy * dy) ** 0.5, 1e-9)
        arrow_head(ax, (dx / ln, dy / ln), p2)
        mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
    if label:
        off = {"above": (0, 0.20), "below": (0, -0.24), "left": (-0.18, 0),
               "right": (0.18, 0), "mid": (0, 0)}.get(label_pos, (0, 0.2))
        ax.text(mx + off[0], my + off[1], label, ha="center", va="center",
                fontsize=8.5, color="#334155", family=FONT, zorder=6,
                bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="none", alpha=0.9))


def compute_layers(nodes, edges):
    ids = [n[0] for n in nodes]
    layer = {i: 0 for i in ids}
    fwd = [(a, b) for a, b, *_ in edges if (len(_) < 2 or _[1] != "curve")]
    for _ in range(len(ids)):
        changed = False
        for a, b in fwd:
            if layer[b] < layer[a] + 1:
                layer[b] = layer[a] + 1
                changed = True
        if not changed:
            break
    return layer


def render(spec, out_path):
    nodes = spec["nodes"]
    edges = spec.get("edges", [])
    info = {}
    for nid, label, shape in nodes:
        lines = wrap_label(label, shape)
        w, h = box_size(lines, shape)
        info[nid] = {"lines": lines, "w": w, "h": h, "shape": shape, "label": label}

    manual = spec.get("manual")
    direction = spec.get("dir", "TD")
    if manual:
        pos = dict(manual)
    else:
        layer = compute_layers(nodes, edges)
        layers = {}
        for nid, *_ in nodes:
            layers.setdefault(layer[nid], []).append(nid)
        pos = {}
        if direction == "TD":
            y = 0.0
            for lay in sorted(layers):
                members = layers[lay]
                total_w = sum(info[m]["w"] for m in members) + 0.45 * (len(members) - 1)
                x = -total_w / 2
                row_h = max(info[m]["h"] for m in members)
                for m in members:
                    pos[m] = (x + info[m]["w"] / 2, y)
                    x += info[m]["w"] + 0.45
                y -= row_h + 0.85
        else:  # LR
            x = 0.0
            for lay in sorted(layers):
                members = layers[lay]
                total_h = sum(info[m]["h"] for m in members) + 0.45 * (len(members) - 1)
                y = total_h / 2
                col_w = max(info[m]["w"] for m in members)
                for m in members:
                    pos[m] = (x + info[m]["w"] / 2, y - info[m]["h"] / 2)
                    y -= info[m]["h"] + 0.45
                x += col_w + 0.95

    # root nodes = nodes with indegree 0 (forward edges)
    indeg = {n[0]: 0 for n in nodes}
    for e in edges:
        if len(e) < 4 or e[3] != "curve":
            indeg[e[1]] += 1

    xs = [pos[n[0]][0] for n in nodes]
    ys = [pos[n[0]][1] for n in nodes]
    minx = min(pos[n[0]][0] - info[n[0]]["w"] / 2 for n in nodes) - 0.35
    maxx = max(pos[n[0]][0] + info[n[0]]["w"] / 2 for n in nodes) + 0.35
    miny = min(pos[n[0]][1] - info[n[0]]["h"] / 2 for n in nodes) - 0.55
    maxy = max(pos[n[0]][1] + info[n[0]]["h"] / 2 for n in nodes) + 0.55
    for ax_, ay_, _t in spec.get("annotations", []):
        minx, maxx = min(minx, ax_ - 1.2), max(maxx, ax_ + 1.2)
        miny, maxy = min(miny, ay_ - 0.4), max(maxy, ay_ + 0.4)

    W, H = maxx - minx, maxy - miny
    fig, ax = plt.subplots(figsize=(max(W * 0.72, 2.2), max(H * 0.72, 1.4)), dpi=220)
    ax.set_xlim(minx, maxx)
    ax.set_ylim(miny, maxy)
    ax.set_aspect("equal")
    ax.axis("off")

    for ann in spec.get("annotations", []):
        ax.text(ann[0], ann[1], ann[2], ha="center", va="center", fontsize=9.5,
                fontweight="bold", color="#2F4AA8", family=FONT, zorder=6,
                bbox=dict(boxstyle="round,pad=0.32", facecolor="#EAF0FA", edgecolor="#B9CCF2"))

    for nid, _label, shape in nodes:
        cx, cy = pos[nid]
        w, h = info[nid]["w"], info[nid]["h"]
        is_root = indeg[nid] == 0
        if shape == "diamond":
            pts = [(cx, cy + h / 2), (cx + w / 2, cy), (cx, cy - h / 2), (cx - w / 2, cy)]
            ax.add_patch(Polygon(pts, closed=True, facecolor=DIA_FACE, edgecolor=DIA_EDGE, lw=1.6, zorder=4))
        else:
            face = ROOT_FACE if is_root else BOX_FACE
            edge = ROOT_EDGE if is_root else BOX_EDGE
            ax.add_patch(FancyBboxPatch((cx - w / 2, cy - h / 2), w, h,
                                        boxstyle="round,pad=0,rounding_size=0.12",
                                        facecolor=face, edgecolor=edge, lw=1.6, zorder=4))
        ax.text(cx, cy, "\n".join(info[nid]["lines"]), ha="center", va="center",
                fontsize=9.5, color=TEXT, family=FONT, linespacing=1.35, zorder=5)

    for e in edges:
        a, b = e[0], e[1]
        label = e[2] if len(e) > 2 else None
        kind = e[3] if len(e) > 3 else "auto"
        lpos = e[4] if len(e) > 4 else "above"
        ca, cb = pos[a], pos[b]
        ha = (info[a]["w"] / 2, info[a]["h"] / 2)
        hb = (info[b]["w"] / 2, info[b]["h"] / 2)
        if kind == "curve":
            p1 = border_point(ca, ha, cb)
            p2 = border_point(cb, hb, ca)
            draw_edge(ax, p1, p2, label, lpos, kind="curve")
        elif manual or kind == "straight":
            p1 = border_point(ca, ha, cb)
            p2 = border_point(cb, hb, ca)
            draw_edge(ax, p1, p2, label, lpos, kind="straight")
        else:
            if direction == "TD":
                p1 = (ca[0], ca[1] - ha[1])
                p2 = (cb[0], cb[1] + hb[1])
            else:
                p1 = (ca[0] + ha[0], ca[1])
                p2 = (cb[0] - hb[0], cb[1])
            draw_edge(ax, p1, p2, label, lpos, kind="elbow", direction=direction)

    fig.savefig(out_path, dpi=220, bbox_inches="tight", pad_inches=0.06, facecolor="white")
    plt.close(fig)
    return out_path


# label, shape helpers
def n(i, label, shape="rect"):
    return (i, label, shape)


SPECS = {
    ("Unit-1-OOP-Concepts", 1): {
        "dir": "TD",
        "nodes": [n("A", "Programming Paradigms"),
                  n("B", "Procedural<br/>(functions pe focus)"),
                  n("C", "Object-Oriented<br/>(objects pe focus)"),
                  n("B1", "Data alag, functions alag<br/>Function data ko process karta hai"),
                  n("C1", "Data + functions<br/>ek hi unit (object) me bandhe hote hain")],
        "edges": [("A", "B"), ("A", "C"), ("B", "B1"), ("C", "C1")],
    },
    ("Unit-1-OOP-Concepts", 2): {
        "manual": {"User": (0, 0), "C1": (5.0, 0)},
        "nodes": [n("User", "User / Program"),
                  n("C1", "Class = Dabba<br/>Data + Functions bandhe hue")],
        "edges": [("User", "C1", "method call\n(message)", "straight", "above"),
                  ("C1", "User", "result wapas", "curve", "below")],
        "annotations": [(2.5, 1.55, "OOP Style")],
    },
    ("Unit-1-OOP-Concepts", 3): {
        "dir": "LR",
        "nodes": [n("O", "OBJECT"),
                  n("S", "State<br/>kya data hai?<br/>(attribute values)"),
                  n("B", "Behaviour<br/>kya kar sakta hai?<br/>(methods)"),
                  n("I", "Identity<br/>kaunsi cheez hai?<br/>(alag pehchan)")],
        "edges": [("O", "S"), ("O", "B"), ("O", "I")],
    },
    ("Unit-1-OOP-Concepts", 4): {
        "dir": "LR",
        "nodes": [n("OOP", "OOP ke<br/>4 Pillars"),
                  n("E", "1. Encapsulation<br/>Data + functions ko<br/>ek jagah band karo"),
                  n("Ab", "2. Abstraction<br/>Sirf zaroori cheez<br/>dikhao, andar chhupao"),
                  n("I", "3. Inheritance<br/>Purani class se<br/>nayi class banao"),
                  n("P", "4. Polymorphism<br/>Ek naam, kai roop<br/>(kaam)")],
        "edges": [("OOP", "E"), ("OOP", "Ab"), ("OOP", "I"), ("OOP", "P")],
    },
    ("Unit-1-OOP-Concepts", 5): {
        "dir": "LR",
        "nodes": [n("R", "Relationships"),
                  n("A", "Association<br/>sirf 'connection'<br/>(jaanna-pehchanna)"),
                  n("Ag", "Aggregation<br/>'has-a' kamzor<br/>(part bahar reh sakta hai)"),
                  n("Co", "Composition<br/>'has-a' mazboot<br/>(part andar hi hai)")],
        "edges": [("R", "A"), ("R", "Ag"), ("R", "Co")],
    },
    ("Unit-2-Cpp-Basics", 1): {
        "dir": "TD",
        "nodes": [n("A", "1. Preprocessor Directive<br/>#include ..."),
                  n("B", "2. Namespace<br/>using namespace std;"),
                  n("C", "3. main() function<br/>program yahan se shuru hota hai"),
                  n("D", "4. Statements / Body<br/>{ ... return 0; }")],
        "edges": [("A", "B"), ("B", "C"), ("C", "D")],
    },
    ("Unit-2-Cpp-Basics", 2): {  # printed vertically for readability (was LR in MD)
        "dir": "TD",
        "nodes": [n("A", "1. Source Code<br/>program.cpp<br/>(insaan ki bhasha)"),
                  n("B", "2. Compiler<br/>preprocess → compile<br/>(machine code .o)"),
                  n("C", "3. Linker<br/>saare object + library<br/>jodta hai → .exe"),
                  n("D", "4. Loader<br/>program ko memory<br/>me bharata hai"),
                  n("E", "5. Execution<br/>CPU program<br/>chalata hai → Output")],
        "edges": [("A", "B"), ("B", "C"), ("C", "D"), ("D", "E")],
    },
    ("Unit-2-Cpp-Basics", 3): {
        "dir": "TD",
        "nodes": [n("DT", "Data Types"),
                  n("B", "Built-in<br/>(pehle se mile hue)"),
                  n("D", "Derived<br/>(built-in se bane)"),
                  n("U", "User-defined<br/>(khud ke banaye)"),
                  n("B1", "int, float, double<br/>char, bool, void"),
                  n("D1", "array, pointer<br/>reference"),
                  n("U1", "class, struct<br/>enum, union")],
        "edges": [("DT", "B"), ("DT", "D"), ("DT", "U"), ("B", "B1"), ("D", "D1"), ("U", "U1")],
    },
    ("Unit-2-Cpp-Basics", 4): {
        "dir": "TD",
        "nodes": [n("CS", "Control Structures"),
                  n("S", "Sequential<br/>upar se neeche<br/>ek-ek line"),
                  n("D", "Conditional / Decision<br/>if, if-else, switch<br/>(choose karo)"),
                  n("L", "Looping<br/>for, while, do-while<br/>(repeat karo)")],
        "edges": [("CS", "S"), ("CS", "D"), ("CS", "L")],
    },
    ("Unit-2-Cpp-Basics", 5): {
        "dir": "TD",
        "nodes": [n("A", "Start"),
                  n("B", "Condition<br/>true?", "diamond"),
                  n("C", "if ka block chalao"),
                  n("D", "else ka block chalao"),
                  n("E", "End")],
        "edges": [("A", "B"), ("B", "C", "Haan"), ("B", "D", "Nahi"), ("C", "E"), ("D", "E")],
    },
    ("Unit-2-Cpp-Basics", 6): {
        "manual": {"F1": (0, 0), "F2": (2.7, 0), "F3": (5.4, 0), "F4": (8.1, 0), "F5": (2.7, -2.3)},
        "nodes": [n("F1", "Initialization"),
                  n("F2", "Condition?", "diamond"),
                  n("F3", "Body chalao"),
                  n("F4", "Update<br/>(i++)"),
                  n("F5", "Loop band")],
        "edges": [("F1", "F2", None, "straight"),
                  ("F2", "F3", "true", "straight", "above"),
                  ("F3", "F4", None, "straight"),
                  ("F4", "F2", "wapas condition par", "curve", "below"),
                  ("F2", "F5", "false", "straight", "left")],
        "annotations": [(1.15, 1.15, "for loop")],
    },
    ("Unit-2-Cpp-Basics", 7): {
        "manual": {"Caller": (0, 0), "Func": (5.6, 0)},
        "nodes": [n("Caller", "Calling code<br/>(main)"),
                  n("Func", "Function<br/>add(a, b)<br/>{ return a+b; }")],
        "edges": [("Caller", "Func", "arguments bhejo\nadd(10, 20)", "straight", "above"),
                  ("Func", "Caller", "return value wapas\n30", "curve", "below")],
    },
    ("Unit-2-Cpp-Basics", 8): {
        "dir": "LR",
        "nodes": [n("A", "Arguments<br/>add(10, 20)<br/>(bheji gayi values)"),
                  n("B", "Parameters<br/>a = 10, b = 20<br/>(function ke andar)"),
                  n("C", "return a+b<br/>= 30 wapas")],
        "edges": [("A", "B"), ("B", "C")],
    },
    ("Unit-3-Classes-Inheritance-Polymorphism", 1): {
        "dir": "TD",
        "nodes": [n("P", "Polymorphism"),
                  n("CT", "Compile-time (Static Binding)<br/>chunav compiler karta hai<br/>program likhte time"),
                  n("RT", "Run-time (Dynamic Binding)<br/>chunav run time par hota hai<br/>asli object decide karta hai"),
                  n("CT1", "Function Overloading<br/>Operator Overloading"),
                  n("RT1", "Function Overriding<br/>(virtual functions se)")],
        "edges": [("P", "CT"), ("P", "RT"), ("CT", "CT1"), ("RT", "RT1")],
    },
    ("Unit-3-Classes-Inheritance-Polymorphism", 2): {
        "manual": {"O1": (0, 1.9), "O2": (0, 0.95), "O3": (0, 0),
                   "OC": (2.7, 0.95),
                   "B1": (6.0, 1.9), "B2": (6.0, 0.95), "OC2": (6.0, 0)},
        "nodes": [n("O1", "add(int, int)"),
                  n("O2", "add(double, double)"),
                  n("O3", "add(int, int, int)"),
                  n("OC", "Alag parameters<br/>compiler chunta hai"),
                  n("B1", "Animal::sound()"),
                  n("B2", "Dog::sound()"),
                  n("OC2", "Derived wala jeet ta hai<br/>run time par")],
        "edges": [("O1", "OC", None, "straight"),
                  ("O2", "OC", None, "straight"),
                  ("O3", "OC", None, "straight"),
                  ("B1", "B2", "same\nsignature", "straight", "right"),
                  ("B2", "OC2", None, "straight")],
        "annotations": [(1.35, 3.05, "OVERLOADING"),
                        (6.0, 3.05, "OVERRIDING")],
    },
    ("Unit-3-Classes-Inheritance-Polymorphism", 3): {
        "dir": "TD",
        "nodes": [n("A", "Animal* a = new Dog()"),
                  n("B", "a ka type?<br/>Animal (pointer)", "diamond"),
                  n("C", "virtual hai?", "diamond"),
                  n("D", "Animal::sound() chalega<br/>(pointer decide karta hai) ✗"),
                  n("E", "Dog::sound() chalega<br/>(asli object decide karta hai) ✓")],
        "edges": [("A", "B"), ("B", "C"), ("C", "D", "Nahi"), ("C", "E", "Haan")],
    },
}


def render_all(out_dir: pathlib.Path):
    out_dir.mkdir(parents=True, exist_ok=True)
    paths = {}
    for (stem, idx), spec in SPECS.items():
        out = out_dir / f"diag_{stem}_{idx}.png"
        render(spec, out)
        paths[(stem, idx)] = out
        print("rendered", out)
    return paths
