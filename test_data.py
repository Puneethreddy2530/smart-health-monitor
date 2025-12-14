#!/usr/bin/env python3
import csv, time, random, os

CSV_FILE = 'health_data.csv'

# --- 1. UPDATE THE FIELDS LIST ---
# Add all the new fields your Arduino is sending
FIELDS = [
    'iso_ts', 'mq135', 'roomTemp', 'humidity', 'objectTemp', 'ambientTemp',
    'bpm', 'spo2', 'fsrForce', 'soundLevel', 'flexBend', 'emotion', 'emergency'
]
# --- END UPDATE ---


def append_row():
    
    # --- 2. UPDATE THE ROW GENERATION ---
    # We will make the simulation smarter.
    
    # First, determine a random emotion. Let's make 'calm' more likely.
    emotion_state = random.choice(['calm', 'calm', 'calm', 'calm', 'anxious', 'stressed', 'panic'])
    
    # Next, set sensor values based on that emotion
    if emotion_state == 'panic':
        bpm_val = round(random.uniform(110, 140), 2)
        fsr_val = random.randint(70, 100)
        sound_val = random.randint(60, 100)
        flex_val = random.randint(50, 90)
        emergency_val = 'true' # Panic triggers emergency
        
    elif emotion_state == 'stressed':
        bpm_val = round(random.uniform(90, 115), 2)
        fsr_val = random.randint(40, 80)
        sound_val = random.randint(30, 70)
        flex_val = random.randint(30, 60)
        emergency_val = 'false'
        
    else: # 'calm' or 'anxious'
        bpm_val = round(random.uniform(60, 85), 2)
        fsr_val = random.randint(5, 30)
        sound_val = random.randint(10, 40)
        flex_val = random.randint(10, 40)
        emergency_val = 'false'

    row = {
        'iso_ts': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
        'mq135': random.randint(80, 250),
        'roomTemp': round(random.uniform(24, 30), 2),
        'humidity': round(random.uniform(35, 70), 2),
        'objectTemp': round(random.uniform(35.5, 37.5), 2),
        'ambientTemp': round(random.uniform(24, 30), 2),
        'bpm': bpm_val,
        'spo2': round(random.uniform(92, 99), 2),
        'fsrForce': fsr_val,
        'soundLevel': sound_val,
        'flexBend': flex_val,
        'emotion': emotion_state,
        'emergency': emergency_val
    }
    # --- END UPDATE ---
    
    exists = os.path.exists(CSV_FILE)
    with open(CSV_FILE, 'a', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if not exists:
            w.writeheader()
        w.writerow(row)
        
    # Updated print statement
    emotion_icon = {"calm": "😌", "anxious": "😰", "stressed": "😓", "panic": "🚨"}.get(emotion_state, "❓")
    print(f"{emotion_icon} WROTE: BPM:{bpm_val} Emotion:{emotion_state} Emergency:{emergency_val}")


if __name__ == '__main__':
    while True:
        append_row()
        time.sleep(2)