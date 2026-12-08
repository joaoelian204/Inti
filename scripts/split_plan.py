import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    source = ROOT / "docs/plan-maestro/Plan_Maestro_Inti_actualizado_v2.txt"
    text = source.read_text()
    headings = list(re.finditer(r"^(\d{1,2})\. ([^\n]+)\n-{10,}", text, re.MULTILINE))
    target = ROOT / "docs/plan-maestro/secciones"
    target.mkdir(parents=True, exist_ok=True)
    for index, match in enumerate(headings):
        end = headings[index + 1].start() if index + 1 < len(headings) else text.index("FIN DEL DOCUMENTO")
        body = text[match.end() : end].strip().rstrip("= \n")
        path = target / f"{int(match[1]):02d}.md"
        path.write_text(
            f"# {match[2]}\n\nTranscripción de la sección {match[1]} del plan maestro v2. La implementación vigente se documenta fuera de esta carpeta.\n\n{body}\n"
        )


if __name__ == "__main__":
    main()
