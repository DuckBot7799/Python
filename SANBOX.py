from time import sleep

def numbers():
    x = 0
    while True:
        x += 1          # Actually increment x
        yield x         # Yield the updated value
        if x == 100:    # Now this will eventually be True
            break

for x in numbers():
    print(x)
    sleep(0.01)         # Optional: pauses slightly between prints
