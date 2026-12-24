"""Entry program: emit the golf card drawn by make_card.py.

The card (card.png, 1024x1024) shows Toga Xhu's round: 7 holes solved,
the byte count of each program in programs/, and the 1,450-byte total.
"""
import os, shutil

here = os.path.dirname(os.path.abspath(__file__))
os.makedirs('/output', exist_ok=True)
shutil.copyfile(os.path.join(here, 'card.png'), '/output/entry.png')
