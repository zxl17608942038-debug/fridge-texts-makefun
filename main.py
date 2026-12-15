import os
ENTRY = "3:07am. You've opened me four times. The cake has not respawned. Also, Tuesday's leftovers are now legally a science project. — Your fridge"
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt","w",encoding="utf-8") as f:
    f.write(ENTRY+"\n")
