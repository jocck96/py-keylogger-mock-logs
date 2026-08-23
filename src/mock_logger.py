import time

def simulate_key_logging():
    print("[MOCK KEYLOGGER INITIALIZED] - FOR EDUCATIONAL USE ONLY")
    print("Capturing keystrokes simulated in memory buffer...")
    keystrokes = ["H", "e", "l", "l", "o", " ", "W", "o", "r", "l", "d"]
    for char in keystrokes:
        time.sleep(0.2)
        print(f"Logged keystroke: '{char}' at {time.time()}")
    print("Simulation complete. Log file written to mock_log.txt")

if __name__ == "__main__":
    simulate_key_logging()
