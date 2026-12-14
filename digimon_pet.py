#!/usr/bin/env python3
"""Advance the Digimon V-Pet state stored in digimon.svg."""

from pathlib import Path
import base64
import xml.etree.ElementTree as ET

SVG_PATH = Path(__file__).with_name("digimon.svg")
SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)
STAGES = ["Botamon", "Koromon", "Agumon", "Greymon", "SkullGreymon"]
SKULLGREYMON_IMAGE = Path(__file__).with_name("SkullGreymon_B_vg.webp")
COLORS = {
    "Botamon": "#f4a261",
    "Koromon": "#f28482",
    "Agumon": "#e76f51",
    "Greymon": "#e66f32",
    "SkullGreymon": "#d8d8d6",
}


def svg_tag(tag: str) -> str:
    return f"{{{SVG_NS}}}{tag}"


def required_int(root: ET.Element, key: str) -> int:
    value = root.get(f"data-{key}")
    if value is None:
        raise ValueError(f"digimon.svg is missing data-{key}")
    try:
        return int(value)
    except ValueError as error:
        raise ValueError(f"data-{key} must be an integer") from error


def text_element(root: ET.Element, element_id: str) -> ET.Element:
    for element in root.iter():
        if element.get("id") == element_id:
            return element
    raise ValueError(f"digimon.svg is missing text element {element_id}")


def add(parent: ET.Element, tag: str, **attributes: str) -> ET.Element:
    return ET.SubElement(parent, svg_tag(tag), attributes)


def draw_digimon(root: ET.Element, stage: str) -> None:
    portrait = next((node for node in root.iter(svg_tag("g")) if node.get("id") == "digimon"), None)
    if portrait is None:
        raise ValueError("digimon.svg is missing the digimon drawing group")
    stage_name = text_element(root, "stage-name")
    root.remove(stage_name)
    portrait.clear()
    portrait.set("id", "digimon")
    transform = (
        "translate(0 0)"
        if stage == "SkullGreymon"
        else "translate(120 140) scale(.9)"
    )
    drawing = add(portrait, "g", transform=transform)
    color = COLORS[stage]
    add(
        portrait,
        "animateTransform",
        attributeName="transform",
        type="translate",
        values="0 0;0 -4;0 0",
        dur="1.8s",
        repeatCount="indefinite",
    )

    if stage == "SkullGreymon":
        image_data = base64.b64encode(SKULLGREYMON_IMAGE.read_bytes()).decode("ascii")
        defs = next((node for node in root.iter(svg_tag("defs"))), None)
        if defs is not None:
            existing_clip = next(
                (node for node in defs.iter(svg_tag("clipPath")) if node.get("id") == "pet-screen"),
                None,
            )
            if existing_clip is None:
                clip = add(defs, "clipPath", id="pet-screen")
                add(clip, "rect", x="162", y="201", width="316", height="238", rx="6")
        add(
            drawing,
            "image",
            x="120",
            y="201",
            width="400",
            height="238",
            href=f"data:image/webp;base64,{image_data}",
            preserveAspectRatio="xMidYMid slice",
            **{"clip-path": "url(#pet-screen)"},
        )
    else:
        if stage == "Agumon":
            add(drawing, "path", d="M190 188 L205 150 L222 178 L240 143 L255 178 L277 151 L292 190", fill="#5b8c5a")
            add(drawing, "rect", x="191", y="178", width="100", height="105", rx="26", fill=color, stroke="#4b3028", **{"stroke-width": "5"})
            add(drawing, "rect", x="171", y="222", width="29", height="52", rx="12", fill=color, stroke="#4b3028", **{"stroke-width": "5"})
            add(drawing, "rect", x="282", y="222", width="29", height="52", rx="12", fill=color, stroke="#4b3028", **{"stroke-width": "5"})
            add(drawing, "path", d="M215 279 L205 294 M237 281 L232 297 M260 281 L265 297", fill="none", stroke="#fff4df", **{"stroke-width": "6", "stroke-linecap": "round"})
        elif stage == "Greymon":
            add(drawing, "path", d="M193 210Q187 173 218 162L234 177L246 144L262 177L280 158Q306 180 294 218L281 254L286 295H202L207 256Z", fill=color, stroke="#4b3028", **{"stroke-width": "5"})
            add(drawing, "path", d="M207 177L184 151L225 169M278 169L312 148L286 185", fill="#e4d8c6", stroke="#4b3028", **{"stroke-width": "5", "stroke-linejoin": "round"})
        else:
            add(drawing, "circle", cx="241", cy="224", r="64" if stage == "Koromon" else "52", fill=color, stroke="#4b3028", **{"stroke-width": "5"})
            if stage == "Koromon":
                add(drawing, "path", d="M191 185 L177 157 L211 176 M270 176 L305 157 L290 190", fill=color, stroke="#4b3028", **{"stroke-width": "5", "stroke-linejoin": "round"})

        add(drawing, "ellipse", cx="222", cy="219", rx="7", ry="10", fill="#292929")
        add(drawing, "ellipse", cx="260", cy="219", rx="7", ry="10", fill="#292929")
        add(drawing, "path", d="M229 246 Q241 255 253 246", fill="none", stroke="#4b3028", **{"stroke-width": "4", "stroke-linecap": "round"})
    root.insert(list(root).index(portrait) + 1, stage_name)


def main() -> None:
    tree = ET.parse(SVG_PATH)
    root = tree.getroot()
    hunger = required_int(root, "hunger")
    energy = required_int(root, "energy")
    age = required_int(root, "age")
    care_mistakes = required_int(root, "care-mistakes")
    stage = root.get("data-stage")
    if stage not in STAGES:
        raise ValueError(f"Unknown Digimon stage: {stage}")

    age += 1
    hunger = max(0, hunger - 10)
    energy = max(0, energy - 5)
    if hunger == 0:
        care_mistakes += 1

    if stage == "Botamon" and age >= 2 and care_mistakes <= 1:
        stage = "Koromon"
    elif stage == "Koromon" and age >= 6 and care_mistakes <= 3:
        stage = "Agumon"
    elif stage == "Agumon" and age >= 10 and care_mistakes <= 3:
        stage = "Greymon"
    elif stage == "Greymon" and age >= 14 and care_mistakes <= 3:
        stage = "SkullGreymon"

    root.set("data-hunger", str(hunger))
    root.set("data-energy", str(energy))
    root.set("data-age", str(age))
    root.set("data-care-mistakes", str(care_mistakes))
    root.set("data-stage", stage)

    text_element(root, "title").text = f"{stage} V-Pet"
    text_element(root, "stage-name").text = stage.upper()
    text_element(root, "age-value").text = f"{age} ciclos"
    text_element(root, "hunger-value").text = f"{hunger}%"
    text_element(root, "energy-value").text = f"{energy}%"
    text_element(root, "care-value").text = str(care_mistakes)
    draw_digimon(root, stage)
    tree.write(SVG_PATH, encoding="utf-8", xml_declaration=True)
    print(f"Digimon actualizado: {stage}, hambre {hunger}%, energía {energy}%, edad {age} ciclos")


if __name__ == "__main__":
    main()
