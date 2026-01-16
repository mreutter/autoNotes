import sys, os
sys.path[0] = os.getcwd()

import shutil
import subprocess
import signal
import time
import logging
logger = logging.getLogger(__name__)

from datetime import datetime
from src.utils.store import store_file, store_json

# -----------------------------------------------------------------------------
# Environment Variables
# -----------------------------------------------------------------------------

FILE_WORKFLOW = os.getenv("FILE_WORKFLOW", "workflow.txt")
FILE_LEARNINGS= os.getenv("FILE_LEARNINGS", "learnings.txt")
FILE_COMPETENCES = os.getenv("FILE_COMPETENCES", "competences.txt")
FILE_EXAMPLE = os.getenv("FILE_EXAMPLE", "example.txt")

FILE_SUMMARY = os.getenv("FILE_SUMMARY", "summary.txt")
FILE_SOURCES = os.getenv("FILE_SOURCES", "sources.txt")
FILE_ATTATCHMENTS = os.getenv("FILE_ATTATCHMENTS", "attatchments.txt")

# -----------------------------------------------------------------------------
# Globals
# -----------------------------------------------------------------------------

PROJECT_ROOT = os.path.abspath(os.getcwd())

ALIAS_REGISTRY = {
    "lerndoku": {
        "path": "src/generator/lerndoku.py",
        "mode": "sync",
    },
    "chat_recieve": {
        "path": "src/chat/chat_reciever.py",
        "mode": "service",
    },
    "browser_report": {
        "path": "src/browser/browser_history_report.py",
        "mode": "sync",
    }
}

# -----------------------------------------------------------------------------
# Task 
# -----------------------------------------------------------------------------

class Task:
    """Represents a running task."""

    def __init__(self, alias, path, mode):
        self.alias = alias
        self.path = os.path.join(PROJECT_ROOT, path)
        self.mode = mode
        self.process = None
        self.start_time = None

    def start(self):
        """Start the process."""
        self.start_time = time.time()
        self.process = subprocess.Popen(
            [sys.executable, self.path],
            cwd=PROJECT_ROOT,
        )

        if self.mode == "sync":
            self.process.wait()

    def stop(self):
        """Stop a service-type task."""
        if self.mode != "service":
            raise RuntimeError("Task cannot be stopped")

        self.process.terminate()

# -----------------------------------------------------------------------------
# Orchestrator
# -----------------------------------------------------------------------------

class Orchestrator:
    """Interface to access all tasks and get information from them."""

    def __init__(self):
        alias_keys = ALIAS_REGISTRY.keys()
        key_length = 0
        for k in alias_keys:
            if len(k) > key_length:
                key_length = len(k)

        self.length_service_name = key_length
        self.tasks = {}

    def start(self, alias):
        """
        Starts a process with the given alias.
        
        :param alias: The alias of the task to be started
        """
        if alias not in ALIAS_REGISTRY:
            print("Alias not allowed")
            return

        if alias in self.tasks and self.tasks[alias].process.poll() is None:
            print(f"{alias} already running")
            return

        meta = ALIAS_REGISTRY[alias]
        task = Task(alias, meta["path"], meta["mode"])
        self.tasks[alias] = task

        print(f"Starting {alias}...")
        timestamp = datetime.now().strftime("%H:%M:%S")
        logger.info(f"[{timestamp}] Starting {alias}...")
        task.start()

        if meta["mode"] == "sync":
            print(f"{alias} completed")
            timestamp = datetime.now().strftime("%H:%M:%S")
            logger.info(f"[{timestamp}] Completed running {alias}...")
    
    def stop(self, alias):
        """
        Stop a given task by its alias.        
        :param alias: The alias of the task to be stopped
        """
        task = self.tasks.get(alias)
        if not task:
            print("Task not found")
            return

        try:
            task.stop() 
            runtime = time.time() - task.start_time
            print(f"{alias} stopped. Ran for: {runtime:.1f}s")
            timestamp = datetime.now().strftime("%H:%M:%S")
            logger.info(f"[{timestamp}] Stopped {alias}. Was running for: {runtime:.1f}s")
        except RuntimeError as e:
            logger.error(e)
            print("An error occured when stopping task.")
    

    def status(self):
        """
        Returns the status (whether they are running or not) of all tasks.        
        """
        for alias in ALIAS_REGISTRY:
            task = self.tasks.get(alias)
            padding = self.length_service_name - len(alias)
            padded_name = alias + padding * " "

            if not task:
                print(f"{padded_name} | inactive |")
                continue

            alive = task.process.poll() is None

            if alive:
                runtime = time.time() - task.start_time
                print(f"{padded_name} |  active  | {runtime:.1f}s")
            else:
                print(f"{padded_name} | inactive |")

# -----------------------------------------------------------------------------
# CLI
# -----------------------------------------------------------------------------

def shutdown(orch):
    """
    Stops all residual tasks and stops process
    
    :param orch: Reference to Orchistrator to get Tasks
    """
    for t in orch.tasks:
        orch.stop(t)
    sys.exit(0)

def CLI():
    """
    Handles all CLI Logic and enables user to control tasks via commands.
    """
    orch = Orchestrator()

    signal.signal(signal.SIGINT, lambda a, b: shutdown(orch))

    while True:
        cmd = input("orch> ").strip().split()
        if not cmd:
            continue

        match cmd[0]:
            case "start":
                orch.start(cmd[1])
            case "stop":
                orch.stop(cmd[1])
            case "status":
                orch.status()
            case "exit":
                shutdown(orch)
                break
            case "services":
                print(", ".join(ALIAS_REGISTRY.keys()))
            case "flush":
                logger.info("Flushing user data.")

                # Remove gathered data
                try:
                    shutil.rmtree(PROJECT_ROOT + "/store/logs/")
                    logger.info("Removed logs directory.")
                except OSError:
                    pass
                try:
                    shutil.rmtree(PROJECT_ROOT + "/store/docx/")
                    logger.info("Removed docx directory.")
                except:
                    pass
                try:
                    shutil.rmtree(PROJECT_ROOT + "/store/convo/")
                    logger.info("Removed convo directory.")
                except:
                    pass
                try:
                    shutil.rmtree(PROJECT_ROOT + "/store/report/")
                    logger.info("Removed report directory.")
                except:
                    pass

                user_path = "./store/user/"
                store_file(user_path, FILE_SUMMARY, "")
                store_json(user_path, FILE_ATTATCHMENTS, [{"attachment": ""}])
                store_json(user_path, FILE_SOURCES, [{"resource": "", "source": ""}])
                logger.info("Created empty document templates.")
            case _:
                print("Commands: start <alias>, stop <alias>, status, exit, services, flush")

# -----------------------------------------------------------------------------
# Entry point 
# -----------------------------------------------------------------------------

def main():
    filename = datetime.now().strftime("%d-%m-%Y") + ".txt"
    log_path = "./store/logs/orchistrator/"

    if not os.path.exists(log_path):
        os.makedirs(log_path)

    logging.basicConfig(filename=log_path + filename, level=logging.INFO)
    CLI()


if __name__ == "__main__":
    main()
