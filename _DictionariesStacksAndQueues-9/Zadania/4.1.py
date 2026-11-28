# Zadanie 9/4.1: Podstawowy przykład działania kolejki FIFO (queue.Queue).
# Elementy dodane przez put() są pobierane przez get() w tej samej kolejności, w jakiej przyszły.
import queue

q = queue.Queue()
q.put("Task 1")
q.put("Task 2")
q.put("Task 3")

while not q.empty():
    print("Processing:", q.get())
