import sys, os;
sys.path[0] = os.getcwd()

from docxtpl import DocxTemplate
from src.utils.load import load_json

def load_reports(path):
    user_config = load_json(path + "/", "lerndoku_user.json")
    report_path = "./store/report/"

    days = os.listdir(report_path)

    months = ["JAN", "FEB", "MAR", "APR", "MAI", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
    reports = []
    for d in days:
        try:
            r = load_json(report_path + d + "/","day.json")
        except:
            print("Couldnt find daily report for: "+ d)
            continue
        
        date_parts = d.split("-")
        month = int(date_parts[1]) - 1
        r["date"] = date_parts[0] +"-"+ months[month] +"-"+date_parts[2]
        reports.append(r)
 
    user_config["dailyReport"] = reports
    user_config["summary"] = "Fazit"
    user_config["sources"] = []
    user_config["attachments"] = []
    
    return user_config

def generate_document(language = "de"):
    path = "./store/user/"
    
    content = load_reports(path)
    template = DocxTemplate(path + "template/lerndoku_"+language+".docx")

    template.render(content)
    template.save("./store/docx/" + content["module"] + "_Lerndoku.docx")

def main():
    generate_document("de")

if __name__ == "__main__":
    main()
