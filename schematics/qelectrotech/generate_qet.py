#!/usr/bin/env python3
"""
SPDX-License-Identifier: MIT
Copyright (c) 2027 Uwe Martin

Generate a complete, self-contained 4-folio QElectroTech (.qet, v0.200.1)
wiring diagram for the AquariumControl control cabinet.

Folios:
  1. Power Supply & Distribution (230 V AC Mains Inlet -> Q1 -> Q2 -> G1 12 V DC PSU)
  2. 230 V AC Actuators, External Protection Relays (K1-K5) & Fuses (F1-F7)
  3. 12 V DC Actuators, Fuses (F8-F14) & DIN Rail Terminals (X1:1-14)
  4. Control Electronics, Raspberry Pi HAT Rev V1 Pinout & Sensors

All built-in IEC 60617 symbols from the local QElectroTech installation (plus
custom embedded symbols for CONTROLLINO MEGA, Mean Well NDR-120-12, Raspberry Pi 4B,
RPi Interface Board Rev V1, Reltech HYDES1D DIN-rail sockets, and sensors) are
embedded directly inside the project's <collection> so the resulting .qet file
opens cleanly on any QElectroTech installation without missing symbols.
"""

from __future__ import annotations

import sys
import uuid
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List, Optional, Tuple

NAMESPACE = uuid.UUID("a3f7d410-9e2b-4c61-8f2a-1d7e90c3b501")
QET_ELEMENTS_ROOT = Path("/Applications/qelectrotech.app/Contents/Resources/elements")
SCRIPT_DIR = Path(__file__).resolve().parent
OUTPUT_QET = SCRIPT_DIR / "aquarium_control_cabinet.qet"


def uid(key: str) -> str:
    return "{" + str(uuid.uuid5(NAMESPACE, key)) + "}"


# Wire style presets (color, bicolor, color2, dash_size, conductor_color, section, condsize)
WIRE_STYLES = {
    "AC_L_MAIN":  ("#8B4513", "false", "#000000", "2", "BN",   "2.5 mm²", "1.6"),
    "AC_N_MAIN":  ("#0055FF", "false", "#000000", "2", "BU",   "2.5 mm²", "1.6"),
    "AC_PE_MAIN": ("#00AA00", "true",  "#FFFF00", "5", "GNYE", "2.5 mm²", "1.6"),
    "AC_L":       ("#8B4513", "false", "#000000", "2", "BN",   "1.5 mm²", "1.2"),
    "AC_L_SW":    ("#111111", "false", "#000000", "2", "BK",   "1.5 mm²", "1.2"),
    "AC_N":       ("#0055FF", "false", "#000000", "2", "BU",   "1.5 mm²", "1.2"),
    "AC_PE":      ("#00AA00", "true",  "#FFFF00", "5", "GNYE", "1.5 mm²", "1.2"),
    "DC_12V_BUS": ("#CC0000", "false", "#000000", "2", "RD",   "1.5 mm²", "1.5"),
    "DC_0V_BUS":  ("#222222", "false", "#000000", "2", "BK",   "1.5 mm²", "1.5"),
    "DC_12V":     ("#CC0000", "false", "#000000", "2", "RD",   "0.75 mm²", "1.0"),
    "DC_12V_SW":  ("#D35400", "false", "#000000", "2", "OG",   "0.75 mm²", "1.0"),
    "DC_0V":      ("#222222", "false", "#000000", "2", "BK",   "0.75 mm²", "1.0"),
    "DC_5V":      ("#E74C3C", "false", "#000000", "2", "RD",   "PCB/HAT",  "1.2"),
    "DC_3V3":     ("#E67E22", "false", "#000000", "2", "OG",   "0.25 mm²", "1.0"),
    "SIG_I2C":    ("#6A1B9A", "false", "#000000", "2", "VT",   "0.25 mm²", "1.0"),
    "SIG_1W":     ("#1E8449", "false", "#000000", "2", "GN",   "0.25 mm²", "1.0"),
    "SIG_GPIO":   ("#00838F", "false", "#000000", "2", "TQ",   "0.5 mm²",  "1.0"),
    "SIG_COAX":   ("#37474F", "false", "#000000", "2", "GY",   "RG-174",   "1.2"),
    "SIG_USB":    ("#283593", "false", "#000000", "2", "USB",  "USB 2.0",  "1.5"),
}

ORI_STR_TO_INT = {"n": "0", "e": "1", "s": "2", "w": "3"}


def make_custom_block_elmt(
    name: str,
    title: str,
    width: int,
    height: int,
    terminals: List[Tuple[str, int, int, str, str]],
    header_lines: List[str],
    body_lines: Optional[List[Tuple[int, int, str, int]]] = None,
    fill_color: str = "none",
    link_type: str = "simple",
    show_dynamic_label: bool = True,
) -> ET.Element:
    """
    Create a crisp IEC-style custom QElectroTech <element name="..."> wrapping a <definition>.
    If any terminal has orientation 'n', a dedicated 16 px top pin-label strip is reserved
    above the header band so pin names NEVER overlap the title text.
    """
    elmt_wrapper = ET.Element("element", {"name": name})
    pad = 20
    defn = ET.SubElement(
        elmt_wrapper,
        "definition",
        {
            "height": str(height + 2 * pad),
            "width": str(width + 2 * pad),
            "hotspot_x": str(pad),
            "hotspot_y": str(pad),
            "link_type": link_type,
            "type": "element",
            "version": "0.100.0",
        },
    )
    ET.SubElement(defn, "uuid", {"uuid": uid(f"def:{name}")})
    names = ET.SubElement(defn, "names")
    ET.SubElement(names, "name", {"lang": "en"}).text = title
    ET.SubElement(names, "name", {"lang": "de"}).text = title

    ki = ET.SubElement(defn, "kindInformations")
    if link_type == "master":
        ET.SubElement(ki, "kindInformation", {"name": "type"}).text = "coil"
    ET.SubElement(defn, "informations").text = "AquariumControl Hardware Wiring Schematic (MIT)"
    desc = ET.SubElement(defn, "description")

    ET.SubElement(
        desc,
        "rect",
        {
            "x": "0", "y": "0", "width": str(width), "height": str(height),
            "rx": "2", "ry": "2", "antialias": "false",
            "style": f"line-style:normal;line-weight:normal;filling:{fill_color};color:black",
        },
    )

    has_north_pins = any(tori == "n" for _, _, _, tori, _ in terminals)
    top_pin_strip = 16 if has_north_pins else 0
    if top_pin_strip:
        ET.SubElement(
            desc,
            "line",
            {
                "x1": "0", "y1": str(top_pin_strip), "x2": str(width), "y2": str(top_pin_strip),
                "end1": "none", "end2": "none", "length1": "1.5", "length2": "1.5",
                "antialias": "false", "style": "line-style:dotted;line-weight:thin;filling:none;color:gray",
            },
        )

    header_h = top_pin_strip + (16 * len(header_lines) + 8 if header_lines else 0)
    if header_lines and height > header_h + 15:
        ET.SubElement(
            desc,
            "line",
            {
                "x1": "0", "y1": str(header_h), "x2": str(width), "y2": str(header_h),
                "end1": "none", "end2": "none", "length1": "1.5", "length2": "1.5",
                "antialias": "false", "style": "line-style:normal;line-weight:thin;filling:none;color:black",
            },
        )
    for idx, hline in enumerate(header_lines):
        ET.SubElement(
            desc,
            "text",
            {
                "x": "6",
                "y": str(top_pin_strip + 14 + idx * 15),
                "text": hline,
                "font": "Liberation Sans,8,-1,5,75,0,0,0,0,0,Bold" if idx == 0 else "Liberation Sans,7,-1,5,50,0,0,0,0,0,Regular",
                "color": "#000000",
                "rotation": "0",
            },
        )

    if body_lines:
        for bx, by, btxt, fsz in body_lines:
            ET.SubElement(
                desc,
                "text",
                {
                    "x": str(bx), "y": str(by), "text": btxt,
                    "font": f"Liberation Sans,{fsz},-1,5,50,0,0,0,0,0,Regular",
                    "color": "#333333", "rotation": "0",
                },
            )

    if show_dynamic_label:
        dt_lbl = ET.SubElement(
            desc,
            "dynamic_text",
            {
                "Halignment": "AlignLeft", "Valignment": "AlignTop",
                "font": "Liberation Sans,9,-1,5,75,0,0,0,0,0,Bold",
                "frame": "false", "keep_visual_rotation": "false", "rotation": "0",
                "text_from": "ElementInfo", "text_width": "-1",
                "uuid": uid(f"dt_lbl:{name}"), "x": "0", "y": "-18", "z": "1",
            },
        )
        ET.SubElement(dt_lbl, "text")
        ET.SubElement(dt_lbl, "info_name").text = "label"

    for tkey, tx, ty, tori, plabel in terminals:
        bx, by = max(0, min(width, tx)), max(0, min(height, ty))
        if (bx, by) != (tx, ty):
            ET.SubElement(
                desc,
                "line",
                {
                    "x1": str(bx), "y1": str(by), "x2": str(tx), "y2": str(ty),
                    "end1": "none", "end2": "none", "length1": "1.5", "length2": "1.5",
                    "antialias": "false", "style": "line-style:normal;line-weight:normal;filling:none;color:black",
                },
            )
        if plabel:
            if tori == "n":
                px, py = max(3, bx - len(plabel) * 2), by + 11
            elif tori == "s":
                px, py = max(3, bx - len(plabel) * 2), by - 4
            elif tori == "w":
                px, py = bx + 5, by + 3
            else:  # 'e'
                px, py = max(4, bx - max(24, len(plabel) * 5 + 4)), by + 3
            ET.SubElement(
                desc,
                "text",
                {
                    "x": str(px), "y": str(py), "text": plabel,
                    "font": "Liberation Sans,6,-1,5,50,0,0,0,0,0,Regular",
                    "color": "#000000", "rotation": "0",
                },
            )
        ET.SubElement(
            desc,
            "terminal",
            {
                "name": tkey, "orientation": tori, "type": "Generic",
                "uuid": uid(f"term:{name}:{tkey}"), "x": str(tx), "y": str(ty),
            },
        )

    return elmt_wrapper


def make_bus_tap_elmt(name: str, branch_dir: str = "s") -> ET.Element:
    """Compact 3-way T-junction with solder dot (W, E, and S or N)."""
    elmt_wrapper = ET.Element("element", {"name": name})
    defn = ET.SubElement(
        elmt_wrapper,
        "definition",
        {
            "height": "30", "width": "30", "hotspot_x": "15", "hotspot_y": "15",
            "link_type": "terminal", "type": "element", "version": "0.100.0",
        },
    )
    ET.SubElement(defn, "uuid", {"uuid": uid(f"def:{name}")})
    names = ET.SubElement(defn, "names")
    ET.SubElement(names, "name", {"lang": "en"}).text = f"Bus tap ({branch_dir})"
    ET.SubElement(defn, "informations").text = "AquariumControl bus tap"
    desc = ET.SubElement(defn, "description")
    ET.SubElement(desc, "line", {
        "x1": "-10", "y1": "0", "x2": "10", "y2": "0",
        "end1": "none", "end2": "none", "length1": "1.5", "length2": "1.5",
        "antialias": "false", "style": "line-style:normal;line-weight:normal;filling:none;color:black",
    })
    by = 10 if branch_dir == "s" else -10
    ET.SubElement(desc, "line", {
        "x1": "0", "y1": "0", "x2": "0", "y2": str(by),
        "end1": "none", "end2": "none", "length1": "1.5", "length2": "1.5",
        "antialias": "false", "style": "line-style:normal;line-weight:normal;filling:none;color:black",
    })
    ET.SubElement(desc, "ellipse", {
        "x": "-2", "y": "-2", "width": "4", "height": "4",
        "antialias": "true", "style": "line-style:normal;line-weight:thin;filling:black;color:black",
    })
    ET.SubElement(desc, "terminal", {"name": "W", "orientation": "w", "type": "Generic", "uuid": uid(f"term:{name}:W"), "x": "-10", "y": "0"})
    ET.SubElement(desc, "terminal", {"name": "E", "orientation": "e", "type": "Generic", "uuid": uid(f"term:{name}:E"), "x": "10", "y": "0"})
    ET.SubElement(desc, "terminal", {"name": "B", "orientation": branch_dir, "type": "Generic", "uuid": uid(f"term:{name}:B"), "x": "0", "y": str(by)})
    return elmt_wrapper


def make_clean_terminal_elmt(name: str, horizontal: bool = False) -> ET.Element:
    """Clean DIN-rail feed-through terminal (vertical N/S or horizontal W/E) without stray '_' placeholder."""
    elmt_wrapper = ET.Element("element", {"name": name})
    defn = ET.SubElement(
        elmt_wrapper,
        "definition",
        {
            "height": "40", "width": "40", "hotspot_x": "20", "hotspot_y": "20",
            "link_type": "terminal", "type": "element", "version": "0.100.0",
        },
    )
    ET.SubElement(defn, "uuid", {"uuid": uid(f"def:{name}")})
    names = ET.SubElement(defn, "names")
    ET.SubElement(names, "name", {"lang": "en"}).text = "DIN-rail terminal"
    ET.SubElement(defn, "informations").text = "AquariumControl DIN-rail terminal"
    desc = ET.SubElement(defn, "description")

    if horizontal:
        ET.SubElement(desc, "line", {"x1": "-10", "y1": "0", "x2": "-3", "y2": "0", "end1": "none", "end2": "none", "length1": "1.5", "length2": "1.5", "antialias": "false", "style": "line-style:normal;line-weight:normal;filling:none;color:black"})
        ET.SubElement(desc, "line", {"x1": "3", "y1": "0", "x2": "10", "y2": "0", "end1": "none", "end2": "none", "length1": "1.5", "length2": "1.5", "antialias": "false", "style": "line-style:normal;line-weight:normal;filling:none;color:black"})
        ET.SubElement(desc, "terminal", {"name": "IN", "orientation": "w", "type": "Generic", "uuid": uid(f"term:{name}:IN"), "x": "-10", "y": "0"})
        ET.SubElement(desc, "terminal", {"name": "OUT", "orientation": "e", "type": "Generic", "uuid": uid(f"term:{name}:OUT"), "x": "10", "y": "0"})
        lx, ly = "-14", "-16"
    else:
        ET.SubElement(desc, "line", {"x1": "0", "y1": "-10", "x2": "0", "y2": "-3", "end1": "none", "end2": "none", "length1": "1.5", "length2": "1.5", "antialias": "false", "style": "line-style:normal;line-weight:normal;filling:none;color:black"})
        ET.SubElement(desc, "line", {"x1": "0", "y1": "3", "x2": "0", "y2": "10", "end1": "none", "end2": "none", "length1": "1.5", "length2": "1.5", "antialias": "false", "style": "line-style:normal;line-weight:normal;filling:none;color:black"})
        ET.SubElement(desc, "terminal", {"name": "IN", "orientation": "n", "type": "Generic", "uuid": uid(f"term:{name}:IN"), "x": "0", "y": "-10"})
        ET.SubElement(desc, "terminal", {"name": "OUT", "orientation": "s", "type": "Generic", "uuid": uid(f"term:{name}:OUT"), "x": "0", "y": "10"})
        lx, ly = "6", "-9"

    ET.SubElement(desc, "ellipse", {
        "x": "-3", "y": "-3", "width": "6", "height": "6",
        "antialias": "true", "style": "line-style:normal;line-weight:normal;filling:white;color:black",
    })
    dt = ET.SubElement(desc, "dynamic_text", {
        "Halignment": "AlignLeft", "Valignment": "AlignTop",
        "font": "Liberation Sans,7,-1,5,50,0,0,0,0,0,Regular",
        "frame": "false", "keep_visual_rotation": "false", "rotation": "0",
        "text_from": "ElementInfo", "text_width": "-1",
        "uuid": uid(f"dt_lbl:{name}"), "x": lx, "y": ly, "z": "1",
    })
    ET.SubElement(dt, "text")
    ET.SubElement(dt, "info_name").text = "label"
    return elmt_wrapper


def make_socket_elmt() -> ET.Element:
    """Reltech HYDES1D DIN-rail 230 V AC power socket with energized status LED (L1, PE, N on top)."""
    name = "din_socket_hydes1d.elmt"
    elmt_wrapper = ET.Element("element", {"name": name})
    defn = ET.SubElement(
        elmt_wrapper,
        "definition",
        {
            "height": "90", "width": "80", "hotspot_x": "40", "hotspot_y": "30",
            "link_type": "simple", "type": "element", "version": "0.100.0",
        },
    )
    ET.SubElement(defn, "uuid", {"uuid": uid(f"def:{name}")})
    names = ET.SubElement(defn, "names")
    ET.SubElement(names, "name", {"lang": "en"}).text = "DIN-Rail 230V AC Socket (Reltech HYDES1D)"
    ET.SubElement(defn, "informations").text = "AquariumControl Reltech HYDES1D 230V AC 16A DIN socket with LED"
    desc = ET.SubElement(defn, "description")

    ET.SubElement(desc, "rect", {
        "x": "-30", "y": "0", "width": "60", "height": "50", "rx": "3", "ry": "3",
        "antialias": "false", "style": "line-style:normal;line-weight:normal;filling:none;color:black",
    })
    ET.SubElement(desc, "ellipse", {
        "x": "-12", "y": "16", "width": "24", "height": "24",
        "antialias": "true", "style": "line-style:normal;line-weight:normal;filling:none;color:black",
    })
    ET.SubElement(desc, "ellipse", {
        "x": "-7", "y": "26", "width": "3", "height": "3",
        "antialias": "true", "style": "line-style:normal;line-weight:thin;filling:black;color:black",
    })
    ET.SubElement(desc, "ellipse", {
        "x": "4", "y": "26", "width": "3", "height": "3",
        "antialias": "true", "style": "line-style:normal;line-weight:thin;filling:black;color:black",
    })
    ET.SubElement(desc, "ellipse", {
        "x": "19", "y": "20", "width": "5", "height": "5",
        "antialias": "true", "style": "line-style:normal;line-weight:thin;filling:green;color:black",
    })
    for lbl, tx in [("L1", -20), ("PE", 0), ("N", 20)]:
        ET.SubElement(desc, "line", {
            "x1": str(tx), "y1": "-10", "x2": str(tx), "y2": "0",
            "end1": "none", "end2": "none", "length1": "1.5", "length2": "1.5",
            "antialias": "false", "style": "line-style:normal;line-weight:normal;filling:none;color:black",
        })
        ET.SubElement(desc, "text", {
            "x": str(tx - 5), "y": "10", "text": lbl,
            "font": "Liberation Sans,6,-1,5,50,0,0,0,0,0,Regular", "color": "#000000", "rotation": "0",
        })
        ET.SubElement(desc, "terminal", {
            "name": lbl, "orientation": "n", "type": "Generic",
            "uuid": uid(f"term:{name}:{lbl}"), "x": str(tx), "y": "-10",
        })

    for iname, yoff, weight in [("label", 52, "75"), ("comment", 66, "50")]:
        dt = ET.SubElement(desc, "dynamic_text", {
            "Halignment": "AlignHCenter", "Valignment": "AlignTop",
            "font": f"Liberation Sans,8,-1,5,{weight},0,0,0,0,0,{'Bold' if weight=='75' else 'Regular'}",
            "frame": "false", "keep_visual_rotation": "false", "rotation": "0",
            "text_from": "ElementInfo", "text_width": "-1",
            "uuid": uid(f"dt_{iname}:{name}"), "x": "-28", "y": str(yoff), "z": "1",
        })
        ET.SubElement(dt, "text")
        ET.SubElement(dt, "info_name").text = iname

    return elmt_wrapper


class SymbolRegistry:
    """Loads built-in QET .elmt files and registers custom .elmt definitions for embedding."""

    def __init__(self) -> None:
        self.symbols: Dict[str, Tuple[ET.Element, Dict[str, Tuple[str, int, int, str]]]] = {}

    def register_builtin(self, rel_path: str) -> str:
        embed_path = f"embed://import/{rel_path}"
        if embed_path in self.symbols:
            return embed_path
        src = QET_ELEMENTS_ROOT / rel_path
        if not src.is_file():
            raise FileNotFoundError(f"QET built-in element not found: {src}")
        defn = ET.parse(src).getroot()
        wrapper = ET.Element("element", {"name": src.name})
        wrapper.append(defn)
        tmap = self._extract_terminals(defn)
        self.symbols[embed_path] = (wrapper, tmap)
        return embed_path

    def register_custom(self, category: str, wrapper: ET.Element) -> str:
        name = wrapper.attrib["name"]
        embed_path = f"embed://import/{category}/{name}"
        defn = wrapper.find("definition")
        assert defn is not None
        tmap = self._extract_terminals(defn)
        self.symbols[embed_path] = (wrapper, tmap)
        return embed_path

    @staticmethod
    def _extract_terminals(defn: ET.Element) -> Dict[str, Tuple[str, int, int, str]]:
        tmap: Dict[str, Tuple[str, int, int, str]] = {}
        for idx, t in enumerate(defn.findall(".//terminal")):
            tu = t.attrib["uuid"]
            tx = int(float(t.attrib["x"]))
            ty = int(float(t.attrib["y"]))
            tori = t.attrib["orientation"]
            tname = t.attrib.get("name", "")
            tmap[f"#{idx}"] = (tu, tx, ty, tori)
            if tname and tname not in tmap:
                tmap[tname] = (tu, tx, ty, tori)
            tmap[f"({tx},{ty})"] = (tu, tx, ty, tori)
        return tmap

    def build_collection(self) -> ET.Element:
        coll = ET.Element("collection")
        root_cat = ET.SubElement(coll, "category", {"name": "import"})
        names = ET.SubElement(root_cat, "names")
        ET.SubElement(names, "name", {"lang": "en"}).text = "Imported elements"
        ET.SubElement(names, "name", {"lang": "de"}).text = "Importierte Elemente"

        cat_nodes: Dict[Tuple[str, ...], ET.Element] = {(): root_cat}

        def get_cat(parts: Tuple[str, ...]) -> ET.Element:
            if parts in cat_nodes:
                return cat_nodes[parts]
            parent = get_cat(parts[:-1])
            c = ET.SubElement(parent, "category", {"name": parts[-1]})
            cn = ET.SubElement(c, "names")
            ET.SubElement(cn, "name", {"lang": "en"}).text = parts[-1]
            cat_nodes[parts] = c
            return c

        for embed_path, (wrapper, _) in sorted(self.symbols.items()):
            rel = embed_path[len("embed://import/"):]
            parts = tuple(rel.split("/")[:-1])
            cat = get_cat(parts)
            cat.append(wrapper)
        return coll


class DiagramBuilder:
    """Helper to place elements, conductors, labels, boxes, and cross-reference links on a QET folio."""

    def __init__(
        self,
        order: int,
        title: str,
        registry: SymbolRegistry,
        cols: int = 22,
        rows: int = 12,
        colsize: int = 60,
        rowsize: int = 80,
    ) -> None:
        self.order = order
        self.title = title
        self.registry = registry
        self.cols = cols
        self.rows = rows
        self.colsize = colsize
        self.rowsize = rowsize
        self.uuid = uid(f"diagram:{order}:{title}")

        self.elements_xml: List[ET.Element] = []
        self.conductors_xml: List[ET.Element] = []
        self.inputs_xml: List[ET.Element] = []
        self.shapes_xml: List[ET.Element] = []
        self.elem_meta: Dict[str, Tuple[str, str, int, int, int]] = {}
        self.elem_links: Dict[str, List[str]] = {}
        self._term_id_counter = 0

    def add_element(
        self,
        key: str,
        embed_path: str,
        x: int,
        y: int,
        orientation: int = 0,
        label: str = "",
        comment: str = "",
        manufacturer: str = "",
        designation: str = "",
        description: str = "",
        prefix: str = "",
        label_offset: Optional[Tuple[int, int]] = None,
        comment_offset: Optional[Tuple[int, int]] = None,
    ) -> str:
        euuid = uid(f"el:{self.order}:{key}")
        self.elem_meta[key] = (euuid, embed_path, x, y, orientation)
        wrapper, _ = self.registry.symbols[embed_path]
        defn = wrapper.find("definition")
        assert defn is not None

        el = ET.Element(
            "element",
            {
                "freezeLabel": "false", "is_movable": "1", "orientation": str(orientation),
                "prefix": prefix, "type": embed_path, "uuid": euuid,
                "x": str(x), "y": str(y), "z": "10",
            },
        )

        terms_el = ET.SubElement(el, "terminals")
        for t in defn.findall(".//terminal"):
            self._term_id_counter += 1
            ET.SubElement(
                terms_el,
                "terminal",
                {
                    "id": str(self._term_id_counter),
                    "orientation": ORI_STR_TO_INT[t.attrib["orientation"]],
                    "x": t.attrib["x"],
                    "y": t.attrib["y"],
                },
            )

        ET.SubElement(el, "inputs")

        infos = ET.SubElement(el, "elementInformations")
        for fname, fval, fshow in [
            ("label", label, "1" if label else "0"),
            ("comment", comment, "1" if comment else "0"),
            ("manufacturer", manufacturer, "0"),
            ("designation", designation, "0"),
            ("description", description, "0"),
        ]:
            if fval or fname in ("label", "comment"):
                ei = ET.SubElement(infos, "elementInformation", {"name": fname, "show": fshow})
                ei.text = fval

        dyn_container = ET.SubElement(el, "dynamic_texts")
        for dt in defn.findall(".//dynamic_text"):
            info_name_el = dt.find("info_name")
            iname = info_name_el.text if info_name_el is not None else None
            tx = dt.attrib.get("x", "0")
            ty = dt.attrib.get("y", "0")
            if iname == "label" and label_offset is not None:
                tx, ty = str(label_offset[0]), str(label_offset[1])
            elif iname == "comment" and comment_offset is not None:
                tx, ty = str(comment_offset[0]), str(comment_offset[1])
            det = ET.SubElement(
                dyn_container,
                "dynamic_elmt_text",
                {
                    "Halignment": dt.attrib.get("Halignment", "AlignLeft"),
                    "Valignment": dt.attrib.get("Valignment", "AlignTop"),
                    "font": dt.attrib.get("font", "Liberation Sans,8,-1,5,50,0,0,0,0,0,Regular"),
                    "frame": dt.attrib.get("frame", "false"),
                    "keep_visual_rotation": dt.attrib.get("keep_visual_rotation", "false"),
                    "rotation": dt.attrib.get("rotation", "0"),
                    "rotation_point_center": "false",
                    "text_from": dt.attrib.get("text_from", "UserText"),
                    "text_width": dt.attrib.get("text_width", "-1"),
                    "uuid": uid(f"det:{self.order}:{key}:{dt.attrib.get('uuid', iname)}"),
                    "x": tx,
                    "y": ty,
                },
            )
            txt_el = ET.SubElement(det, "text")
            if iname == "label":
                txt_el.text = label
            elif iname == "comment":
                txt_el.text = comment
            else:
                orig_t = dt.find("text")
                txt_el.text = orig_t.text if orig_t is not None else ""
            if iname:
                ET.SubElement(det, "info_name").text = iname

        ET.SubElement(el, "texts_groups")
        self.elements_xml.append(el)
        return euuid

    def add_link(self, elem_key: str, peer_uuid: str) -> None:
        self.elem_links.setdefault(elem_key, []).append(peer_uuid)

    def connect(
        self,
        key1: str,
        term1: str,
        key2: str,
        term2: str,
        style: str,
        num: str = "",
        show_text: bool = True,
    ) -> None:
        e1_uuid, p1, _, _, _ = self.elem_meta[key1]
        e2_uuid, p2, _, _, _ = self.elem_meta[key2]
        t1_uuid = self.registry.symbols[p1][1][term1][0]
        t2_uuid = self.registry.symbols[p2][1][term2][0]
        color, bicolor, color2, dash, ccol, csec, csize = WIRE_STYLES[style]
        cuuid = uid(f"cond:{self.order}:{key1}:{term1}->{key2}:{term2}:{num}")

        c = ET.Element(
            "conductor",
            {
                "bicolor": bicolor, "bus": "", "cable": "", "color": color, "color2": color2,
                "condsize": csize, "conductor_color": ccol, "conductor_section": csec,
                "dash-size": dash, "displaytext": "1" if (show_text and num) else "0",
                "element1": e1_uuid, "element2": e2_uuid, "formula": num, "freezeLabel": "false",
                "function": "", "horizontal-alignment": "AlignBottom", "horizrotatetext": "0",
                "num": num, "numsize": "7", "onetextperfolio": "0", "tension_protocol": "",
                "terminal1": t1_uuid, "terminal2": t2_uuid, "text_color": "#000000",
                "type": "multi", "uuid": cuuid, "vertical-alignment": "AlignRight",
                "vertirotatetext": "270", "x": "0", "y": "0",
            },
        )
        ET.SubElement(c, "sequentialNumbers")
        self.conductors_xml.append(c)

    def add_text(self, x: int, y: int, text: str, size: int = 9, bold: bool = False, color: str = "#000000") -> None:
        weight_css = "700" if bold else "400"
        weight_qt = "75" if bold else "50"
        style_qt = "Bold" if bold else "Regular"
        escaped = (
            text.replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace("\n", '</p>\n<p style=" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;">')
        )
        html = (
            '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.0//EN" "http://www.w3.org/TR/REC-html40/strict.dtd">\n'
            '<html><head><meta name="qrichtext" content="1" /><style type="text/css">\n'
            'p, li { white-space: pre-wrap; }\n'
            f'</style></head><body style=" font-family:\'Liberation Sans\'; font-size:{size}pt; font-weight:{weight_css}; font-style:normal; color:{color};">\n'
            f'<p style=" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;">{escaped}</p></body></html>'
        )
        inp = ET.Element(
            "input",
            {
                "x": str(x), "y": str(y), "rotation": "0",
                "font": f"Liberation Sans,{size},-1,5,{weight_qt},0,0,0,0,0,{style_qt}",
                "text": html,
            },
        )
        self.inputs_xml.append(inp)

    def add_box(self, x1: int, y1: int, x2: int, y2: int, color: str = "#666666", dashed: bool = True, width: str = "0.8") -> None:
        sh = ET.Element(
            "shape",
            {
                "closed": "0", "is_movable": "1", "rx": "4", "ry": "4",
                "type": "Rectangle", "x1": str(x1), "y1": str(y1),
                "x2": str(x2), "y2": str(y2), "z": "0",
            },
        )
        ET.SubElement(sh, "pen", {"color": color, "style": "DashLine" if dashed else "SolidLine", "widthF": width})
        ET.SubElement(sh, "brush", {"color": "#000000", "style": "NoBrush"})
        self.shapes_xml.append(sh)

    def to_xml(self) -> ET.Element:
        key_by_uuid = {v[0]: k for k, v in self.elem_meta.items()}
        for el in self.elements_xml:
            k = key_by_uuid[el.attrib["uuid"]]
            peers = self.elem_links.get(k)
            if peers:
                lu = ET.Element("links_uuids")
                for pu in peers:
                    ET.SubElement(lu, "link_uuid", {"uuid": pu})
                el.insert(2, lu)

        diag = ET.Element(
            "diagram",
            {
                "author": "Uwe Martin", "auto_page_num": "",
                "cols": str(self.cols), "colsize": str(self.colsize),
                "conductorAutonum": "", "date": "20270102", "displayAt": "bottom",
                "displaycols": "true", "displayrows": "true",
                "filename": "aquarium_control_cabinet.qet", "folio": f"{self.order}/4",
                "freezeNewConductor": "false", "freezeNewElement": "false",
                "height": str(self.rows * self.rowsize + 20), "indexrev": "1.0",
                "locmach": "Control Cabinet", "order": str(self.order),
                "plant": "AquariumControl", "rows": str(self.rows),
                "rowsize": str(self.rowsize), "title": self.title,
                "uuid": self.uuid, "version": "0.200.1",
            },
        )
        ET.SubElement(
            diag,
            "defaultconductor",
            {
                "bicolor": "false", "bus": "", "cable": "", "color2": "#000000",
                "condsize": "1", "conductor_color": "", "conductor_section": "",
                "dash-size": "2", "displaytext": "1", "formula": "", "function": "",
                "horizontal-alignment": "AlignBottom", "horizrotatetext": "0",
                "num": "", "numsize": "7", "onetextperfolio": "0", "tension_protocol": "",
                "text_color": "#000000", "type": "multi", "vertical-alignment": "AlignRight",
                "vertirotatetext": "270",
            },
        )
        els = ET.SubElement(diag, "elements")
        for el in self.elements_xml:
            els.append(el)
        conds = ET.SubElement(diag, "conductors")
        for c in self.conductors_xml:
            conds.append(c)
        if self.inputs_xml:
            inps = ET.SubElement(diag, "inputs")
            for i in self.inputs_xml:
                inps.append(i)
        if self.shapes_xml:
            shps = ET.SubElement(diag, "shapes")
            for s in self.shapes_xml:
                shps.append(s)
        return diag


def build_project() -> ET.ElementTree:
    reg = SymbolRegistry()

    # Built-in QElectroTech IEC 60617 symbols
    SYM_SRC_1P     = reg.register_builtin("10_electric/10_allpole/110_network_supplies/src_1p_pe_n.elmt")
    SYM_PE         = reg.register_builtin("10_electric/10_allpole/110_network_supplies/terre.elmt")
    SYM_MAIN_SW    = reg.register_builtin("10_electric/10_allpole/200_fuses_protective_gears/20_disconnecting_switches/interrupteur_sectionneur_biphase.elmt")
    SYM_MCB        = reg.register_builtin("10_electric/10_allpole/200_fuses_protective_gears/11_circuit_breakers/disjonct-m_1fn.elmt")
    SYM_FUSE       = reg.register_builtin("10_electric/10_allpole/200_fuses_protective_gears/10_fuses/pojistka1p.elmt")
    SYM_COIL       = reg.register_builtin("10_electric/10_allpole/310_relays_contactors_contacts/01_coils/bobine3.elmt")
    SYM_NO_CONTACT = reg.register_builtin("10_electric/10_allpole/310_relays_contactors_contacts/02_contacts_cross_referencing/01_auxiliary_contacts/con_simple.elmt")
    SYM_COMING     = reg.register_builtin("10_electric/10_allpole/100_folio_referencing/01coming_arrow.elmt")
    SYM_GOING      = reg.register_builtin("10_electric/10_allpole/100_folio_referencing/02going_arrow.elmt")
    SYM_DC_MOTOR   = reg.register_builtin("10_electric/10_allpole/391_consumers_actuators/10_engines/moteur_dc.elmt")
    SYM_AC_MOTOR   = reg.register_builtin("10_electric/10_allpole/391_consumers_actuators/10_engines/moteur_mono.elmt")
    SYM_LEVEL_SW   = reg.register_builtin("10_electric/10_allpole/390_sensors_instruments/12_sensors_level/niv_liquide_no.elmt")

    # Custom embedded symbols
    SYM_TAP_S  = reg.register_custom("aquariumcontrol", make_bus_tap_elmt("bus_tap_s.elmt", "s"))
    SYM_TAP_N  = reg.register_custom("aquariumcontrol", make_bus_tap_elmt("bus_tap_n.elmt", "n"))
    SYM_TERM_V = reg.register_custom("aquariumcontrol", make_clean_terminal_elmt("din_term_v.elmt", horizontal=False))
    SYM_TERM_H = reg.register_custom("aquariumcontrol", make_clean_terminal_elmt("din_term_h.elmt", horizontal=True))
    SYM_SOCKET = reg.register_custom("aquariumcontrol", make_socket_elmt())

    SYM_PSU = reg.register_custom(
        "aquariumcontrol",
        make_custom_block_elmt(
            name="meanwell_ndr_120_12.elmt",
            title="MEAN WELL NDR-120-12 (230VAC / 12VDC 10A)",
            width=190,
            height=130,
            header_lines=["MEAN WELL NDR-120-12", "230V AC -> 12V DC / 10A (120W)"],
            body_lines=[(18, 72, "DIN-Rail SMPS, Galvanic Isolation", 6), (18, 88, "DC OK LED | +V ADJ | OVP/OCP", 6)],
            terminals=[
                ("L",   -10, 50, "w", "L"),
                ("N",   -10, 80, "w", "N"),
                ("PE",  -10, 110, "w", "PE"),
                ("V+",  200, 60, "e", "+12V"),
                ("V-",  200, 100, "e", "0V (-V)"),
            ],
        ),
    )

    SYM_CONTROLLINO_PWR = reg.register_custom(
        "aquariumcontrol",
        make_custom_block_elmt(
            name="controllino_mega_pwr.elmt",
            title="CONTROLLINO MEGA (Power & USB)",
            width=210,
            height=110,
            header_lines=["CONTROLLINO MEGA (-A1)", "ATmega2560 DIN-Rail PLC"],
            body_lines=[(10, 64, "12V DC Supply & USB-B Host Link", 6), (10, 80, "16 Relays R0..R15 | 9600 baud", 6)],
            terminals=[
                ("Vin", -10, 50, "w", "+12V"),
                ("GND", -10, 90, "w", "0V"),
                ("USB", 220, 70, "e", "USB-B"),
            ],
        ),
    )

    SYM_CONTROLLINO_AC_RELAYS = reg.register_custom(
        "aquariumcontrol",
        make_custom_block_elmt(
            name="controllino_mega_ac_relays.elmt",
            title="CONTROLLINO MEGA (-A1) — R10..R14 (12V Coils) & R6..R7 (230V Direct)",
            width=1020,
            height=100,
            header_lines=[
                "CONTROLLINO MEGA (-A1) — Protection Relay Drivers R10..R14 [Default HIGH] & Direct 230V R6..R7 [Default LOW]"
            ],
            body_lines=[
                (30, 68, "12V DC Coil Drive Block (R10..R14 default HIGH -> Pumps ON on reset/watchdog)", 7),
                (700, 68, "230V AC Direct Block (R6..R7 default LOW)", 7),
            ],
            terminals=[
                ("COM_10_11",  60, -10, "n", "COM10/11"),
                ("COM_12_13", 320, -10, "n", "COM12/13"),
                ("COM_14_15", 580, -10, "n", "COM14/15"),
                ("COM_6_7",   1030, 60, "e", "COM6/7 (L1)"),
                ("R10",        90, 110, "s", "R10 [HI]"),
                ("R11",       220, 110, "s", "R11 [HI]"),
                ("R12",       350, 110, "s", "R12 [HI]"),
                ("R13",       480, 110, "s", "R13 [HI]"),
                ("R14",       610, 110, "s", "R14 [HI]"),
                ("R6",        780, 110, "s", "R6 [LO/1m]"),
                ("R7",        920, 110, "s", "R7 [LO]"),
            ],
        ),
    )

    SYM_CONTROLLINO_DC_RELAYS = reg.register_custom(
        "aquariumcontrol",
        make_custom_block_elmt(
            name="controllino_mega_dc_relays.elmt",
            title="CONTROLLINO MEGA (-A1) — 12V DC Relays R0..R5 (Default LOW)",
            width=1040,
            height=100,
            header_lines=[
                "CONTROLLINO MEGA (-A1) — Independent 12V DC Relay Outputs R0..R5 (Default LOW = Safe OFF; R4: 1-min FW Runtime Guard)"
            ],
            body_lines=[
                (30, 68, "Each R0..R5 provides an isolated dry NO contact supplied with +12V DC on input terminal (.1)", 7),
                (750, 68, "Spare relays: R8, R9, R15 (Default LOW)", 7),
            ],
            terminals=[
                ("R0_IN",   80, -10, "n", "R0.1"),
                ("R1_IN",  220, -10, "n", "R1.1"),
                ("R2_IN",  360, -10, "n", "R2.1"),
                ("R3_IN",  500, -10, "n", "R3.1"),
                ("R4_IN",  640, -10, "n", "R4.1"),
                ("R5_IN",  840, -10, "n", "R5.1"),
                ("R0_OUT",  80, 110, "s", "R0.2"),
                ("R1_OUT", 220, 110, "s", "R1.2"),
                ("R2_OUT", 360, 110, "s", "R2.2"),
                ("R3_OUT", 500, 110, "s", "R3.2"),
                ("R4_OUT", 640, 110, "s", "R4.2 [1m]"),
                ("R5_OUT", 840, 110, "s", "R5.2"),
            ],
        ),
    )

    SYM_RPI4B = reg.register_custom(
        "aquariumcontrol",
        make_custom_block_elmt(
            name="raspberry_pi_4b.elmt",
            title="Raspberry Pi 4B (-A3)",
            width=250,
            height=380,
            header_lines=["Raspberry Pi 4B (-A3)", "Main Control Unit (Linux / Rust)"],
            body_lines=[
                (10, 56, "40-Pin GPIO Header (J14)", 7),
                (10, 326, "OS: Raspberry Pi OS 64-bit", 6),
                (10, 342, "Watchdog: /dev/watchdog (1s)", 6),
                (10, 358, "Serial: /dev/ttyACM0 (9600bd)", 6),
            ],
            terminals=[
                ("USB",     -10, 290, "w", "USB-A"),
                ("P5V",     260,  70, "e", "Pins 2,4: +5V IN"),
                ("P3V3",    260, 100, "e", "Pins 1,17: +3.3V"),
                ("GND",     260, 130, "e", "Pins 6,9,14,20: GND"),
                ("GPIO2",   260, 160, "e", "Pin 3: GPIO2 (SDA)"),
                ("GPIO3",   260, 190, "e", "Pin 5: GPIO3 (SCL)"),
                ("GPIO4",   260, 220, "e", "Pin 7: GPIO4 (1-Wire)"),
                ("GPIO23",  260, 250, "e", "Pin 16: GPIO23 (Lvl)"),
                ("BTN_BUS", 260, 280, "e", "GPIO17/22/27 (PB1-3)"),
                ("GPIO18",  260, 310, "e", "Pin 12: GPIO18 (LED)"),
            ],
        ),
    )

    SYM_RPI_HAT = reg.register_custom(
        "aquariumcontrol",
        make_custom_block_elmt(
            name="raspi_interface_board_v1.elmt",
            title="Raspberry Pi Interface Board HAT Rev V1 (-A2)",
            width=360,
            height=500,
            header_lines=["RPi Interface Board HAT Rev V1 (-A2)", "4-Layer PCB | Buck 12V->5V 2.5A | ESD | Atlas OEM"],
            body_lines=[
                (14,  70, "Power: J1 12V->D4 TVS->Q1 IdealDiode->U7 Buck->5V", 6),
                (14,  84, "ESD: 3x TPD6F003 (U4-U6) + 3x 0603ESDA-09N", 6),
                (14, 382, "On-Board User I/O: SW1-SW3 (10k PU), D2 WS2812B", 6),
                (14, 396, "D2 supply via D1 (1N4148 ~4.4V) for 3.3V logic", 6),
                (14, 418, "Spare Headers (Unused w/ Controllino):", 6),
                (14, 432, "  J3: 16-pin (2x8) 11-ch Actuator Extension", 6),
                (14, 446, "  J2: SPI0 | J4: UART0 | J15: I2C Breakout", 6),
                (14, 470, "Atlas OEM I2C: J7 Temp(0x66), J5 pH(0x63), J6 Cond(0x64)", 6),
            ],
            terminals=[
                ("J1_12V",  110, -10, "n", "J1:12V"),
                ("J1_GND",  210, -10, "n", "J1:GND"),
                ("P5V",     -10, 110, "w", "+5V (2.5A)"),
                ("P3V3",    -10, 140, "w", "+3.3V (<=500mA)"),
                ("GND",     -10, 170, "w", "GND"),
                ("GPIO2",   -10, 200, "w", "I2C SDA (4.7k)"),
                ("GPIO3",   -10, 230, "w", "I2C SCL (4.7k)"),
                ("GPIO4",   -10, 260, "w", "1-Wire (4.7k R1)"),
                ("GPIO23",  -10, 290, "w", "LvlWat (4.7k R4)"),
                ("BTN_BUS", -10, 320, "w", "PB1-3 (10k PU)"),
                ("GPIO18",  -10, 350, "w", "WS2812B Din"),
                ("J11_SIG", 370, 100, "e", "J11:LvlWat"),
                ("J11_GND", 370, 130, "e", "J11:GND"),
                ("J12_3V3", 370, 180, "e", "J12:TAmb +3V3"),
                ("J12_DQ",  370, 200, "e", "J12:TAmb DQ"),
                ("J12_GND", 370, 220, "e", "J12:TAmb GND"),
                ("J13_3V3", 370, 270, "e", "J13:TWat +3V3"),
                ("J13_DQ",  370, 290, "e", "J13:TWat DQ"),
                ("J13_GND", 370, 310, "e", "J13:TWat GND"),
                ("J8_BNC",  370, 370, "e", "J8:TWat uBNC"),
                ("J9_BNC",  370, 420, "e", "J9:PhWat uBNC"),
                ("J10_BNC", 370, 470, "e", "J10:Cond uBNC"),
            ],
        ),
    )

    def make_ds18b20(el_name: str, subtitle: str) -> str:
        return reg.register_custom(
            "aquariumcontrol",
            make_custom_block_elmt(
                name=el_name,
                title=f"DS18B20 ({subtitle})",
                width=170,
                height=70,
                header_lines=[f"DS18B20 {subtitle}"],
                terminals=[
                    ("VDD", -10, 30, "w", "+3.3V"),
                    ("DQ",  -10, 50, "w", "DQ"),
                    ("GND", -10, 70, "w", "GND"),
                ],
            ),
        )

    def make_atlas(el_name: str, subtitle: str) -> str:
        return reg.register_custom(
            "aquariumcontrol",
            make_custom_block_elmt(
                name=el_name,
                title=f"Atlas Scientific {subtitle}",
                width=180,
                height=36,
                header_lines=[f"Atlas {subtitle}"],
                terminals=[("BNC", -10, 20, "w", "")],
            ),
        )

    SYM_DS18B20_AMB = make_ds18b20("ds18b20_amb.elmt", "Ambient (J12)")
    SYM_DS18B20_WAT = make_ds18b20("ds18b20_wat.elmt", "Water (J13)")
    SYM_ATLAS_RTD   = make_atlas("atlas_rtd.elmt",  "RTD Temp (0x66)")
    SYM_ATLAS_PH    = make_atlas("atlas_ph.elmt",   "pH Probe (0x63)")
    SYM_ATLAS_COND  = make_atlas("atlas_cond.elmt", "Cond Probe (0x64)")

    SYM_DC_FAN = reg.register_custom(
        "aquariumcontrol",
        make_custom_block_elmt(
            name="dc_axial_fan.elmt",
            title="12V DC Axial Ventilation Fan (Sunon 80mm, 1.8W)",
            width=120,
            height=70,
            header_lines=["12V DC Fan (1.8W)"],
            body_lines=[(10, 56, "Sunon 80x80x25 mm", 6)],
            terminals=[
                ("+", 30, -10, "n", "+12V"),
                ("-", 90, -10, "n", "0V"),
            ],
        ),
    )

    # =========================================================================
    # FOLIO 1: Power Supply & Distribution (230 V AC Mains -> 12 V DC PSU)
    # =========================================================================
    f1 = DiagramBuilder(1, "01 - Power Supply & Distribution (230V AC / 12V DC)", reg)

    f1.add_text(40, 22, "AQUARIUMCONTROL — CONTROL CABINET POWER INLET & DISTRIBUTION", size=12, bold=True)
    f1.add_text(40, 44, "230V AC 50Hz Mains Inlet (X0) -> All-Pole Main Switch (Q1) -> 16A B MCB (Q2) -> 12V DC 10A PSU (G1) & Folio Bus Exports", size=8, color="#444444")

    f1.add_box(40, 75, 630, 575, color="#8B4513", dashed=True)
    f1.add_text(52, 82, "230 V AC MAINS INLET & PROTECTION (Bottom-Left DIN Rail)", size=8, bold=True, color="#8B4513")
    f1.add_box(670, 75, 1250, 575, color="#CC0000", dashed=True)
    f1.add_text(682, 82, "12 V DC POWER GENERATION & INTERNAL FEEDS (Bottom-Right DIN Rail)", size=8, bold=True, color="#CC0000")

    # Mains source + X0 horizontal feed-through terminals (well spaced)
    f1.add_element("SRC", SYM_SRC_1P, 90, 180, label="230V AC", comment="50Hz 1P+N+PE")
    f1.add_element("X0_L",  SYM_TERM_H, 180, 160, label="X0:1 (L)",  prefix="X", label_offset=(-18, -16))
    f1.add_element("X0_N",  SYM_TERM_H, 180, 190, label="X0:2 (N)",  prefix="X", label_offset=(-18, -16))
    f1.add_element("X0_PE", SYM_TERM_H, 180, 220, label="X0:3 (PE)", prefix="X", label_offset=(-18, 6))

    f1.connect("SRC", "L",  "X0_L",  "IN", "AC_L_MAIN",  "L_IN")
    f1.connect("SRC", "N",  "X0_N",  "IN", "AC_N_MAIN",  "N_IN")
    f1.connect("SRC", "PE", "X0_PE", "IN", "AC_PE_MAIN", "PE_IN")

    # Main 2-pole load disconnector Q1 (Eaton IS-16/2)
    f1.add_element(
        "Q1", SYM_MAIN_SW, 310, 260,
        label="-Q1", comment="Eaton IS-16/2 (16A 2P)",
        manufacturer="Eaton", designation="IS-16/2 (276255)",
        description="2-pole manual all-pole mains load disconnector 240/415VAC 16A",
        prefix="Q", label_offset=(18, -18), comment_offset=(18, -4),
    )
    f1.connect("X0_L", "OUT", "Q1", "(-20,-20)", "AC_L_MAIN", "L 2.5mm²")
    f1.connect("X0_N", "OUT", "Q1", "(0,-20)",   "AC_N_MAIN", "N 2.5mm²")

    # Main Circuit Breaker Q2 (EFAPEL 55116 1BP 16A B 1P+N)
    f1.add_element(
        "Q2", SYM_MCB, 300, 390,
        label="-Q2", comment="EFAPEL 55116 1BP (16A B 1P+N)",
        manufacturer="EFAPEL", designation="55116 1BP",
        description="Main miniature circuit breaker 16A B-curve 1P+N 1MU",
        prefix="Q", label_offset=(24, -18), comment_offset=(24, -4),
    )
    f1.connect("Q1", "(-20,20)", "Q2", "IN.1", "AC_L_MAIN", "L1")
    f1.connect("Q1", "(0,20)",   "Q2", "IN.3", "AC_N_MAIN", "N1")

    # PE Busbar & Cabinet Earth symbol
    f1.add_element("PE_GND", SYM_PE, 180, 510, label="-PE", comment="Cabinet PE Bus")
    f1.add_element("TAP_PE_PSU", SYM_TAP_S, 490, 510)
    f1.connect("X0_PE", "OUT", "PE_GND", "PE", "AC_PE_MAIN", "PE 2.5mm²")
    f1.connect("X0_PE", "OUT", "TAP_PE_PSU", "W", "AC_PE", "PE")

    # 230V AC Taps to PSU & Folio 2 export
    f1.add_element("TAP_L_PSU", SYM_TAP_S, 490, 440)
    f1.add_element("TAP_N_PSU", SYM_TAP_S, 530, 470)
    f1.connect("Q2", "OUT.2", "TAP_L_PSU", "W", "AC_L", "L1_230V")
    f1.connect("Q2", "OUT.4", "TAP_N_PSU", "W", "AC_N", "N_230V")

    # MEAN WELL NDR-120-12 PSU (-G1)
    f1.add_element(
        "G1", SYM_PSU, 710, 200,
        label="-G1", comment="MEAN WELL NDR-120-12",
        manufacturer="MEAN WELL", designation="NDR-120-12",
        description="DIN-rail SMPS 230VAC -> 12VDC 10A 120W",
        prefix="G",
    )
    f1.connect("TAP_L_PSU",  "E", "G1", "L",  "AC_L",  "L1_PSU")
    f1.connect("TAP_N_PSU",  "E", "G1", "N",  "AC_N",  "N_PSU")
    f1.connect("TAP_PE_PSU", "E", "G1", "PE", "AC_PE", "PE_PSU")

    # 230V AC Outgoing Folio Arrows -> Folio 2
    go_l1_f2 = f1.add_element("GO_L1_F2", SYM_GOING, 600, 520, label="L1 -> F2")
    go_n_f2  = f1.add_element("GO_N_F2",  SYM_GOING, 600, 540, label="N -> F2")
    go_pe_f2 = f1.add_element("GO_PE_F2", SYM_GOING, 600, 560, label="PE -> F2")
    f1.connect("TAP_L_PSU",  "B", "GO_L1_F2", "1", "AC_L",  "L1_230V", show_text=False)
    f1.connect("TAP_N_PSU",  "B", "GO_N_F2",  "1", "AC_N",  "N_230V",  show_text=False)
    f1.connect("TAP_PE_PSU", "B", "GO_PE_F2", "1", "AC_PE", "PE",      show_text=False)

    # 12V DC Bus Taps & Outgoing Arrows -> Folios 2, 3, 4
    f1.add_element("TAP_12V_1", SYM_TAP_S, 1000, 260)
    f1.add_element("TAP_12V_2", SYM_TAP_S, 1080, 260)
    f1.add_element("TAP_0V_1",  SYM_TAP_S, 1030, 300)
    f1.add_element("TAP_0V_2",  SYM_TAP_S, 1110, 300)
    f1.connect("G1", "V+", "TAP_12V_1", "W", "DC_12V_BUS", "+12V_DC")
    f1.connect("TAP_12V_1", "E", "TAP_12V_2", "W", "DC_12V_BUS", "+12V_DC", show_text=False)
    f1.connect("G1", "V-", "TAP_0V_1",  "W", "DC_0V_BUS",  "0V_DC")
    f1.connect("TAP_0V_1",  "E", "TAP_0V_2",  "W", "DC_0V_BUS",  "0V_DC", show_text=False)

    go_12v_f2 = f1.add_element("GO_12V_F2", SYM_GOING, 1200, 260, label="+12V -> F2")
    go_0v_f2  = f1.add_element("GO_0V_F2",  SYM_GOING, 1200, 300, label="0V -> F2")
    go_12v_f3 = f1.add_element("GO_12V_F3", SYM_GOING, 1200, 360, label="+12V -> F3")
    go_0v_f3  = f1.add_element("GO_0V_F3",  SYM_GOING, 1200, 400, label="0V -> F3")
    go_12v_f4 = f1.add_element("GO_12V_F4", SYM_GOING, 1200, 460, label="+12V -> F4")
    go_0v_f4  = f1.add_element("GO_0V_F4",  SYM_GOING, 1200, 500, label="0V -> F4")

    f1.connect("TAP_12V_2", "E", "GO_12V_F2", "1", "DC_12V_BUS", "+12V", show_text=False)
    f1.connect("TAP_0V_2",  "E", "GO_0V_F2",  "1", "DC_0V_BUS",  "0V",   show_text=False)
    f1.connect("TAP_12V_2", "B", "GO_12V_F3", "1", "DC_12V_BUS", "+12V", show_text=False)
    f1.connect("TAP_0V_2",  "B", "GO_0V_F3",  "1", "DC_0V_BUS",  "0V",   show_text=False)
    f1.connect("TAP_12V_1", "B", "GO_12V_F4", "1", "DC_12V",     "+12V_CTRL", show_text=False)
    f1.connect("TAP_0V_1",  "B", "GO_0V_F4",  "1", "DC_0V",      "0V_CTRL",   show_text=False)

    # Wire Gauge, Color Convention & Assumptions Legend Box
    f1.add_box(40, 600, 1250, 880, color="#333333", dashed=False, width="1.0")
    f1.add_text(55, 610, "WIRE GAUGE, COLOR CONVENTION & KEY DESIGN NOTES (ASSUMED DEFAULTS — SEE DOCS/WIRING_DIAGRAM.RST)", size=9, bold=True)
    f1.add_text(
        55, 638,
        "230 V AC Mains Inlet (X0 -> Q1 -> Q2):         2.5 mm² H07V-K   |  L = Brown (BN),  N = Blue (BU),  PE = Green-Yellow (GNYE)\n"
        "230 V AC Branches (Q2 -> G1 / Relays / XS1-6): 1.5 mm² H07V-K   |  L = Brown (BN),  Switched L' = Black (BK),  N = Blue (BU),  PE = GNYE\n"
        "12 V DC Main Bus (G1 -> A1 / A2 / Commons):    1.5 mm² H07V-K   |  +12 V DC = Red (RD),  0 V DC / GND = Black (BK)\n"
        "12 V DC Actuators & K1-K5 Relay Coils:         0.75 mm² H05V-K  |  +12 V = Red (RD),  Switched +12 V = Orange (OG),  0 V = Black (BK)\n"
        "3.3 V Sensor / Signal Harnesses & Probes:      0.25-0.5 mm² JST |  1-Wire = Green (GN),  I2C = Violet (VT),  GPIO = Teal (TQ),  uBNC = RG-174 Coax\n\n"
        "Protection & Relay Policy:\n"
        "  • All 14 actuator fuses (F1-F14) are 5 x 20 mm 250 V AC Time-Lag (T) ESKA 522.7xx glass tube fuses in DIN-rail fuse holders.\n"
        "  • External protection relays K1-K5 (assumed Finder 48.52.7.012 / Phoenix PLC-RSC-12DC/21, 12 V DC coil w/ freewheeling diode, 16 A 250 V AC NO contact)\n"
        "    isolate inductive 230 V AC pump loads from CONTROLLINO MEGA internal relays and match R10-R14 default HIGH (pumps ON on reset/watchdog).\n"
        "  • DIN-rail terminal strips are segregated by voltage domain: X0 (230V inlet), X1:1-16 (12V DC & 3.3V level switch), X2:1-3 (230V Fish Feeder).",
        size=8, color="#222222",
    )

    # =========================================================================
    # FOLIO 2: 230 V AC Actuators, External Protection Relays (K1-K5) & Fuses (F1-F7)
    # =========================================================================
    f2 = DiagramBuilder(2, "02 - 230V AC Actuators, Protection Relays (K1-K5) & Fuses (F1-F7)", reg)

    f2.add_text(40, 20, "230 V AC ACTUATOR CIRCUITS — EXTERNAL PROTECTION RELAYS (K1-K5), DIRECT RELAYS (R6-R7) & FUSES (F1-F7)", size=11, bold=True)
    f2.add_text(40, 42, "K1-K5 coils driven by 12V DC via CONTROLLINO MEGA R10-R14 (default HIGH -> NO contacts 11-14 closed = Pumps ON). R6 (Feeder, 1-min FW guard) & R7 (Heater) default LOW.", size=8, color="#444444")

    # Incoming arrows from Folio 1 (label placed cleanly to the left of arrow)
    in_12v_f2 = f2.add_element("IN_12V_F2", SYM_COMING, 90, 100, label="+12V", label_offset=(-46, -10))
    in_0v_f2  = f2.add_element("IN_0V_F2",  SYM_COMING, 90, 420, label="0V",   label_offset=(-46, -10))
    in_l1_f2  = f2.add_element("IN_L1_F2",  SYM_COMING, 90, 470, label="L1",   label_offset=(-46, -10))
    in_n_f2   = f2.add_element("IN_N_F2",   SYM_COMING, 90, 690, label="N",    label_offset=(-46, -10))
    in_pe_f2  = f2.add_element("IN_PE_F2",  SYM_COMING, 90, 720, label="PE",   label_offset=(-46, -10))

    f1.add_link("GO_12V_F2", in_12v_f2); f2.add_link("IN_12V_F2", go_12v_f2)
    f1.add_link("GO_0V_F2",  in_0v_f2);  f2.add_link("IN_0V_F2",  go_0v_f2)
    f1.add_link("GO_L1_F2",  in_l1_f2);  f2.add_link("IN_L1_F2",  go_l1_f2)
    f1.add_link("GO_N_F2",   in_n_f2);   f2.add_link("IN_N_F2",   go_n_f2)
    f1.add_link("GO_PE_F2",  in_pe_f2);  f2.add_link("IN_PE_F2",  go_pe_f2)

    # CONTROLLINO MEGA (-A1) AC / Protection Coil Relay Section
    f2.add_element(
        "A1_AC", SYM_CONTROLLINO_AC_RELAYS, 140, 160,
        label="-A1", comment="CONTROLLINO MEGA",
        manufacturer="Beans & Bits GmbH", designation="CONTROLLINO MEGA",
        prefix="A",
    )

    # 12V DC feed into COM_10/11, COM_12/13, COM_14/15
    f2.add_element("T12_1", SYM_TAP_S, 200, 100)
    f2.add_element("T12_2", SYM_TAP_S, 460, 100)
    f2.add_element("T12_3", SYM_TAP_S, 720, 100)
    f2.connect("IN_12V_F2", "1", "T12_1", "W", "DC_12V", "+12V_COIL")
    f2.connect("T12_1", "E", "T12_2", "W", "DC_12V", "", show_text=False)
    f2.connect("T12_2", "E", "T12_3", "W", "DC_12V", "", show_text=False)
    f2.connect("T12_1", "B", "A1_AC", "COM_10_11", "DC_12V", "", show_text=False)
    f2.connect("T12_2", "B", "A1_AC", "COM_12_13", "DC_12V", "", show_text=False)
    f2.connect("T12_3", "B", "A1_AC", "COM_14_15", "DC_12V", "", show_text=False)

    pump_channels = [
        (1, 230, "R10", "-K1", "-F1", "-XS1", "Protein Skimmer"),
        (2, 360, "R11", "-K2", "-F2", "-XS2", "Main Pump #1"),
        (3, 490, "R12", "-K3", "-F3", "-XS3", "Main Pump #2"),
        (4, 620, "R13", "-K4", "-F4", "-XS4", "Aux Pump #1"),
        (5, 750, "R14", "-K5", "-F5", "-XS5", "Aux Pump #2"),
    ]

    prev_0v_tap = ("IN_0V_F2", "1")
    prev_l1_tap = ("IN_L1_F2", "1")
    prev_n_tap  = ("IN_N_F2",  "1")
    prev_pe_tap = ("IN_PE_F2", "1")

    for idx, xcol, rpin, klbl, flbl, xslbl, lname in pump_channels:
        kuuid = f2.add_element(
            f"K{idx}_COIL", SYM_COIL, xcol, 340,
            label=klbl, comment="12VDC 16A NO",
            manufacturer="Finder / Phoenix Contact (Assumed)",
            designation="48.52.7.012 / PLC-RSC-12DC/21",
            description=f"External transient-overvoltage protection relay for {lname} (12V DC coil + freewheeling diode)",
            prefix="K",
        )
        f2.connect("A1_AC", rpin, f"K{idx}_COIL", "A1", "DC_12V_SW", f"K{idx}_A1")

        t0v = f"T0V_{idx}"
        f2.add_element(t0v, SYM_TAP_N, xcol, 420)
        f2.connect(prev_0v_tap[0], prev_0v_tap[1], t0v, "W", "DC_0V", "0V" if idx == 1 else "", show_text=(idx == 1))
        f2.connect(f"K{idx}_COIL", "A2", t0v, "B", "DC_0V", "", show_text=False)
        prev_0v_tap = (t0v, "E")

        tl1 = f"TL1_{idx}"
        f2.add_element(tl1, SYM_TAP_S, xcol, 470)
        f2.connect(prev_l1_tap[0], prev_l1_tap[1], tl1, "W", "AC_L", "L1" if idx == 1 else "", show_text=(idx == 1))
        prev_l1_tap = (tl1, "E")

        ct_uuid = f2.add_element(
            f"K{idx}_NO", SYM_NO_CONTACT, xcol, 530,
            label=klbl, comment="11-14 NO", prefix="K",
        )
        f2.add_link(f"K{idx}_COIL", ct_uuid)
        f2.add_link(f"K{idx}_NO", kuuid)
        f2.connect(tl1, "B", f"K{idx}_NO", "#0", "AC_L", "", show_text=False)

        f2.add_element(
            f"F{idx}", SYM_FUSE, xcol, 620,
            label=flbl, comment="630mA T",
            manufacturer="ESKA", designation="522.715 (Conrad 524333)",
            description=f"5x20mm 250V 630mA Time-Lag glass tube fuse for {lname}",
            prefix="F", label_offset=(-44, -17), comment_offset=(-48, -1),
        )
        f2.connect(f"K{idx}_NO", "#1", f"F{idx}", "1", "AC_L_SW", f"L_K{idx}")

        sx = xcol + 20
        f2.add_element(
            f"XS{idx}", SYM_SOCKET, sx, 780,
            label=xslbl, comment=lname,
            manufacturer="Reltech", designation="HYDES1D (Pollin 553772)",
            description=f"230V AC 16A DIN-rail power socket with status LED for {lname}",
            prefix="XS",
        )
        f2.connect(f"F{idx}", "2", f"XS{idx}", "L1", "AC_L_SW", f"L_F{idx}")

        tpe = f"TPE_{idx}"
        tn  = f"TN_{idx}"
        f2.add_element(tpe, SYM_TAP_S, sx,      720)
        f2.add_element(tn,  SYM_TAP_S, sx + 20, 690)
        f2.connect(prev_pe_tap[0], prev_pe_tap[1], tpe, "W", "AC_PE", "PE" if idx == 1 else "", show_text=(idx == 1))
        f2.connect(prev_n_tap[0],  prev_n_tap[1],  tn,  "W", "AC_N",  "N" if idx == 1 else "",  show_text=(idx == 1))
        f2.connect(tpe, "B", f"XS{idx}", "PE", "AC_PE", "", show_text=False)
        f2.connect(tn,  "B", f"XS{idx}", "N",  "AC_N",  "", show_text=False)
        prev_pe_tap = (tpe, "E")
        prev_n_tap  = (tn,  "E")

    # Direct 230V AC Feed routed cleanly outside the right edge of A1_AC into COM_6_7 (x=1170, y=220)
    f2.add_element("TL1_C67", SYM_TAP_N, 1200, 470)
    f2.connect(prev_l1_tap[0], prev_l1_tap[1], "TL1_C67", "W", "AC_L", "L1_R67")
    f2.connect("TL1_C67", "B", "A1_AC", "COM_6_7", "AC_L", "L1_COM6/7")

    # Channel 6: R6 (x=920) -> F6 (630mA T) -> DIN Terminals X2:1..3 -> Fish Feeder Motor (-M8)
    f2.add_element(
        "F6", SYM_FUSE, 920, 620,
        label="-F6", comment="630mA T",
        manufacturer="ESKA", designation="522.715 (Conrad 524333)",
        description="5x20mm 250V 630mA Time-Lag glass tube fuse for Fish Feeder",
        prefix="F", label_offset=(-44, -17), comment_offset=(-48, -1),
    )
    f2.connect("A1_AC", "R6", "F6", "1", "AC_L_SW", "L_R6")

    f2.add_element("X2_1", SYM_TERM_V, 920, 760, label="X2:1", prefix="X")
    f2.add_element("X2_2", SYM_TERM_V, 960, 760, label="X2:2", prefix="X")
    f2.add_element("X2_3", SYM_TERM_V, 1000, 760, label="X2:3", prefix="X")
    f2.connect("F6", "2", "X2_1", "IN", "AC_L_SW", "L_FEED")

    f2.add_element("TN_6",  SYM_TAP_S, 960,  690)
    f2.add_element("TPE_6", SYM_TAP_S, 1000, 720)
    f2.connect(prev_n_tap[0],  prev_n_tap[1],  "TN_6",  "W", "AC_N",  "", show_text=False)
    f2.connect(prev_pe_tap[0], prev_pe_tap[1], "TPE_6", "W", "AC_PE", "", show_text=False)
    f2.connect("TN_6",  "B", "X2_2", "IN", "AC_N",  "", show_text=False)
    f2.connect("TPE_6", "B", "X2_3", "IN", "AC_PE", "", show_text=False)
    prev_n_tap  = ("TN_6",  "E")
    prev_pe_tap = ("TPE_6", "E")

    f2.add_element("M8_FEED", SYM_AC_MOTOR, 940, 855, label="-M8", comment="Fish Feeder (230V AC)", prefix="M")
    f2.add_text(900, 892, "Fish Feeder (230V AC)", size=7, color="#333333")
    f2.connect("X2_1", "OUT", "M8_FEED", "(-5,-20)", "AC_L_SW", "", show_text=False)
    f2.connect("X2_2", "OUT", "M8_FEED", "(5,-20)",  "AC_N",    "", show_text=False)

    # Channel 7: R7 (x=1060) -> F7 (2A T) -> Socket XS6 (Aquarium Heater)
    f2.add_element(
        "F7", SYM_FUSE, 1060, 620,
        label="-F7", comment="2A T",
        manufacturer="ESKA", designation="522.720 (Conrad 523987)",
        description="5x20mm 250V 2A Time-Lag glass tube fuse for Aquarium Heater",
        prefix="F", label_offset=(-44, -17), comment_offset=(-44, -1),
    )
    f2.connect("A1_AC", "R7", "F7", "1", "AC_L_SW", "L_R7")

    f2.add_element(
        "XS6", SYM_SOCKET, 1080, 780,
        label="-XS6", comment="Aquarium Heater (200W)",
        manufacturer="Reltech", designation="HYDES1D (Pollin 553772)",
        description="230V AC 16A DIN-rail power socket with status LED for Aquarium Heater",
        prefix="XS",
    )
    f2.connect("F7", "2", "XS6", "L1", "AC_L_SW", "L_HTR")

    f2.add_element("TPE_7", SYM_TAP_S, 1080, 720)
    f2.add_element("TN_7",  SYM_TAP_S, 1100, 690)
    f2.connect(prev_pe_tap[0], prev_pe_tap[1], "TPE_7", "W", "AC_PE", "", show_text=False)
    f2.connect(prev_n_tap[0],  prev_n_tap[1],  "TN_7",  "W", "AC_N",  "", show_text=False)
    f2.connect("TPE_7", "B", "XS6", "PE", "AC_PE", "", show_text=False)
    f2.connect("TN_7",  "B", "XS6", "N",  "AC_N",  "", show_text=False)

    f2.add_box(885, 740, 1035, 920, color="#8B4513", dashed=True)
    f2.add_text(892, 905, "X2: 230V Feeder Strip", size=7, bold=True, color="#8B4513")

    # =========================================================================
    # FOLIO 3: 12 V DC Actuators, Fuses (F8-F14) & DIN Rail Terminals (X1:1-14)
    # =========================================================================
    f3 = DiagramBuilder(3, "03 - 12V DC Actuators, Fuses (F8-F14) & DIN Terminals (X1:1-14)", reg)

    f3.add_text(40, 20, "12 V DC ACTUATOR CIRCUITS — BALLING PERISTALTIC PUMPS, REFILL PUMP & VENTILATION FANS", size=11, bold=True)
    f3.add_text(40, 42, "CONTROLLINO MEGA R0-R5 (all default LOW = Safe OFF). R5 drives Ventilation Fans #1 & #2 via separate 200 mA fuses F13 & F14. All external 12V DC loads terminate on X1:1-14.", size=8, color="#444444")

    in_12v_f3 = f3.add_element("IN_12V_F3", SYM_COMING, 90, 100, label="+12V", label_offset=(-46, -10))
    in_0v_f3  = f3.add_element("IN_0V_F3",  SYM_COMING, 90, 560, label="0V",   label_offset=(-46, -10))
    f1.add_link("GO_12V_F3", in_12v_f3); f3.add_link("IN_12V_F3", go_12v_f3)
    f1.add_link("GO_0V_F3",  in_0v_f3);  f3.add_link("IN_0V_F3",  go_0v_f3)

    f3.add_element(
        "A1_DC", SYM_CONTROLLINO_DC_RELAYS, 140, 160,
        label="-A1", comment="CONTROLLINO MEGA (12V DC Bank)",
        manufacturer="Beans & Bits GmbH", designation="CONTROLLINO MEGA",
        prefix="A",
    )

    dc_in_pins = [
        ("R0_IN", 220), ("R1_IN", 360), ("R2_IN", 500),
        ("R3_IN", 640), ("R4_IN", 780), ("R5_IN", 980),
    ]
    prev_12_dc = ("IN_12V_F3", "1")
    for idx, (pin, tx) in enumerate(dc_in_pins):
        tnode = f"T12DC_{idx}"
        f3.add_element(tnode, SYM_TAP_S, tx, 100)
        f3.connect(prev_12_dc[0], prev_12_dc[1], tnode, "W", "DC_12V_BUS", "+12V_DC" if idx == 0 else "", show_text=(idx == 0))
        f3.connect(tnode, "B", "A1_DC", pin, "DC_12V", "", show_text=False)
        prev_12_dc = (tnode, "E")

    dc_pumps = [
        (0, 220, "R0_OUT", "-F8",  "630mA T", "522.715 (Conrad 524333)", "X1:1", "X1:2",  "-M1", "Balling Pump #1\n(KH, 12V 300mA)"),
        (1, 360, "R1_OUT", "-F9",  "630mA T", "522.715 (Conrad 524333)", "X1:3", "X1:4",  "-M2", "Balling Pump #2\n(Mg, 12V 300mA)"),
        (2, 500, "R2_OUT", "-F10", "630mA T", "522.715 (Conrad 524333)", "X1:5", "X1:6",  "-M3", "Balling Pump #3\n(Ca, 12V 300mA)"),
        (3, 640, "R3_OUT", "-F11", "630mA T", "522.715 (Conrad 524333)", "X1:7", "X1:8",  "-M4", "Balling Pump #4\n(Spare, 12V 300mA)"),
        (4, 780, "R4_OUT", "-F12", "2A T",    "522.720 (Conrad 523987)", "X1:9", "X1:10", "-M5", "Refill Pump\n(Tunze 5000.020)"),
    ]

    prev_0v_dc = ("IN_0V_F3", "1")
    for idx, xcol, rpin, flbl, frate, fpart, tpos, tneg, mlbl, mdesc in dc_pumps:
        f3.add_element(
            f"F_DC_{idx}", SYM_FUSE, xcol, 420,
            label=flbl, comment=frate,
            manufacturer="ESKA", designation=fpart,
            description=f"5x20mm 250V {frate} glass tube fuse for {mdesc.splitlines()[0]}",
            prefix="F", label_offset=(-44, -17), comment_offset=(-48, -1),
        )
        f3.connect("A1_DC", rpin, f"F_DC_{idx}", "1", "DC_12V_SW", f"12V_R{idx}")

        f3.add_element(f"X1_P_{idx}", SYM_TERM_V, xcol,      620, label=tpos, prefix="X")
        f3.add_element(f"X1_N_{idx}", SYM_TERM_V, xcol + 50, 620, label=tneg, prefix="X")
        f3.connect(f"F_DC_{idx}", "2", f"X1_P_{idx}", "IN", "DC_12V_SW", "", show_text=False)

        t0 = f"T0VDC_{idx}"
        f3.add_element(t0, SYM_TAP_S, xcol + 50, 560)
        f3.connect(prev_0v_dc[0], prev_0v_dc[1], t0, "W", "DC_0V_BUS", "0V_DC" if idx == 0 else "", show_text=(idx == 0))
        f3.connect(t0, "B", f"X1_N_{idx}", "IN", "DC_0V", "", show_text=False)
        prev_0v_dc = (t0, "E")

        f3.add_element(
            f"M_DC_{idx}", SYM_DC_MOTOR, xcol + 20, 730,
            label=mlbl, comment=mdesc.splitlines()[0],
            prefix="M", label_offset=(-40, 22),
        )
        f3.add_text(xcol - 18, 780, mdesc, size=7, color="#333333")
        f3.connect(f"X1_P_{idx}", "OUT", f"M_DC_{idx}", "#0", "DC_12V_SW", "", show_text=False)
        f3.connect(f"X1_N_{idx}", "OUT", f"M_DC_{idx}", "#1", "DC_0V",     "", show_text=False)

    # Shared Ventilation Relay R5 (x=980) splitting to F13 (x=950) and F14 (x=1110)
    f3.add_element("TAP_R5_SPLIT", SYM_TAP_N, 980, 340)
    f3.connect("A1_DC", "R5_OUT", "TAP_R5_SPLIT", "B", "DC_12V_SW", "12V_R5_FAN")

    fans = [
        (1, 950,  "W", "-F13", "X1:11", "X1:12", "-M6", "Ventilation Fan #1"),
        (2, 1110, "E", "-F14", "X1:13", "X1:14", "-M7", "Ventilation Fan #2"),
    ]
    for fidx, fx, split_term, flbl, tpos, tneg, mlbl, fname in fans:
        f3.add_element(
            f"F_FAN_{fidx}", SYM_FUSE, fx, 420,
            label=flbl, comment="200mA T",
            manufacturer="ESKA", designation="522.710 (Conrad 524271)",
            description=f"5x20mm 250V 200mA Time-Lag glass tube fuse for {fname}",
            prefix="F", label_offset=(-44, -17), comment_offset=(-48, -1),
        )
        f3.connect("TAP_R5_SPLIT", split_term, f"F_FAN_{fidx}", "1", "DC_12V_SW", "", show_text=False)

        f3.add_element(f"X1_FP_{fidx}", SYM_TERM_V, fx,      620, label=tpos, prefix="X")
        f3.add_element(f"X1_FN_{fidx}", SYM_TERM_V, fx + 60, 620, label=tneg, prefix="X")
        f3.connect(f"F_FAN_{fidx}", "2", f"X1_FP_{fidx}", "IN", "DC_12V_SW", "", show_text=False)

        t0f = f"T0VFAN_{fidx}"
        f3.add_element(t0f, SYM_TAP_S, fx + 60, 560)
        f3.connect(prev_0v_dc[0], prev_0v_dc[1], t0f, "W", "DC_0V_BUS", "", show_text=False)
        f3.connect(t0f, "B", f"X1_FN_{fidx}", "IN", "DC_0V", "", show_text=False)
        prev_0v_dc = (t0f, "E")

        f3.add_element(
            f"M_FAN_{fidx}", SYM_DC_FAN, fx - 30, 710,
            label=mlbl, comment=fname,
            manufacturer="Sunon", designation="80x80x25mm 12V DC 1.8W",
            prefix="M",
        )
        f3.add_text(fx - 26, 788, fname, size=7, color="#333333")
        f3.connect(f"X1_FP_{fidx}", "OUT", f"M_FAN_{fidx}", "+", "DC_12V_SW", "", show_text=False)
        f3.connect(f"X1_FN_{fidx}", "OUT", f"M_FAN_{fidx}", "-", "DC_0V",     "", show_text=False)

    f3.add_box(160, 665, 1230, 865, color="#0055AA", dashed=True)
    f3.add_text(170, 842, "EXTERNAL 12 V DC ACTUATORS (Routed via bottom cabinet cable entries from DIN rail terminal strip X1:1-14)", size=8, bold=True, color="#0055AA")

    # =========================================================================
    # FOLIO 4: Control Electronics, Raspberry Pi HAT Rev V1 Pinout & Sensors
    # =========================================================================
    f4 = DiagramBuilder(4, "04 - Control Electronics, Raspberry Pi HAT Pinout & Sensors", reg)

    f4.add_text(40, 20, "CONTROL ELECTRONICS — RASPBERRY PI 4B (-A3), INTERFACE BOARD HAT REV V1 (-A2), CONTROLLINO USB (-A1) & SENSORS", size=11, bold=True)
    f4.add_text(40, 42, "12V DC -> HAT J1 Buck (5V 2.5A to RPi Pins 2,4). USB-A -> CONTROLLINO MEGA (/dev/ttyACM0 9600bd). Tank Level (X1:15-16 -> J11 -> GPIO23), DS18B20 (GPIO4), Atlas OEM I2C (GPIO2/3).", size=8, color="#444444")

    # Incoming 12V DC power from Folio 1 (left margin bus routed cleanly OUTSIDE -A3!)
    in_12v_f4 = f4.add_element("IN_12V_F4", SYM_COMING, 70, 100, label="+12V", label_offset=(-46, -10))
    in_0v_f4  = f4.add_element("IN_0V_F4",  SYM_COMING, 70, 130, label="0V",   label_offset=(-46, -10))
    f1.add_link("GO_12V_F4", in_12v_f4); f4.add_link("IN_12V_F4", go_12v_f4)
    f1.add_link("GO_0V_F4",  in_0v_f4);  f4.add_link("IN_0V_F4",  go_0v_f4)

    f4.add_element("T12_A1", SYM_TAP_S, 110, 100)
    f4.add_element("T0V_A1", SYM_TAP_S, 140, 130)
    f4.connect("IN_12V_F4", "1", "T12_A1", "W", "DC_12V", "+12V_CTRL")
    f4.connect("IN_0V_F4",  "1", "T0V_A1", "W", "DC_0V",  "0V_CTRL")

    # CONTROLLINO MEGA Power & USB block (-A1) at bottom-left
    f4.add_element(
        "A1_PWR", SYM_CONTROLLINO_PWR, 190, 620,
        label="-A1", comment="CONTROLLINO MEGA (Power & USB)",
        manufacturer="Beans & Bits GmbH", designation="CONTROLLINO MEGA",
        prefix="A",
    )
    f4.connect("T12_A1", "B", "A1_PWR", "Vin", "DC_12V", "+12V_PLC")
    f4.connect("T0V_A1", "B", "A1_PWR", "GND", "DC_0V",  "0V_PLC")

    # Raspberry Pi 4B (-A3) shifted right to x=200 so 12V wires run cleanly in x=110..140 margin!
    f4.add_element(
        "A3_RPI", SYM_RPI4B, 200, 200,
        label="-A3", comment="Raspberry Pi 4B",
        manufacturer="Raspberry Pi Ltd", designation="Raspberry Pi 4 Model B",
        prefix="A",
    )
    f4.connect("A3_RPI", "USB", "A1_PWR", "USB", "SIG_USB", "USB /dev/ttyACM0 (9600bd)")

    # Raspberry Pi Interface Board HAT Rev V1 (-A2)
    f4.add_element(
        "A2_HAT", SYM_RPI_HAT, 570, 160,
        label="-A2", comment="Interface Board HAT Rev V1",
        manufacturer="Custom 4-Layer PCB", designation="AC_MainBoard Rev V1",
        prefix="A",
    )
    f4.connect("T12_A1", "E", "A2_HAT", "J1_12V", "DC_12V", "+12V_HAT")
    f4.connect("T0V_A1", "E", "A2_HAT", "J1_GND", "DC_0V",  "0V_HAT")

    for pin, st, lbl in [
        ("P5V",     "DC_5V",    "+5V (2.5A)"),
        ("P3V3",    "DC_3V3",   "+3.3V"),
        ("GND",     "DC_0V",    "GND"),
        ("GPIO2",   "SIG_I2C",  "I2C_SDA"),
        ("GPIO3",   "SIG_I2C",  "I2C_SCL"),
        ("GPIO4",   "SIG_1W",   "1-WIRE"),
        ("GPIO23",  "SIG_GPIO", "LVL_WAT"),
        ("BTN_BUS", "SIG_GPIO", "PB1-3"),
        ("GPIO18",  "SIG_GPIO", "WS2812B"),
    ]:
        f4.connect("A3_RPI", pin, "A2_HAT", pin, st, lbl)

    # Sump Tank Level Float Switch (-B1) via horizontal DIN Rail Terminals X1:15 & X1:16
    f4.add_element("X1_15", SYM_TERM_H, 1000, 260, label="X1:15", prefix="X", label_offset=(-12, -16))
    f4.add_element("X1_16", SYM_TERM_H, 1000, 290, label="X1:16", prefix="X", label_offset=(-12, 6))
    f4.connect("A2_HAT", "J11_SIG", "X1_15", "IN", "SIG_GPIO", "LVL_IN")
    f4.connect("A2_HAT", "J11_GND", "X1_16", "IN", "DC_0V",    "GND")

    f4.add_element(
        "B1_LVL", SYM_LEVEL_SW, 1130, 275,
        label="-B1", comment="Sump Float Switch",
        description="Marine-safe vertical dry-contact float switch (GPIO23 via J11)",
        prefix="B", label_offset=(16, -20),
    )
    f4.add_text(1145, 275, "Sump Float\nSwitch", size=7, color="#333333")
    f4.connect("X1_15", "OUT", "B1_LVL", "#1", "SIG_GPIO", "", show_text=False)
    f4.connect("X1_16", "OUT", "B1_LVL", "#0", "DC_0V",    "", show_text=False)

    # DS18B20 1-Wire Probes (-B2 Ambient, -B3 Water)
    f4.add_element("B2_TAMB", SYM_DS18B20_AMB, 1060, 320, label="-B2", prefix="B")
    f4.connect("A2_HAT", "J12_3V3", "B2_TAMB", "VDD", "DC_3V3", "+3.3V", show_text=False)
    f4.connect("A2_HAT", "J12_DQ",  "B2_TAMB", "DQ",  "SIG_1W", "1W_AMB")
    f4.connect("A2_HAT", "J12_GND", "B2_TAMB", "GND", "DC_0V",  "GND",   show_text=False)

    f4.add_element("B3_TWAT", SYM_DS18B20_WAT, 1060, 415, label="-B3", prefix="B")
    f4.connect("A2_HAT", "J13_3V3", "B3_TWAT", "VDD", "DC_3V3", "+3.3V", show_text=False)
    f4.connect("A2_HAT", "J13_DQ",  "B3_TWAT", "DQ",  "SIG_1W", "1W_WAT")
    f4.connect("A2_HAT", "J13_GND", "B3_TWAT", "GND", "DC_0V",  "GND",   show_text=False)

    # Atlas Scientific Micro-BNC Water Quality Probes (-B4 RTD Temp, -B5 pH, -B6 Conductivity)
    f4.add_element("B4_RTD",  SYM_ATLAS_RTD,  1060, 510, label="-B4", prefix="B")
    f4.add_element("B5_PH",   SYM_ATLAS_PH,   1060, 565, label="-B5", prefix="B")
    f4.add_element("B6_COND", SYM_ATLAS_COND, 1060, 620, label="-B6", prefix="B")
    f4.connect("A2_HAT", "J8_BNC",  "B4_RTD",  "BNC", "SIG_COAX", "Coax uBNC (TWat)")
    f4.connect("A2_HAT", "J9_BNC",  "B5_PH",   "BNC", "SIG_COAX", "Coax uBNC (PhWat)")
    f4.connect("A2_HAT", "J10_BNC", "B6_COND", "BNC", "SIG_COAX", "Coax uBNC (Cond)")

    f4.add_box(1040, 225, 1265, 690, color="#1E8449", dashed=True)
    f4.add_text(1048, 670, "EXTERNAL AQUARIUM / SUMP SENSORS", size=7, bold=True, color="#1E8449")

    f4.add_box(40, 760, 1265, 895, color="#6A1B9A", dashed=False, width="0.8")
    f4.add_text(52, 768, "SOFTWARE / HARDWARE PINOUT RECONCILIATION NOTES (SEE DOCS/WIRING_DIAGRAM.RST FOR FULL ASSUMPTIONS TABLE)", size=8, bold=True, color="#6A1B9A")
    f4.add_text(
        52, 792,
        "1. Tank Level Switch GPIO: Rev V1 HAT routes J11 (LvlWat) to BCM GPIO 23 (Pin 16) with 4.7 kOhm pull-up R4 + U5 ESD; aquarium_control.toml default currently lists tank_level_switch = 20 (Pin 38).\n"
        "2. WS2812B Status LED: Rev V1 HAT drives D2 via BCM GPIO 18 (Pin 12, PWM) with D1 diode-dropped ~4.4V; aquarium_control.toml [ws2812b] references /dev/spidev0.0 (GPIO 10).\n"
        "3. Controllino Relay IDs: Schematic aligns with AquariumControllino.ino safe defaults (R0-R9, R15 = LOW; R10-R14 = HIGH; 1-min runtime guard on R4 Refill & R6 Feeder).\n"
        "   Reconcile [controllino_relay] IDs in aquarium_control.toml (currently skimmer=3..7, feeder=8, vent=10, refill=11, peristaltic=12..15) before commissioning.",
        size=8, color="#222222",
    )

    # =========================================================================
    # ASSEMBLE COMPLETE QELECTROTECH 0.200.1 PROJECT XML
    # =========================================================================
    proj = ET.Element(
        "project",
        {
            "title": "AquariumControl — Control Cabinet Wiring Diagram",
            "uuid": uid("project:aquarium_control_cabinet"),
            "version": "0.200.1",
        },
    )
    ET.SubElement(proj, "properties")
    ET.SubElement(proj, "usage", {"enabled": "true", "time_spent": "0"})
    ET.SubElement(proj, "symbol_texts", {"upright": "true"})

    nd = ET.SubElement(proj, "newdiagrams")
    ET.SubElement(nd, "border", {"cols": "22", "colsize": "60", "displaycols": "true", "displayrows": "true", "rows": "12", "rowsize": "80"})
    ET.SubElement(nd, "inset", {
        "author": "Uwe Martin", "auto_page_num": "", "date": "20270102", "displayAt": "bottom",
        "filename": "aquarium_control_cabinet.qet", "folio": "%id/%total", "indexrev": "1.0",
        "locmach": "Control Cabinet", "plant": "AquariumControl", "title": "", "version": "1.0",
    })
    ET.SubElement(nd, "conductors", {
        "bicolor": "false", "bus": "", "cable": "", "color2": "#000000", "condsize": "1",
        "conductor_color": "", "conductor_section": "", "dash-size": "2", "displaytext": "1",
        "formula": "", "function": "", "horizontal-alignment": "AlignBottom", "horizrotatetext": "0",
        "num": "_", "numsize": "7", "onetextperfolio": "0", "tension_protocol": "",
        "text_color": "#000000", "type": "multi", "vertical-alignment": "AlignRight", "vertirotatetext": "270",
    })
    ET.SubElement(nd, "report", {"label": "%f-%l%c"})
    xrefs = ET.SubElement(nd, "xrefs")
    for xtype in ("cable", "coil", "commutator", "plc", "protection"):
        ET.SubElement(xrefs, "xref", {
            "delayprefix": "", "displayhas": "cross", "master_label": "%f-%l%c", "offset": "0",
            "powerprefix": "", "showallconfiguredslaves": "false", "showpowerctc": "true",
            "showterminalname": "true", "slave_label": "(%f-%l%c)", "slave_offset": "0",
            "snapto": "label", "stackoverlapping": "true", "switchprefix": "", "type": xtype,
            "xrefpos": "AlignBottom",
        })
    ET.SubElement(nd, "conductors_autonums", {"auto_break_conductors": "false", "current_autonum": "", "freeze_new_conductors": "false"})
    ET.SubElement(nd, "folio_autonums")
    ET.SubElement(nd, "element_autonums", {"current_autonum": "", "freeze_new_elements": "false"})
    ET.SubElement(nd, "guides")

    for folio in (f1, f2, f3, f4):
        proj.append(folio.to_xml())

    proj.append(reg.build_collection())
    return ET.ElementTree(proj)


def main() -> int:
    tree = build_project()
    ET.indent(tree, space="    ")
    OUTPUT_QET.parent.mkdir(parents=True, exist_ok=True)
    tree.write(OUTPUT_QET, encoding="utf-8", xml_declaration=False)
    print(f"[generate_qet] Wrote {OUTPUT_QET} ({OUTPUT_QET.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
