from flask import Flask, render_template, jsonify, Response, request
from flask_cors import CORS
import csv, os, time, json, requests
from statistics import mean, median, stdev
from datetime import datetime
app = Flask(__name__, template_folder='templates')
CORS(app)
CSV_FILE = 'health_data.csv'
NUM_COLS = ['mq135','roomTemp','humidity','objectTemp','ambientTemp','bpm','spo2',
            'fsrForce','soundLevel','flexBend']
ALL_FIELDS = ['iso_ts'] + NUM_COLS + ['emotion', 'emergency']
# OpenRouter API Configuration
OPENROUTER_API_KEY = os.getenv('OPENROUTER_API_KEY', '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')
OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"
OPENROUTER_HEADERS = {
    "Authorization": f"Bearer {OPENROUTER_API_KEY}",
    "HTTP-Referer": "http://localhost:5000",
    "X-Title": "Health Monitor"
}
# Emergency state tracking
emergency_active = False
last_emergency_time = 0
# --------------------
# Read latest CSV row
# --------------------
def read_latest():
    if not os.path.exists(CSV_FILE):
        return {}
    
    try:
        with open(CSV_FILE, newline='', encoding='utf-8') as f:
            reader = list(csv.DictReader(f))
            reader = [row for row in reader if any(row.values())]
            if reader:
                latest = reader[-1]
                for key in NUM_COLS:
                    try:
                        latest[key] = float(latest[key])
                    except (ValueError, TypeError):
                        latest[key] = None
                latest['iso_ts'] = latest.get('iso_ts', '')
                latest['emotion'] = latest.get('emotion', 'calm')
                # Convert emergency to boolean
                latest['emergency'] = latest.get('emergency', 'false') == 'true'
                return latest
    except Exception as e:
        print(f"Error reading CSV: {e}")
    
    return {}
# --------------------
# Read multiple rows
# --------------------
def read_rows(limit=None):
    if not os.path.exists(CSV_FILE):
        return []
    
    try:
        with open(CSV_FILE, 'r', encoding='utf-8') as f:
            rows = [row for row in csv.DictReader(f) if any(row.values())]
        if limit:
            rows = rows[-limit:]
        for r in rows:
            for c in NUM_COLS:
                try:
                    r[c] = float(r[c])
                except (ValueError, TypeError):
                    r[c] = None
        return rows
    except Exception as e:
        print(f"Error reading rows: {e}")
        return []
# --------------------
# Chatbot with OpenRouter
# --------------------
@app.route('/chat', methods=['POST'])
def chat():
    try:
        user_message = request.json.get('message', '')
        if not user_message:
            return jsonify({'reply': 'Please ask me a question!'})
        
        latest_data = read_latest()
        
        system_prompt = f"""You are a compassionate health assistant. Current patient vitals:
- Heart Rate: {latest_data.get('bpm', 'N/A')} BPM
- SpO2: {latest_data.get('spo2', 'N/A')}%
- Emotion: {latest_data.get('emotion', 'calm')}
- Body Temperature: {latest_data.get('objectTemp', 'N/A')}°C
Provide helpful, caring advice in 2-3 sentences. If vitals are concerning, suggest calming techniques."""
        payload = {
            "model": "mistralai/mistral-7b-instruct:free",
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            "max_tokens": 150
        }
        
        response = requests.post(
            OPENROUTER_API_URL, 
            headers=OPENROUTER_HEADERS, 
            json=payload, 
            timeout=20
        )
        
        if response.status_code == 200:
            result = response.json()
            bot_reply = result['choices'][0]['message']['content'].strip()
            # Clean up special tokens
            bot_reply = bot_reply.replace("<s>", "").replace("[OUT]", "").replace("</s>", "").strip()
            return jsonify({'reply': bot_reply})
        else:
            print(f"OpenRouter Error: {response.status_code} - {response.text}")
            return jsonify({'reply': 'I am having trouble connecting. Please try again.'})
            
    except Exception as e:
        print(f"Chat error: {e}")
        return jsonify({'reply': 'Sorry, I encountered an error. Please check your connection.'})
# --------------------
# Emergency Detection
# --------------------
@app.route('/emergency_status')
def emergency_status():
    global emergency_active, last_emergency_time
    latest = read_latest()
    
    # Check if emergency flag is set
    if latest.get('emergency'):
        current_time = time.time()
        # Only trigger if 5 minutes have passed since last emergency
        if current_time - last_emergency_time > 300:
            emergency_active = True
            last_emergency_time = current_time
            print(f"🚨 EMERGENCY TRIGGERED - Emotion: {latest.get('emotion')}, BPM: {latest.get('bpm')}")
    
    return jsonify({
        'active': emergency_active,
        'emotion': latest.get('emotion', 'calm'),
        'bpm': latest.get('bpm'),
        'timestamp': datetime.now().isoformat()
    })
@app.route('/dismiss_emergency', methods=['POST'])
def dismiss_emergency():
    global emergency_active
    emergency_active = False
    print("✅ Emergency dismissed by user")
    return jsonify({'success': True})
# --------------------
# Calming Suggestion
# --------------------
@app.route('/get_calming_suggestion')
def get_calming_suggestion():
    try:
        latest = read_latest()
        prompt = f"""The user is experiencing {latest.get('emotion', 'stress')} with heart rate {latest.get('bpm', 'elevated')} BPM. 
Suggest ONE calming song (well-known, soothing) and ONE breathing exercise. Keep response under 50 words."""
        
        payload = {
            "model": "mistralai/mistral-7b-instruct:free",
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 80
        }
        
        response = requests.post(
            OPENROUTER_API_URL, 
            headers=OPENROUTER_HEADERS, 
            json=payload, 
            timeout=15
        )
        
        if response.status_code == 200:
            result = response.json()
            suggestion = result['choices'][0]['message']['content'].strip()
            suggestion = suggestion.replace("<s>", "").replace("[OUT]", "").replace("</s>", "").strip()
            return jsonify({'suggestion': suggestion})
    except Exception as e:
        print(f"Calming suggestion error: {e}")
    
    # Fallback suggestion
    return jsonify({
        'suggestion': 'Try "Weightless" by Marconi Union. Breathe in for 4 seconds, hold for 7, exhale for 8.'
    })
# --------------------
# Routes
# --------------------
@app.route('/')
def index():
    return render_template('index.html', data=read_latest())
@app.route('/data')
def data():
    return jsonify(read_latest())
@app.route('/history')
def history():
    limit = int(request.args.get('limit', 50))
    rows = read_rows(limit)
    return jsonify(rows)
@app.route('/summary')
def summary():
    rows = read_rows()
    if not rows:
        return jsonify({'error': 'no data'})
    
    stats = {}
    for c in NUM_COLS:
        vals = [r[c] for r in rows if r[c] is not None]
        if not vals:
            stats[c] = None
        else:
            stats[c] = {
                'count': len(vals),
                'mean': mean(vals),
                'min': min(vals),
                'max': max(vals),
                'median': median(vals),
                'std': stdev(vals) if len(vals) > 1 else None
            }
    
    last = read_latest()
    return jsonify({'stats': stats, 'last': last})
# --------------------
# SSE Stream
# --------------------
def event_stream():
    last_mtime = 0
    while True:
        try:
            if os.path.exists(CSV_FILE):
                m = os.path.getmtime(CSV_FILE)
                if m != last_mtime:
                    last_mtime = m
                    data = read_latest()
                    yield f"data: {json.dumps(data)}\n\n"
            time.sleep(1)
        except GeneratorExit:
            break
        except Exception as e:
            print(f"SSE error: {e}")
            time.sleep(2)
@app.route('/stream')
def stream():
    return Response(event_stream(), mimetype='text/event-stream')
# --------------------
if __name__ == '__main__':
    print("=" * 60)
    print("🚀 HEALTH MONITOR SERVER STARTING")
    print("=" * 60)
    print(f"📊 CSV File: {CSV_FILE}")
    print(f"🔑 OpenRouter API: {'✅ Configured' if OPENROUTER_API_KEY else '❌ Missing'}")
    print(f"🌐 Access at: http://localhost:5000")
    print("=" * 60)
    app.run(host='0.0.0.0', port=5000, debug=True)