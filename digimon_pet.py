#!/usr/bin/env python3
"""Advance the Digimon V-Pet state stored in digimon.svg."""

from pathlib import Path
import xml.etree.ElementTree as ET

SVG_PATH = Path(__file__).with_name("digimon.svg")
SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)
STAGES = ["Botamon", "Koromon", "Agumon"]
COLORS = {"Botamon": "#f4a261", "Koromon": "#f28482", "Agumon": "#e76f51"}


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
    for element in root.iter(svg_tag("text")):
        if element.get("id") == element_id:
            return element
    raise ValueError(f"digimon.svg is missing text element {element_id}")


def add(parent: ET.Element, tag: str, **attributes: str) -> ET.Element:
    return ET.SubElement(parent, svg_tag(tag), attributes)


def draw_digimon(root: ET.Element, stage: str) -> None:
    portrait = next((node for node in root.iter(svg_tag("g")) if node.get("id") == "digimon"), None)
    if portrait is None:
        raise ValueError("digimon.svg is missing the digimon drawing group")
    portrait.clear()
    portrait.set("id", "digimon")
    color = COLORS[stage]

    if stage == "Agumon":
        add(portrait, "path", d="M190 188 L205 150 L222 178 L240 143 L255 178 L277 151 L292 190", fill="#5b8c5a")
        add(portrait, "rect", x="191", y="178", width="100", height="105", rx="26", fill=color, stroke="#4b3028", **{"stroke-width": "5"})
        add(portrait, "rect", x="171", y="222", width="29", height="52", rx="12", fill=color, stroke="#4b3028", **{"stroke-width": "5"})
        add(portrait, "rect", x="282", y="222", width="29", height="52", rx="12", fill=color, stroke="#4b3028", **{"stroke-width": "5"})
        add(portrait, "path", d="M215 279 L205 294 M237 281 L232 297 M260 281 L265 297", fill="none", stroke="#fff4df", **{"stroke-width": "6", "stroke-linecap": "round"})
    else:
        add(portrait, "circle", cx="241", cy="224", r="64" if stage == "Koromon" else "52", fill=color, stroke="#4b3028", **{"stroke-width": "5"})
        if stage == "Koromon":
            add(portrait, "path", d="M191 185 L177 157 L211 176 M270 176 L305 157 L290 190", fill=color, stroke="#4b3028", **{"stroke-width": "5", "stroke-linejoin": "round"})

    add(portrait, "ellipse", cx="222", cy="219", rx="7", ry="10", fill="#292929")
    add(portrait, "ellipse", cx="260", cy="219", rx="7", ry="10", fill="#292929")
    add(portrait, "path", d="M229 246 Q241 255 253 246", fill="none", stroke="#4b3028", **{"stroke-width": "4", "stroke-linecap": "round"})
    add(
        portrait,
        "animateTransform",
        attributeName="transform",
        type="translate",
        values="0 0;0 -8;0 0",
        dur="1.2s",
        repeatCount="indefinite",
    )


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

    root.set("data-hunger", str(hunger))
    root.set("data-energy", str(energy))
    root.set("data-age", str(age))
    root.set("data-care-mistakes", str(care_mistakes))
    root.set("data-stage", stage)

    text_element(root, "stage-name").text = stage
    text_element(root, "age-value").text = f"{age} ciclos"
    text_element(root, "hunger-value").text = f"{hunger}%"
    text_element(root, "energy-value").text = f"{energy}%"
    text_element(root, "care-value").text = str(care_mistakes)
    draw_digimon(root, stage)
    tree.write(SVG_PATH, encoding="utf-8", xml_declaration=True)
    print(f"Digimon actualizado: {stage}, hambre {hunger}%, energía {energy}%, edad {age} ciclos")


if __name__ == "__main__":
    main()
