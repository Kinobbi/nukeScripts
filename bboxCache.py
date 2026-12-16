
import nuke
import json
import os
import tempfile
from PySide2 import QtCore

tracker = nuke.selectedNode()

first_frame = int(nuke.root()['first_frame'].value())
last_frame = int(nuke.root()['last_frame'].value())

current_frame = nuke.frame()

alpha_cache = {}

frame = first_frame

def process_next_frame():

    global frame

    if frame > last_frame:

        # Save cache
        cache_path = os.path.join(
            tempfile.gettempdir(),
            'nuke_bbox_cache.json'
        )

        with open(cache_path, 'w') as f:
            json.dump(alpha_cache, f, indent=4)

        nuke.frame(current_frame)

        timer.stop()

        print("--------------------------------")
        print("ANALYSIS COMPLETE")
        print("Frames cached:", len(alpha_cache))
        print("Cache:", cache_path)
        print("--------------------------------")

        return

    # Change timeline frame
    nuke.frame(frame)

    # Read bounding box after frame update
    bbox = tracker.bbox()

    alpha_cache[frame] = {
        'left': bbox.x(),
        'top': bbox.y(),
        'right': bbox.x() + bbox.w(),
        'bottom': bbox.y() + bbox.h()
    }

    print("Cached frame:", frame, alpha_cache[frame])

    frame += 1


# Process one frame every 100 milliseconds
timer = QtCore.QTimer()
timer.timeout.connect(process_next_frame)
timer.start(100)

print("Started asynchronous bounding-box analysis.")
