"""
browser_history_report.py

Extracts Chrome browser history, filters by timeframe,
and produces a timestamped activity report.

"""

import sys, os
sys.path[0] = os.getcwd()
from datetime import datetime 
import re
import logging
logger = logging.getLogger(__name__)

from urllib.parse import urlparse
from src.utils.load import load_json
from src.utils.store import store_file, store_json
from browser_history.browsers import Chrome

# -----------------------------------------------------------------------------
# History extraction
# -----------------------------------------------------------------------------

def extract_chrome_history():
    """
    Gets and filters the browser history and extracts information for the entries.
    """
    chrome = Chrome()
    outputs = chrome.fetch_history()

    boundary = datetime.now().astimezone().date()
    assoc_records = []
    unassoc_records = []

    for entry in outputs.histories:
        chrome_timestamp, url, title = entry
        timestamp = chrome_timestamp.astimezone()

        if timestamp.date() < boundary:
            continue

        gathered_information = infer_information(timestamp, url, title)
        
        context_num = gathered_information["context"]
        # Ignore
        if context_num in IGNORE_CONTEXT:
            continue

        # If from unknown context add URL and mark as unassociated
        if context_num == -1:
            unassoc_records.append({"timestamp": timestamp.strftime("%H:%M:%S"),"url": url})
        else:
            # Convert context number
            gathered_information["context"] = CONTEXT[context_num]
            assoc_records.append(gathered_information)

    return assoc_records, unassoc_records


# -----------------------------------------------------------------------------
# Context inference (lightweight, heuristic only)
# -----------------------------------------------------------------------------

def infer_information(timestamp, url, title):
    """
    Gets information from title and URL via simple parsing.
    """
    parsedURL = urlparse(url)

    host_parts = parsedURL.hostname.split('.')
    if len(host_parts) >= 2:
        service = parsedURL.hostname.split('.')[-2]
    else:
        service = parsedURL.hostname

    topic = re.split(r'\s*[:@|-]\s*', title)[0]
    
    found_context = False
    for known_domain, context in DOMAIN_CONTEXT_MAP.items():
        if known_domain in url:
            found_context = True
            break

    if not found_context:
        context = -1
    
    article_title = None
    search_query = None
    if context <= 1: # If it is a search
        lastPathRegex = r'\/((?:\w|[-+_]|\%20)+)$'
        searchParametersRegex = r'search\?q\=((?:\w|[-+_]|\%20)+)\&'

        article_title = re.search(lastPathRegex, url)
        search_query = re.search(searchParametersRegex, url)

    obj = {
        "timestamp": timestamp.strftime("%H:%M:%S"),
        "url": url,
        "service": service,
        "context": context,
        "topic": topic,
    }

    if article_title != None:
        obj["info"] = article_title.groups()[0]
    elif search_query != None:
        obj["info"] = search_query.groups()[0]

    return obj



# -----------------------------------------------------------------------------
# Report generation
# -----------------------------------------------------------------------------

def generate_timestamped_report(assoc_records, unassoc_records):
    """
    Generate timestamped reports of browsing history entries. Adds unassociated entries to a file for later association.
    """
    assoc_records.sort(key=lambda r: r["timestamp"])
    unassoc_records.sort(key=lambda r: r["timestamp"])

    # Create Path
    report_path = "./store/report/" + str(datetime.now().strftime("%d-%m-%Y")) + "/"
    if not os.path.exists(report_path):
        os.makedirs(report_path)

    # All associated urls
    try:
        filename = "assoc.json"
        if len(assoc_records) > 0:
            store_json(report_path + "browse/", filename, assoc_records)
        logger.info(f"Created {filename} report at: "+ report_path)
    except OSError:
        logger.error(f"Failed to create {filename} file at: " + report_path)

    # All unassociated urls    
    try:
        filename = "unassoc.json"
        if len(unassoc_records) > 0:
            store_json(report_path + "browse/", filename, unassoc_records) 
        logger.info(f"Created {filename} report at: "+ report_path)
    except OSError:
        logger.error(f"Failed to create {filename} file at: " + report_path)

    # Create Report
    try:
        store_file(report_path, "workflow.txt", "")
        store_file(report_path, "learnings.txt", "")
        store_file(report_path, "competences.txt", "")
        store_file(report_path, "example.txt", "")
        
        logger.info(f"Created {filename} report at: "+ report_path)
    except:
        logger.error(f"Failed to create {filename} at: " + report_path)

# -----------------------------------------------------------------------------
# Entry point
# -----------------------------------------------------------------------------
def main():
    """
    Extract recent Chrome history and print a timestamped report.
    """
    global CONTEXT 
    global DOMAIN_CONTEXT_MAP 
    global IGNORE_CONTEXT 

    filename =  datetime.now().strftime("%d-%m-%Y") +".txt" 
    log_path = "./store/logs/browser_history/"
    if not os.path.exists(log_path):
        os.makedirs(log_path)
    
    logging.basicConfig(filename=log_path + filename, level=logging.INFO)
    
    domain_obj = load_json("./src/browser/", "domain.json")

    CONTEXT = domain_obj["context"]
    DOMAIN_CONTEXT_MAP = domain_obj["domain_context_map"]
    IGNORE_CONTEXT = domain_obj["ignore_context"]
    
    assoc_records, unassoc_records = extract_chrome_history()
    generate_timestamped_report(assoc_records, unassoc_records)

if __name__ == "__main__":
    main()
