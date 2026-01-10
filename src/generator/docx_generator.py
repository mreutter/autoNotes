from docxtpl import DocxTemplate
from src.utils.load import load_json 

# Load an existing Google Docs exported .docx
path = "document.docx"
user_config = load_json("src/generator, lerndoku_user.json")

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

# check store/report/ for day and generate template accordingly
# Sources from browse history

# Foot notes
# Summary