
import nuke
import json
import os
import tempfile

# --------------------------------
# SETTINGS
# --------------------------------

tracker = nuke.selectedNode()

columns = 31

cache_path = os.path.join(
    tempfile.gettempdir(),
    'nuke_bbox_cache.json'
)

# --------------------------------
# LOAD CACHE
# --------------------------------

with open(cache_path, 'r') as f:
    alpha_cache = json.load(f)

# --------------------------------
# WRITE TRACKER POINTS
# --------------------------------

tracks = tracker['tracks']

current_frame = nuke.frame()

for frame, bounds in sorted(alpha_cache.items()):

    if bounds is None:
        continue

    frame = int(frame)

    left = bounds['left']
    top = bounds['top']
    right = bounds['right']
    bottom = bounds['bottom']

    # Point 1 - Top Left
    tracks.setValueAt(left, frame, columns * 0 + 2)
    tracks.setValueAt(top, frame, columns * 0 + 3)

    # Point 2 - Top Right
    tracks.setValueAt(right, frame, columns * 1 + 2)
    tracks.setValueAt(top, frame, columns * 1 + 3)

    # Point 3 - Bottom Right
    tracks.setValueAt(right, frame, columns * 2 + 2)
    tracks.setValueAt(bottom, frame, columns * 2 + 3)

    # Point 4 - Bottom Left
    tracks.setValueAt(left, frame, columns * 3 + 2)
    tracks.setValueAt(bottom, frame, columns * 3 + 3)

    print("Written frame:", frame)

# --------------------------------
# FINISH
# --------------------------------

nuke.frame(current_frame)

print("--------------------------------")
print("TRACKER POPULATION COMPLETE")
print("Frames written:", len(alpha_cache))
print("--------------------------------")
