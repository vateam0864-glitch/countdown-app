import time

def countdown(start=20):
    for i in range(start, 0, -1):
        print(f"Countdown: {i}")
        time.sleep(1)
    print("Done!")

if __name__ == "__main__":
    countdown()
