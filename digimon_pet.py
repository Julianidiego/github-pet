#!/usr/bin/env python3
"""Advance the Digimon V-Pet state stored in digimon.svg."""

from pathlib import Path
import xml.etree.ElementTree as ET

SVG_PATH = Path(__file__).with_name("digimon.svg")
SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)
STAGES = ["Botamon", "Koromon", "Agumon", "Greymon", "SkullGreymon"]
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
    portrait.clear()
    portrait.set("id", "digimon")
    transform = (
        "translate(64 100) scale(.8 .68)"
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
        add(drawing, "path", d="M293 296Q280 274 291 248Q298 233 320 232Q342 233 349 248Q360 274 347 296L340 323Q320 336 300 323Z", fill=color, stroke="#17181a", **{"stroke-width": "5"})
        add(drawing, "path", d="M300 270Q320 257 340 270L337 300Q320 314 303 300Z", fill="#27282a", stroke="#77787b", **{"stroke-width": "3"})
        add(drawing, "path", d="M304 305L320 313L336 305L333 321L320 327L307 321Z", fill="#cfcfcb", stroke="#17181a", **{"stroke-width": "3"})
        add(drawing, "path", d="M295 254Q273 243 253 239L232 225Q254 228 277 232L300 245M345 254Q367 243 387 239L408 225Q386 228 363 232L340 245", fill="#dededb", stroke="#17181a", **{"stroke-width": "5", "stroke-linejoin": "round"})
        add(drawing, "path", d="M317 237L309 219L316 204L321 187L327 205L333 218L324 238Z", fill="#ef7d17", stroke="#17181a", **{"stroke-width": "4"})
        add(drawing, "path", d="M280 301Q244 280 208 286L181 273M360 301Q396 280 432 286L459 273M282 325Q247 334 220 359L193 382M358 325Q393 334 420 359L447 382", fill="none", stroke="#d8d8d6", **{"stroke-width": "7", "stroke-linecap": "round", "stroke-linejoin": "round"})
        add(drawing, "path", d="M304 329Q278 342 283 370L302 383L320 371L338 383L357 370Q362 342 336 329Z", fill="#dadad7", stroke="#17181a", **{"stroke-width": "5"})
        add(drawing, "path", d="M320 292L320 346M307 299L333 299M306 314L334 314M308 329L332 329M301 355L276 386L246 406M339 355L364 386L394 406", fill="none", stroke="#ececea", **{"stroke-width": "6", "stroke-linecap": "round"})
        add(drawing, "path", d="M300 305L320 313L340 305L333 321L320 327L307 321", fill="none", stroke="#55565a", **{"stroke-width": "2"})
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
