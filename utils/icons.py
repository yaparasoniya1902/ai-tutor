import os

ICON_PATH = "assets/icons"

def load_icon(name):
    return os.path.join(ICON_PATH, name)