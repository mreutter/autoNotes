import sys, os
sys.path[0] = os.getcwd()

import shutil
import subprocess
import time
import logging

from datetime import datetime
from src.utils.store import store_file, store_json
logger = logging.getLogger()


PROJECT_ROOT = os.path.abspath(os.getcwd())

ALIAS_REGISTRY = {
    "lerndoku": {
        "path": "src/generator/lerndoku.py",
        "mode": "sync",
    },
    "chat_server": {
        "path": "src/chat/chat_reciever.py",
        "mode": "service",
    },
    "browser_history": {
        "path": "src/browser/browser_history_report.py",
        "mode": "sync",
    }
}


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

class Orchestrator:
    """Minimal orchestrator: start + status only."""

    def __init__(self):
        self.tasks = {}

    def start(self, alias):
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
        """Stop a running service."""
        task = self.tasks.get(alias)
        if not task:
            print("Task not found")
            return

        try:
            task.stop()
            print(f"{alias} stopped")
            timestamp = datetime.now().strftime("%H:%M:%S")
            logger.info(f"[{timestamp}] Stopped {alias}.")
        except RuntimeError as e:
            print(e)
    

    def status(self):
        for alias in ALIAS_REGISTRY:
            task = self.tasks.get(alias)
            if not task:
                print(f"{alias:12} | not started")
                continue

            alive = task.process.poll() is None
            runtime = time.time() - task.start_time
            print(f"{alias:12} | alive={alive} | {runtime:.1f}s")


def main():
    orch = Orchestrator()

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
                # Stop all residual tasks
                for t in orch.tasks:
                    orch.stop(t)
                break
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
                store_file(user_path, "summary.txt", "")
                store_json(user_path, "sources.json", [{"attachment": ""}])
                store_json(user_path, "attachments.json", [{"resource": "", "source": ""}])
                logger.info("Created empty document templates.")
            case _:
                print("Commands: start <alias>, stop <alias>, status, exit, flush")


if __name__ == "__main__":
    filename = datetime.now().strftime("%d-%m-%Y") + ".txt"
    log_path = "./store/logs/orchistrator/"

    if not os.path.exists(log_path):
        os.makedirs(log_path)

    logging.basicConfig(filename=log_path + filename, level=logging.INFO)
    main()
