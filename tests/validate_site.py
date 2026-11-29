
from pathlib import Path
from html.parser import HTMLParser

# Diretório principal do projeto
ROOT = Path(__file__).resolve().parent.parent

class SiteValidator(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = set()
        self.ids = set()
        self.files = []

    def handle_starttag(self, tag, attrs):
        self.tags.add(tag)

        attributes = dict(attrs)

        if "id" in attributes:
            self.ids.add(attributes["id"])

        if tag == "link" and attributes.get("rel") == "stylesheet":
            self.files.append(attributes.get("href"))

        if tag == "script" and attributes.get("src"):
            self.files.append(attributes["src"])


def validate_site():
    errors = []

    # Verifica se os arquivos principais existem
    required_files = [
        "index.html",
        "style.css",
        "script.js"
    ]

    for filename in required_files:
        if (ROOT / filename).is_file():
            print(f"[OK] Arquivo encontrado: {filename}")
        else:
            errors.append(f"Arquivo ausente: {filename}")

    html_file = ROOT / "index.html"

    if html_file.is_file():
        content = html_file.read_text(encoding="utf-8")

        parser = SiteValidator()
        parser.feed(content)

        # Verifica a estrutura básica do HTML
        for tag in ["html", "head", "body"]:
            if tag in parser.tags:
                print(f"[OK] Estrutura HTML: <{tag}>")
            else:
                errors.append(f"Estrutura HTML ausente: <{tag}>")

        # Verifica os arquivos vinculados ao HTML
        for filename in parser.files:
            if filename and (ROOT / filename).is_file():
                print(f"[OK] Referência encontrada: {filename}")
            else:
                errors.append(f"Referência inválida: {filename}")

        # Verifica elementos importantes da página
        required_ids = ["btnSaibaMais", "mensagem"]

        for element_id in required_ids:
            if element_id in parser.ids:
                print(f"[OK] Elemento encontrado: {element_id}")
            else:
                errors.append(f"Elemento ausente: {element_id}")

        if "<!doctype html>" in content.lower():
            print("[OK] Declaração DOCTYPE encontrada")
        else:
            errors.append("Declaração DOCTYPE ausente")

    # Resultado final
    if errors:
        print("\n[ERRO] A validação falhou:")

        for error in errors:
            print(f"- {error}")

        raise SystemExit(1)

    print("\n[SUCESSO] Todas as validações foram concluídas!")


if __name__ == "__main__":
    validate_site()
