
import nuke
import json
import os
import tempfile
from PySide2 import QtCore

# --------------------------------
# SETTINGS
# --------------------------------

tracker = nuke.selectedNode()

first_frame = int(nuke.root()['first_frame'].value())
last_frame = int(nuke.root()['last_frame'].value())

current_frame = nuke.frame()

cache_path = os.path.join(
    tempfile.gettempdir(),
    'nuke_bbox_cache.json'
)

alpha_cache = {}

frame = first_frame

# --------------------------------
# CAPTURE BOUNDING BOX
# --------------------------------

def capture_bbox(f):

    global frame

    try:

        bbox = tracker.bbox()

        alpha_cache[f] = {
            'left': bbox.x(),
            'top': bbox.y(),
            'right': bbox.x() + bbox.w(),
            'bottom': bbox.y() + bbox.h()
        }

        print("Cached frame:", f, alpha_cache[f])

    except Exception as e:

        print("Error on frame:", f, e)

    frame = f + 1


# --------------------------------
# PROCESS NEXT FRAME
# --------------------------------

def process_next_frame():

    global frame

    if frame > last_frame:

        with open(cache_path, 'w') as f:
            json.dump(alpha_cache, f, indent=4)

        nuke.frame(current_frame)

        timer.stop()

        print("--------------------------------")
        print("ANALYSIS COMPLETE")
        print("Frames cached:", len(alpha_cache))
        print("Cache location:", cache_path)
        print("--------------------------------")

        return

    # Change timeline frame
    nuke.frame(frame)

    # Wait for Nuke to update its image evaluation
    QtCore.QTimer.singleShot(
        100,
        lambda f=frame: capture_bbox(f)
    )


# --------------------------------
# START ANALYSIS
# --------------------------------

timer = QtCore.QTimer()
timer.timeout.connect(process_next_frame)
timer.start(100)

print("--------------------------------")
print("STARTING BOUNDING BOX ANALYSIS")
print("First frame:", first_frame)
print("Last frame:", last_frame)
print("--------------------------------")
