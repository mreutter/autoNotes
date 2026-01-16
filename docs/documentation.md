# Introduction
The task which this project aims to **automate** and aid in, is the tracking of **personal activity**, **generation** of lerndoku's and the **creation of notes**. For each of these specific tasks a **"service"** is made which either runs once or runs continuously until interrupted. To control these multiple different kinds of tools an **orchistrator** acts as a user interface to allow the user to control each part individually aswell as a whole.

# Instructions & Setup
As stated in the README the guide to setting up and using the orchestrator can be found in the `/docs` subdirectory. The guide for the **intercept extension** is the README of that repository.

# Requirements
## Must
 - The orchistrator must allow the user to start and stop the services.
 - A lerndoku must be generated with the users data and daily reports (if present) aswell as sources, attachments and summary.
 - The user must have some form of tracking their activity through the browsing history
 - The project must have some way of extrating some part of the content the user is exposed troughout the day and turn those into notes.

## Should
 - The user should be able to configure the IP and Port of the "chat_recieve" server.
 - The user should be able to view the notes in Obsidian.
 - The orchistrator should let the user view the status of services aswell as other functionality.

## Could
 - The user could select from different templates when generating reports to allow different languages or layouts.
 - Another service can infer information throughout the notes, reports etc. via keyword extraction and temporal locality to empower the project even more.


# Code
## Orchistrator (main.py)
The orchistrator is the users interface, where these services can be launched, monitored, stopped aswell as providing other functionality to support the user. When starting the program the user is presented with a prompt to enter a command. These commands range from actually controlling the services to utilties relevant to the orchestrator.

## lerndoku.py
The `lerndoku` is responsible for reading user data from `./store/user/` and the daily reports which can be found in `./store/report/` **(Needs to be generated first)**. After gathering that information it uses a jninja `.docx` template to generate the lerndokumentation in the `./store/docx/` directory.

## browser_history_report.py
Gets the **browsing history** from the chrome browser and filters for todays entries. Afterwards it gathers data from the entries so that the user is presented with more information. Its here where its also determined that entries are form **known** sources **"associated"** or from **unknown** sources **"unassociated"**. This "report" allows the user to somewhat see their progress / work througout the day. 

## chat_recieve.py
Due to unavailability of APIs to get conversations from AI Chatbot Providers like "ChatGPT", "DeepSeek" etc. I was forced to either resort to Webscraping or intercepting the messages. I choose the latter which turned out to be unwieldy due to chrome extensions not being meant to be used for this behaviour. 

As previously stated to enable this functionality the script had to be split into a browser extension part, which intercepts the messages, extracts the necessary information and compresses it to be sent to the second script part. This part is responsible for recieving the message decompressing it and formatting & storing it accordingly to allow for future operations on that data to occur more easily.

The chat_reciever works by listening for exchanges being sent by the interceptor extension which get decompressed, processed (removes some artifacts) and stored in `./store/convo/<provider\>/<convoID\>/`. Additionally the `tree.json` file keeps track of the "tree" of the conversation, meaning which exchanges are based of off which previous exchange and other data like a timestamp and the request. This is all in an effort to increase the extractable context from the given information. Intrestingly this method is even more powerful than copying AI's messages since it gets the whole exchange as a Markdown file instread of just the text content, allowing for code snippets and headers etc. to be displayed correctly (in a markdown viewer like obsidian).

## Interceptor extension
As previously mentioned this extension exists out of necessity and was the product of multiple workarounds to enable this at all. Being a chrome extension the starting point is actually its `manifest.json` this describes how the extension should be launched and under what conditions. First the `bridge.js` and `background.js` get set up. Then the service worker (`background.js`) waits until the user activates the extension and then launches the script inside the current tab. The `injectIntercept.js` then swaps the standard `fetch()` function with a custom one that allows for traffic to be inspected before being sent or recieved. To avoid breaking pages it preserves the original functionality but gathers all ChatGPT conversations and sends them when possible. Before this is done it gets accumulated, formatted, and compressed. Only then will the message be sent. This is by design to offload this work onto the extension and make the chat_reciever more modular aswell as to minimize network traffic.

## delta_monitor (Not implemented)
The `delta_monitor` would poll for changes of a select few directories / files and upon detecting a change, diff the previous and current state. From these changes the context is inferred (which class / method was modified?). These changes are then saved in a formatted manner at `./store/report/<day\>/code/`.

## window_monitor (Not implemented)
This service would keep track of the timeframes of when windows were open and when they were active. At the end of the day that data will be used to create a timeline. This timeline is not graphical but rather a formatted file (Stored at: `./store/report/<day\>/window/`) which will be used to add to the context. 
