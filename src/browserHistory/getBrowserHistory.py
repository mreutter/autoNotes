from browser_history.browsers import Chrome
from datetime import datetime, timedelta


chrome = Chrome()
outputs = chrome.fetch_history()

for i in outputs.histories:
    boundry = datetime.now(i[0].tzinfo) - timedelta(days=3)
    if(i[0].date() > boundry.date()):
        print(i[2])

# Use a sorting algorihtm to discard irrelevant and add context

# Grab contexts via domain and keywords
# Before baking into notes store the context which it is thought to be and let user overwrite

# Predetermined domains associated to different types

# Google Searches (Lookups) Can top awnser be grabbed?
# Reddit (lookups)
# Google Docs (Ük) Either exercises or lerndoku

# GeeksForGeeks (Coding Lookups) -> Important to document findings of this website
# MdnDocs (Coding Lookups)
# W3 Schools (Coding Lookups)
# Stack Overflow (coding lookups)

# localhost (Testing Developing)
# Swagger (Api testing)

# Lucidchart (Productive)
# Draw.io (Productive)

# Compiler Explorer (Low level)
# Assembly Playground (Low level)

# Mail, Calendar, Roche, Schulnetz, Moodle, Codecks (Ignore)

# For unknown / unassociated domains & contexts -> ask to associate to category by an alert / popup
# Read cache for relevant information of do webscrape on demand
# To Expand context search use a webcrawler to expand or add related contexts -> Graph representation