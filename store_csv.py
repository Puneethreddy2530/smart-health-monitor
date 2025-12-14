#!/usr/bin/env python3
"""
store_csv.py - Enhanced with Emotion Detection
Reads JSON from Arduino and stores to health_data.csv
"""
import serial
import serial.tools.list_ports
import csv
import json
import time
import os
import argparse
from datetime import datetime

CSV_FILE = 'health_data.csv'
CSV_FIELDS = ['iso_ts','mq135','roomTemp','humidity','objectTemp','ambientTemp',
              'bpm','spo2','fsrForce','soundLevel','flexBend','emotion','emergency']

def list_ports():
    return [p.device for p in serial.tools.list_ports.comports()]

def open_serial(port, baud):
    while True:
        try:
            ser = serial.Serial(port, baud, timeout=2)
            print(f'✓ Opened {port} @ {baud}')
            time.sleep(2)
            return ser
        except Exception as e:
            print(f'✗ Error: {e}')
            print(f'Available ports: {list_ports()}')
            print('Retrying in 5s...')
            time.sleep(5)

def write_csv(data):
    file_exists = os.path.exists(CSV_FILE)
    with open(CSV_FILE, 'a', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS)
        if not file_exists:
            writer.writeheader()
        
        row = {'iso_ts': datetime.utcnow().isoformat() + 'Z'}
        for fld in CSV_FIELDS[1:]:
            row[fld] = data.get(fld, "")
        writer.writerow(row)

def parse_and_store(line):
    line = line.strip()
    if not line:
        return
    
    try:
        obj = json.loads(line)
    except:
        start = line.find('{')
        end = line.rfind('}')
        if start != -1 and end != -1:
            try:
                obj = json.loads(line[start:end+1])
            except:
                return
        else:
            return
    
    if 'status' in obj:
        print(f"[STATUS] {obj['status']}")
        return
    
    write_csv(obj)
    emotion_icon = {"calm": "😌", "anxious": "😰", "stressed": "😓", "panic": "🚨"}.get(obj.get('emotion'), "❓")
    print(f"{emotion_icon} BPM:{obj.get('bpm','-')} SpO2:{obj.get('spo2','-')} Emotion:{obj.get('emotion','-')} Emergency:{obj.get('emergency','-')}")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--port', default=None)
    parser.add_argument('--baud', type=int, default=9600)
    args = parser.parse_args()
    
    port = args.port
    if not port:
        ports = list_ports()
        if not ports:
            print('No serial ports detected!')
            return
        port = ports[0]
        print(f'Auto-selected: {port}')
    
    ser = open_serial(port, args.baud)
    
    try:
        while True:
            try:
                raw = ser.readline().decode('utf-8', errors='ignore')
                if raw:
                    parse_and_store(raw)
            except KeyboardInterrupt:
                print('\n⏹ Stopped')
                break
            except serial.SerialException as se:
                print(f'Serial error: {se}')
                ser.close()
                ser = open_serial(port, args.baud)
            except Exception as e:
                print(f'Error: {e}')
                time.sleep(0.5)
    finally:
        ser.close()

if __name__ == '__main__':
    main()