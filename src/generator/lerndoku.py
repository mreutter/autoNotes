import sys, os;
sys.path[0] = os.getcwd()

from datetime import datetime
import logging
logger = logging.getLogger(__name__)

from docxtpl import DocxTemplate
from src.utils.load import load_json, load_file

def load_reports():
    """
    Loads all files from their daily directories at "./store/report/<date>/" and converts it into a format the template can use.
    """
    path = "./store/user/"
    user_config = load_json(path, "lerndoku_user.json")

    report_path = "./store/report/"
    days = []
    try:
        days = os.listdir(report_path)
    except:
        pass

    months = ["JAN", "FEB", "MAR", "APR", "MAI", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
    reports = []
    for d in days:
        r = {}
        try:
            r["workflow"] = load_file(report_path + d + "/","workflow.txt")
            r["learnings"] = load_file(report_path + d + "/","learnings.txt")
            with open(report_path + d + "/" + "competences.txt", "r") as file: # Read by line since template expects it
                r["competences"] = file.readlines()
            r["example"] = load_file(report_path + d + "/","example.txt")

            logger.info("Read reports for day: "+ d)
        except:
            print("Couldnt find daily report for: "+ d)
            logger.error("Couldnt find daily report for: "+ d)
            continue

        date_parts = d.split("-")
        month = int(date_parts[1]) - 1
        r["date"] = date_parts[0] +"-"+ months[month] +"-"+date_parts[2]
        reports.append(r)
    
    user_config["dailyReport"] = reports
    user_config["summary"] = load_file(path, "summary.txt")
    sources = load_json(path, "sources.json")
    attachments = load_json(path, "attatchments.json")

    user_config["sources"] = sources if len(sources) > 0 else None
    user_config["attachments"] = attachments if len(attachments) > 0 else None
    
    logger.info("Read miscellaneous data for: "+ user_config["module"])
    
    return user_config

def generate_document(language = "de"):
    """
    Loads the reports (user written) and all relevant data and generates a .docx file according to the template.
    
    :param language: Loads the template for the given language.
    """
    path = "./store/user/"
    
    content = load_reports()
    template = DocxTemplate(path + "template/lerndoku_"+language+".docx")

    template.render(content)

    docx_path = "./store/docx/"
    docx_name = content["module"] + "_Lerndoku.docx"
    if not os.path.exists(docx_path):
        os.makedirs(docx_path)
    
    template.save(docx_path + docx_name)
    logger.info(f"Created {docx_name}.")

def main():
    filename = datetime.now().strftime("%d-%m-%Y") + ".txt"
    log_path = "./store/logs/lerndoku/"
    
    if not os.path.exists(log_path):
        os.makedirs(log_path)
    
    logging.basicConfig(filename=log_path + filename, level=logging.INFO)
    generate_document("de")

if __name__ == "__main__":
    main()
