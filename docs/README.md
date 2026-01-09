# Idea / Proposals (Musnt be overlapping)

## File Delta Monitor
 - Use polling (with large interval)
 - Diff only at end of day (Makes it "save pattern" agnostic and performant whilst maintaining a majority of details (except timestamps))
 - Restrict File change scope -> Dynamically add directories for each Module
 - Diff during day (Limited) -> Only comments and new classes & functions
 - Store/Cache "cold" files (not frequently edited) and keep only "hot" files (frequently edited) in RAM

## Error Tracking
- Track running of Code
- When to keep track of error? (When run debugger?)
 When spending some time on an error (manually / automatically) it should track the problematic state, condition and solution, aswell as an explanation to understand the context of the error aswell as how to fix it.

## Browser History
 - Ignore certain websites or look only for ones with keywords
 - Track actions on websites (Security Issue & Not Necessary)
 - Grouping by common subject

## ChatGPT Conversations (Important)
 - Use Custom Extentions to intercept request and responses
 - Store in conversations in localstorage 
 - Filter and Group
 - Extract Important conversations that match keywords and store rest 

## Write to Obsidian Vault
 - Create notes with (code) examples
 - Order Nodes hierarchcally 
 - Create Linksinbetween files

## Downloads
 - [ ] Track Downloads

## Opened Windows
 - Track Beginning and End
