# Program wypisuje krotkę w kolejności oryginalnej oraz odwrotnej.
t = (10, 20, 30, 40, 50)
print("Tuple:", ",".join(map(str, t)))
print("Reverse order:", ",".join(map(str, t[::-1])))
