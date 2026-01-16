# Black box Testing

## 1 Test description
| Name | T01 Test Orchistrator CLI |
| :--- | :--- |
| Description | Do all commands of the Orchistrator CLI respond correctly and execute correctly. |
| Conditions | 1. Project is setup <br>2. Orchistrator is running |
| Steps | 1. Test `services` command <br>2. Test `start` command <br>3. Test `flush` command <br>4. Test `status` command <br>5. Test `stop` command <br>6. Test `exit` command |
| Expected | 1. Should display "lerndoku, chat_recieve, browser_report" <br>2. Should display "started <service>" and start a subprocess of that given service <br>3. Should display "Flushed user data." and delete all generated data <br> 4. Should display the status of all services <br>5. Should display "stopped <service>" and stop that subprocess <br>6. Should close all running services and stop the program |

## 1 Execution
| Date | 16.1.26 |
| :--- |:--- |
| Author | Morris Reutter |
| Type | 1 |
| Description | 1. Passed exactly as expected <br>2. Passed exactly as expected <br>3. Passed exactly as expected <br>4. Passed exactly as expected <br>5. Passed exactly as expected <br>6. Executes correctly but throws error which has no effect  |

## 2 Test description
| Name | T02 Test Browser History Service |
| :--- | :--- |
| Description | Can the Browser History service get the daily browser history and format it correctly? |
| Conditions | `browser_history` is launched from orchistrator |
| Steps | 1. Has it started successfully? <br>2. Has it generated the daily report at correct location? <br>3. Are the **associated** and **unassociated** URLs attributed correctly? |
| Expected | 1. Should display "started browser_history" <br>2. Should save the browser report under "./store/report/<date>/browse/" <br>3. Should associate according to `domain.json` URLs |

## 2 Execution
| Date | 16.1.26 |
| :--- |:--- |
| Author | Morris Reutter |
| Type | 0 |
| Description | 1. Passed exactly as expected <br>2. Passed exactly as expected <br>3. Passed exactly as expected <br>  |

## 3 Test description
| Name | T02 Test Lerndoku Service |
| :--- | :--- |
| Description | Can the Lerndoku Service gather all required data and generate a "Lerndokumentation" using the template correctly? |
| Conditions | `lerndoku` is launched from orchistrator |
| Steps | 1. Has it started successfully? <br>2. Has it created a correctly named Lerndoku at the correct location? <br>3. Is all information given present in the template and formatted correctly? |
| Expected | 1. Should display "started lerndoku" <br>2. Should save the lerndoku as `<Module>_Lerndoku.docx` under "./store/docx/" <br>3. Contains all information, daily reports, the sources, attachments aswell as the summary. |

## 3 Execution
| Date | 16.1.26 |
| :--- |:--- |
| Author | Morris Reutter |
| Type | 1 |
| Description | 1. Passed exactly as expected <br>2. Passed exactly as expected <br>3. Could insert & format everything execpt the "Inhaltsverzeichnis" but this can be automatically created/changed in docx editors <br>  |

## 4 Test description
| Name | T02 Test Chat_recieve Service |
| :--- | :--- |
| Description | Can the chat_recieve service get the intercepted exchange with an AI Chatbot and format & store it correctly? |
| Conditions | `chat_recieve` is launched from orchistrator<br>The "Intercept extension" is running in the browser |
| Steps | 1. Has the service started successfully? <br>2. Has the extension started successfully? <br>3. Could the extension connect to the service? <br>4. Can the interceptor gather the exchange and all information necessary correctly? <br>5. Can the interceptor format & compress that data and then send it to the service? <br>6. Can the service decompress, process and store that information at the correct location? |
| Expected | 1. Should display "chat_recieve" <br>2. Should log "Interceptor activated" in browser <br>3. Extension should send `CTRL` "Check" to service <br>4. When AI Chatbot is responding it extension should log "Started accumulating response" in browser <br>5. Does the extension log "Sent content to server" <br>6. Does the service store the recieved content under "./store/convo/<convoID\>/<messageID\>" along with a `tree.json` file |

## 4 Execution
| Date | 16.1.26 |
| :--- |:--- |
| Author | Morris Reutter |
| Type | 0 |
| Description | 1. Passed exactly as expected <br>2. Passed exactly as expected <br>3. Passed exactly as expected <br> 4. Passed exactly as expected <br>5. Passed exactly as expected <br>6. Passed exactly as expected |
