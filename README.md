# 🫀 Smart Health Monitor

<div align="center">

![GitHub](https://img.shields.io/badge/License-MIT-blue.svg)
![Python](https://img.shields.io/badge/Python-3.8+-green.svg)
![Flask](https://img.shields.io/badge/Flask-3.0.0-lightgrey.svg)
![Arduino](https://img.shields.io/badge/Arduino-Compatible-00979D.svg)

**An AI-powered real-time health monitoring system with emotion detection and emergency alerts**

[Features](#-features) • [Hardware](#%EF%B8%8F-hardware-components) • [Setup](#-installation) • [Usage](#-usage) • [API](#-api-endpoints)

</div>

---

## 📋 Overview

Smart Health Monitor is an advanced IoT-based health monitoring system that tracks vital signs, environmental conditions, and stress indicators in real-time. Using machine learning-based emotion detection, it can identify emotional states (calm, anxious, stressed, panic) and trigger emergency alerts when critical conditions are detected.

### 🎯 Key Highlights

- **Real-time Monitoring**: Live streaming of 10+ vital and environmental parameters
- **Emotion Detection**: AI-powered emotional state classification using sensor fusion
- **Emergency Alerts**: Automatic detection and notification of panic/emergency situations
- **AI Chatbot**: Interactive health assistant powered by OpenRouter API
- **Calming Suggestions**: Personalized breathing exercises and music recommendations
- **Beautiful UI**: Modern, responsive web interface with real-time updates
- **Data Logging**: CSV-based storage for historical analysis

---

## ✨ Features

### 🩺 Health Monitoring
- ❤️ **Heart Rate (BPM)**: Continuous pulse monitoring
- 🫁 **Blood Oxygen (SpO2)**: Real-time oxygen saturation levels
- 🌡️ **Body Temperature**: Non-contact infrared temperature sensing
- 📊 **Statistical Analysis**: Mean, median, min/max calculations

### 🧠 Emotion & Stress Detection
- 🎭 **4 Emotion States**: Calm, Anxious, Stressed, Panic
- 🤖 **AI Classification**: Multi-sensor fusion for accurate emotion detection
- ✊ **Grip Force**: FSR-based hand pressure measurement
- 🔊 **Sound Level**: Ambient noise monitoring
- 🖐️ **Hand Tremor**: Flex sensor for tremor detection

### 🌍 Environmental Monitoring
- 🌡️ **Room Temperature**: DHT11/DHT22 sensor
- 💧 **Humidity**: Relative humidity percentage
- 🌫️ **Air Quality**: MQ-135 gas sensor (CO2, smoke, ammonia)

### 🚨 Emergency Response
- ⚠️ **Auto-Detection**: Triggers on panic state with high BPM
- 🎵 **Calming Interventions**: Music and breathing exercise suggestions
- 🔔 **Modal Alerts**: Visual and interactive emergency notifications
- ⏱️ **Cooldown Timer**: 5-minute interval between emergency triggers

### 💬 AI Health Assistant
- 🤖 **Chatbot Integration**: Powered by Mistral-7B-Instruct
- 💡 **Contextual Advice**: Personalized suggestions based on current vitals
- 🗨️ **Natural Conversation**: Ask questions about your health data

---

## 🛠️ Hardware Components

### 📟 Microcontroller
- **Arduino Uno/Mega/ESP32** - Main processing unit

### 🔬 Vital Sign Sensors
| Sensor | Purpose | Parameters |
|--------|---------|------------|
| **MAX30100/MAX30102** | Pulse oximeter | Heart rate (BPM), SpO2 (%) |
| **MLX90614** | IR temperature sensor | Body temp (°C), Ambient temp (°C) |

### 🌡️ Environmental Sensors
| Sensor | Purpose | Parameters |
|--------|---------|------------|
| **DHT11/DHT22** | Temperature & Humidity | Room temp (°C), Humidity (%) |
| **MQ-135** | Air quality sensor | Gas concentration (PPM) |

### 🧠 Stress Detection Sensors
| Sensor | Purpose | Parameters |
|--------|---------|------------|
| **FSR (Force Sensitive Resistor)** | Grip pressure | Force (0-100) |
| **KY-038/LM393 Sound Sensor** | Ambient noise | Sound level (0-100) |
| **Flex Sensor** | Hand tremor detection | Bend angle (°) |

### 🔌 Additional Components
- Breadboard & jumper wires
- 10kΩ resistors (for flex sensor)
- USB cable (Arduino to PC)
- Power supply (5V/3.3V)

### 📐 Circuit Diagram (Example Pins)
```
Arduino Uno Pin Configuration:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
MAX30100/MAX30102  → SDA: A4, SCL: A5 (I2C)
MLX90614           → SDA: A4, SCL: A5 (I2C - shared)
DHT11/DHT22        → Data: D2
MQ-135             → Analog: A0
FSR                → Analog: A1
Sound Sensor       → Analog: A2
Flex Sensor        → Analog: A3
```

> **Note**: Actual pin assignments may vary. Refer to your Arduino code for exact wiring.

---

## 💻 Software Requirements

### Python Environment
- Python 3.8 or higher
- pip package manager

### Required Libraries
```bash
flask==3.0.0
flask-cors==4.0.0
pyserial==3.5
requests==2.32.5
```

### Arduino Libraries
- Adafruit MAX30105
- Adafruit MLX90614
- DHT sensor library
- ArduinoJson

---

## 🚀 Installation

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/Puneethreddy2530/smart-health-monitor.git
cd smart-health-monitor
```

### 2️⃣ Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 3️⃣ Upload Arduino Code
1. Open your Arduino sketch in Arduino IDE
2. Install required libraries via Library Manager
3. Connect Arduino via USB
4. Select correct board and port
5. Upload the code

### 4️⃣ Set Up OpenRouter API (Optional)
For AI chatbot functionality:
```bash
# Set environment variable (Windows)
$env:OPENROUTER_API_KEY = "your-api-key-here"

# Or Linux/Mac
export OPENROUTER_API_KEY="your-api-key-here"
```
> Get your free API key at [OpenRouter.ai](https://openrouter.ai/)

---

## 📖 Usage

### Starting the System

#### 1. Start Arduino Data Collection
```bash
# Auto-detect serial port
python store_csv.py

# Specify port manually
python store_csv.py --port COM3 --baud 9600
```

#### 2. Launch Flask Web Server
```bash
python app.py
```

#### 3. Access Web Interface
Open browser and navigate to:
```
http://localhost:5000
```

### Testing Without Hardware

Use the simulation script to generate test data:
```bash
python test_data.py
```

### API Testing

Test the OpenRouter API connection:
```bash
python test_api.py
```

---

## 🌐 API Endpoints

### Data Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Main dashboard (HTML) |
| `/data` | GET | Latest sensor readings (JSON) |
| `/history?limit=N` | GET | Last N records (default: 50) |
| `/summary` | GET | Statistical summary of all data |
| `/stream` | GET | Server-Sent Events (SSE) real-time stream |

### Interactive Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/chat` | POST | AI chatbot conversation |
| `/emergency_status` | GET | Check emergency state |
| `/dismiss_emergency` | POST | Dismiss emergency alert |
| `/get_calming_suggestion` | GET | Get calming music/breathing exercise |

### Example API Calls

#### Get Latest Data
```bash
curl http://localhost:5000/data
```

**Response:**
```json
{
  "iso_ts": "2025-12-14T10:30:45Z",
  "mq135": 185,
  "roomTemp": 26.5,
  "humidity": 45.2,
  "objectTemp": 36.8,
  "ambientTemp": 25.3,
  "bpm": 75,
  "spo2": 98.5,
  "fsrForce": 25,
  "soundLevel": 35,
  "flexBend": 20,
  "emotion": "calm",
  "emergency": false
}
```

#### Chat with AI Assistant
```bash
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "My heart rate is high, what should I do?"}'
```

---

## 📊 Data Format

### CSV Structure
```csv
iso_ts,mq135,roomTemp,humidity,objectTemp,ambientTemp,bpm,spo2,fsrForce,soundLevel,flexBend,emotion,emergency
2025-12-14T10:30:45Z,185,26.5,45.2,36.8,25.3,75,98.5,25,35,20,calm,false
```

### Emotion Classification Logic
```python
Calm:     BPM < 90,  Low stress indicators
Anxious:  BPM 90-100, Moderate stress
Stressed: BPM 100-110, High stress indicators
Panic:    BPM > 110, Very high stress → Triggers emergency
```

---

## 🎨 Screenshots

### Dashboard
- Real-time vital signs display
- Emotion state visualization with emoji
- Environmental monitoring cards
- Stress indicator gauges

### Emergency Alert
- Full-screen modal with calming colors
- Breathing exercise guidance
- Music recommendations
- Dismiss button

### AI Chatbot
- Interactive chat interface
- Context-aware health advice
- Real-time responses

---

## 🗂️ Project Structure

```
smart-health-monitor/
├── app.py                  # Flask web server
├── store_csv.py           # Arduino serial data collector
├── test_data.py           # Simulation script
├── test_api.py            # API testing utility
├── requirements.txt       # Python dependencies
├── health_data.csv        # Sensor data storage
├── health_data.jsonl      # JSON logs (optional)
├── templates/
│   └── index.html         # Web dashboard UI
└── README.md              # This file
```

---

## 🔧 Configuration

### Serial Port Settings
Edit `store_csv.py`:
```python
DEFAULT_PORT = 'COM3'  # Windows
# DEFAULT_PORT = '/dev/ttyUSB0'  # Linux
# DEFAULT_PORT = '/dev/cu.usbmodem14101'  # Mac
BAUD_RATE = 9600
```

### Emergency Detection Threshold
Edit `app.py`:
```python
EMERGENCY_COOLDOWN = 300  # seconds (5 minutes)
```

---

## 🐛 Troubleshooting

### ❌ "No serial ports detected"
- Check USB cable connection
- Install Arduino drivers
- Verify Arduino is powered on

### ❌ "ModuleNotFoundError: pyserial"
```bash
pip install pyserial
```

### ❌ Chatbot not responding
- Verify OpenRouter API key is set
- Check internet connection
- Run `python test_api.py` to diagnose

### ❌ Data not updating in browser
- Check if `store_csv.py` is running
- Verify `health_data.csv` is being written
- Clear browser cache and reload

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Puneeth Reddy**
- GitHub: [@Puneethreddy2530](https://github.com/Puneethreddy2530)

---

## 🙏 Acknowledgments

- [Flask](https://flask.palletsprojects.com/) - Web framework
- [OpenRouter](https://openrouter.ai/) - AI API provider
- [Arduino](https://www.arduino.cc/) - Hardware platform
- [Adafruit](https://www.adafruit.com/) - Sensor libraries

---

## 📞 Support

If you encounter any issues or have questions:
- Open an [Issue](https://github.com/Puneethreddy2530/smart-health-monitor/issues)
- Check [Troubleshooting](#-troubleshooting) section
- Review existing documentation

---

<div align="center">

**⭐ Star this repo if you found it helpful!**

Made with ❤️ for better health monitoring

</div>
