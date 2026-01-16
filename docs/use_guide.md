# How to use:
1. Run `main.py` to start the orchistrator
2. This will launch a CLI where you can enter different commands.

## Commands:
 - start <service>
    - Will start the given service. (Depending on the type it will run until stopped)
 - stop <service>
    - Stop a given service. (Only works on indefinete services like "chat_server")
 - status
    - Will display the status of all services and whether or not they are running.
 - services
    - Will display the selection of services which can be run from the orchistrator.
- flush
    - Will dispose of all user data (except configuration and templates).
 - exit
    - This is required to gracefully stop the orchistrator and all currently running tasks. 

## Services:
 - lerndoku
    - Launches `lerndoku.py` which looks through each daily report, "lerndoku_user.json" and summary, sources and attachments (in the user folder) and creates a "lerndoku" from those.
 - chat_server
    - Launches `chat_reciever.py` which starts a Web Socket Server on the predefined IP address and Port. It recieves the messages from the "Interceptor" Extension running on a tab in the browser and saves them in the "convo/<provider>" folder
 - browser_history
    - Launches `browser_history_report.py` which extracts todays browser history and orders them according to their source and if it is a known source or an unknown.

## lerndoku
This commands generates a lerndoku from the template. It reads from the daily reports so those need to be created first by using the `browser_history` service.

## browser_history
It generates two reports consisting of associated or "known" URLs and unassociated or "unknown" URLs. The user can read the Progress / Subjects explored throughout that day by reading the associated report and learn what websites haven been registered before to then add an association in the `domain.json` file.

## chat_reciever
Whilst the reciever is running it accepts the data sent by the interceptor extension. It saves those exchanges under `/convo`.