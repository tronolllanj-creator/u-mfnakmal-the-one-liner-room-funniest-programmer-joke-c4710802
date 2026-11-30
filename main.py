# one-liner-room: one funny programmer joke, written to entry.txt.
import os

joke = "Tests passed on the first try which usually means I accidentally deleted the entire test suite."
out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, 'entry.txt'), 'w', encoding='utf-8', newline='') as f:
    f.write(joke)
