"""
browser_history_report.py

Extracts Chrome browser history, filters by timeframe,
and produces a timestamped activity report.

Future intent (documented but not implemented here):
- Context inference via domain & keywords
- Categorization (coding, productive, lookup, etc.)
- User override of inferred context
"""

from datetime import datetime, timedelta
from urllib.parse import urlparse
import re
import os
import json

from browser_history.browsers import Chrome


# -----------------------------------------------------------------------------
# Domain → Context hints (non-authoritative)
# -----------------------------------------------------------------------------

CONTEXTS = [
    "Coding",
    "Search",
    "AI Chat",
    "Development",
    "Visualize",
    "School",
    "Office"
]

DOMAIN_CONTEXT_MAP = {
    "stackoverflow.com": 0,
    "geeksforgeeks.org": 0,
    "developer.mozilla.org": 0,
    "w3schools.com": 0,

    "medium.com": 1,
    "quora.com": 1,
    "reddit.com": 1,
    "google.com/search?": 1,

    "chatgpt": 2,
    "deepseek": 2,

    "localhost": 3,
    "swagger": 3,
    "supabase": 3,
    "github.com/mreutter/": 3,
    "gitlab.com/reuttem1/": 3,

    "lucid.app": 4,
    "draw.io": 4,

    "schulnetz": 5,
    "moodle.gibz": 5,
    "gitlab.com/GIBZ/": 5,
    "gibz.zg": 5,

    "roche.service-now.com/people_and_culture": 6,
    "docs.google.com": 6,
    "roche.com": 6,
    "mail.google.com": 6,
    "calendar.google.com": 6
}

IGNORE_CONTEXT = [5,6]

# -----------------------------------------------------------------------------
# History extraction
# -----------------------------------------------------------------------------

def load_keywords():
    with open("./store/keywords.json") as f:
        return json.load(f)

def extract_chrome_history(keywords):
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

        gathered_information = infer_information(timestamp, url, title, keywords)
        
        context_num = gathered_information["context"]
        # Ignore
        if context_num in IGNORE_CONTEXT:
            continue

        # If from unknown context add URL and mark as unassociated
        if context_num == -1:
            unassoc_records.append({"timestamp": timestamp.strftime("%H:%M:%S"),"url": url})
        else:
            # Convert context number
            gathered_information["context"] = CONTEXTS[context_num]
            assoc_records.append(gathered_information)

    return assoc_records, unassoc_records


# -----------------------------------------------------------------------------
# Context inference (lightweight, heuristic only)
# -----------------------------------------------------------------------------

def infer_information(timestamp, url, title, keywords):
    """
    Gets information from title and URL via simple parsing.
    """
    parsedURL = urlparse(url)
    service = parsedURL.hostname.split('.')[-2]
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

    report_path = "./store/report/browse/" + str(datetime.now().strftime("%d-%m-%Y"))+ "/"
    if not os.path.exists(report_path):
        os.makedirs(report_path)

    assoc_lines = ""
    unassoc_lines = ""

    for record in assoc_records:
        for value in record.values():
            assoc_lines += value + "\n"
        assoc_lines += "\n"

    for record in unassoc_records:
        for value in record.values():
            unassoc_lines += value + "\n"
        unassoc_lines += "\n"

    try:
        if len(assoc_records) > 0:
            assoc_file = open(report_path + "assoc.txt", "w")
            assoc_file.write(assoc_lines)
            assoc_file.close()
    except OSError:
        print("Failed to open assoc.txt file at: " + report_path)
        # Log file error
    
    try:
        if len(unassoc_records) > 0:
            unassoc_file = open(report_path + "unassoc.txt", "w")
            unassoc_file.write(unassoc_lines)
            unassoc_file.close()
    except OSError:
        print("Failed to open unassoc.txt file at: " + report_path)
        # Log file error
    
    return True


# -----------------------------------------------------------------------------
# Entry point
# -----------------------------------------------------------------------------
def main():
    """
    Extract recent Chrome history and print a timestamped report.
    """
    keywords = load_keywords()
    assoc_records, unassoc_records = extract_chrome_history(keywords)
    generate_timestamped_report(assoc_records, unassoc_records)

if __name__ == "__main__":
    main()
