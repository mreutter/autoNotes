import sys, os;
sys.path[0] = os.getcwd()

from datetime import datetime
import logging
logger = logging.getLogger(__name__)

from docxtpl import DocxTemplate
from src.utils.load import load_json, load_file

# -----------------------------------------------------------------------------
# Environment Variables
# -----------------------------------------------------------------------------

FILE_WORKFLOW = os.getenv("FILE_WORKFLOW", "workflow.txt")
FILE_LEARNINGS= os.getenv("FILE_LEARNINGS", "learnings.txt")
FILE_COMPETENCES = os.getenv("FILE_COMPETENCES", "competences.txt")
FILE_EXAMPLE = os.getenv("FILE_EXAMPLE", "example.txt")

FILE_SUMMARY = os.getenv("FILE_SUMMARY", "summary.txt")
FILE_SOURCES = os.getenv("FILE_SOURCES", "sources.json")
FILE_ATTATCHMENTS = os.getenv("FILE_ATTATCHMENTS", "attatchments.txt")

# -----------------------------------------------------------------------------
# Load Reports
# -----------------------------------------------------------------------------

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
    except Exception as e:
        logger.info("Found no daily reports to create Lerndoku from.")

    months = ["JAN", "FEB", "MAR", "APR", "MAI", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
    reports = []
    for d in days:
        r = {}
        try:
            r["workflow"] = load_file(report_path + d + "/",FILE_WORKFLOW)
            r["learnings"] = load_file(report_path + d + "/",FILE_LEARNINGS)
            with open(report_path + d + "/" + FILE_COMPETENCES, "r") as file: # Read by line since template expects it
                r["competences"] = file.readlines()
            r["example"] = load_file(report_path + d + "/",FILE_EXAMPLE)

            logger.info("Read reports for day: "+ d)
        except Exception as e:
            print("Couldnt find daily report for: "+ d)
            logger.error(e)
            continue

        date_parts = d.split("-")
        month = int(date_parts[1]) - 1
        r["date"] = date_parts[0] +"-"+ months[month] +"-"+date_parts[2]
        reports.append(r)
    
    user_config["dailyReport"] = reports
    user_config["summary"] = load_file(path, FILE_SUMMARY)
    sources = load_json(path, FILE_SOURCES)
    with open(path + FILE_ATTATCHMENTS, "r") as file: # Read by line since template expects it
        attachments = file.readlines()

    user_config["sources"] = sources if len(sources) > 0 else None
    user_config["attachments"] = attachments if len(attachments) > 0 else None
    
    logger.info("Read miscellaneous data for: "+ user_config["module"])
    
    return user_config

# -----------------------------------------------------------------------------
# Document generation
# -----------------------------------------------------------------------------

def generate_document(language = "de"):
    """
    Loads the reports (user written) and all relevant data and generates a .docx file according to the template.
    
    :param language: Loads the template for the given language.
    """
    path = "./store/user/"
    
    try:
        content = load_reports()
    except Exception as e:
        logger.error(e)
        print("Couldnt load report.")

    try:
        template = DocxTemplate(path + "template/lerndoku_"+language+".docx")

        template.render(content)

        docx_path = "./store/docx/"
        docx_name = content["module"] + "_Lerndoku.docx"
        if not os.path.exists(docx_path):
            os.makedirs(docx_path)
    
        template.save(docx_path + docx_name)
        logger.info(f"Created {docx_name}.")
        print("Successfully created Lerndoku.")
    except Exception as e:
        logger.error(e)
        print("Failed to create Lerndoku from template.")

# -----------------------------------------------------------------------------
# Entry point
# -----------------------------------------------------------------------------

def main():
    filename = datetime.now().strftime("%d-%m-%Y") + ".txt"
    log_path = "./store/logs/lerndoku/"
    
    if not os.path.exists(log_path):
        os.makedirs(log_path)
    
    logging.basicConfig(filename=log_path + filename, level=logging.INFO)
    generate_document("de")

if __name__ == "__main__":
    main()
