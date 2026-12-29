"""Brulee shell pancakes, one line."""
import os
line = "2 cups flour to 1½ cups buttermilk, 2 tsp baking powder, ½ tsp soda, 1 egg; rest 10 min, 190°C pan, dust the wet top with sugar, flip when bubbles stay open: it sets into a brûlée shell."
path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
with open(path, "w", encoding="utf-8") as f:
    f.write(line + "\n")
