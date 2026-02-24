import json
import os

class ConfigReader:

    @staticmethod
    def read_config():
        project_root = os.path.dirname(os.path.dirname(__file__))
        config_path = os.path.join(project_root, "config", "config.json")

        with open(config_path, "r") as file:
            return json.load(file)