from docxtpl import DocxTemplate

# Load an existing Google Docs exported .docx
path = "document.docx"

def replace_values():
    template = DocxTemplate(path)
    blocks = [
        {"date": "2025-11-07", "weather": "Sunny"},
        {"date": "2025-11-08", "weather": "Rainy"},
        {"date": "2025-11-09", "weather": "Cloudy"},
    ]
    context = {
        "name": "Bob Andrews",
        "blocks": blocks
    }
    template.render(context)
    template.save("generated.docx")

# Foot notes
# Summary
# Sources from browse history