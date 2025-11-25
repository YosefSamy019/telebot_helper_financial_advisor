# 📘 Financial Assistant LLM — Graduation Project

An Intelligent Voice + Text Financial Tracker with LLMs, Whisper, FastAPI, Ngrok, and Telegram Integration

---

## 🧠 Overview

This project is a **smart personal finance assistant** powered by **Large Language Models**.
Users can interact through **text** or **voice messages**, and the system will:

✅ Detect whether the message contains a financial transaction
✅ Extract financial details using an LLM
✅ Auto-store them in a database
✅ Allow querying and generating insights
✅ Provide CSV export & HTML reporting
✅ Offer full Telegram bot integration
✅ Support voice-to-text using Whisper

This makes your bot function like a **fully automated financial diary**, capable of understanding human language and managing transactions intelligently.

---

## 📌 Summary

![](imgs/1.jpg)
![](imgs/2.jpg)
![](imgs/3.jpg)
![](imgs/4.jpg)
![](imgs/5.jpg)
![](imgs/6.jpg)
![](imgs/7.jpg)
![](imgs/8.jpg)

---

## 🏗️ Architecture

```
User (Text / Voice)
        │
        ▼
Telegram Bot
        │
        ▼
FastAPI Server  <── Ngrok Public URL
        │
        ▼
LLM Processing Layer
  ├─ Message Classification (add / query / other)
  ├─ JSON Extraction of Transactions
  └─ Whisper Speech-to-Text (for voice messages)
        │
        ▼
SQLite Database
        │
        ▼
Analysis Layer
  ├─ Show Entries
  ├─ Export CSV
  ├─ Generate ProfileReport (HTML)
```

---

## 🔥 Features

### **1. Text & Voice Support**

* Voice messages (.oga) are automatically downloaded → transcribed via **OpenAI Whisper**.
* Text messages are processed directly.

---

### **2. Smart Message Classification**

The LLM classifies each message into 3 categories:

| Type  | Meaning                                     |
| ----- | ------------------------------------------- |
| **1** | Add a new financial entry                   |
| **2** | Ask about previous transactions or insights |
| **3** | Irrelevant / unsupported                    |

This logic is implemented using the template:

```
1 → add entry
2 → ask question
3 → other
```

---

### **3. Automatic Transaction Extraction**

For messages like:

> "I bought a bag for 300$"

The LLM extracts **strict JSON**:

```json
[
  {
    "partner_person": null,
    "target": "bag",
    "value": -300
  }
]
```

Rules enforced:

* Always return a **list**
* Negative = user paid
* Positive = user received
* Clean and stable JSON
* No explanations allowed

---

### **4. SQLite Database Storage**

Every valid transaction is stored with fields:

* `user_id`
* `partner_person`
* `target`
* `value`
* `date`

Example stored row:

```
Date: 2025-11-25
Partner: Ahmed
Target: orange bag
Money: -140
```

---

### **5. Data Tools**

Users and admins can:

#### 📊 Show all data

Returns formatted entries

#### 📂 Export CSV

Auto-creates a `.csv` file using Pandas

#### 📝 HTML Report

Uses Pandas Profiling:

* Distribution plots
* Correlations
* Summary statistics

---

### **6. FastAPI + Ngrok Public Server**

The project launches a FastAPI server:

```
POST /generate
Headers: Authorization: Bearer <API_KEY>
```

Ngrok gives a public URL so Telegram can connect without hosting.

---

### **7. Telegram Bot Integration**

Admin users have extra controls.
Commands supported:

* `/start`
* `/help`
* `/generate_report`
* `/show_data`
* `/show_csv`

The bot uses the FastAPI endpoint for all LLM operations.

---

## 🧩 Core Modules

### LLM Module

Uses:

* **Mistral-Nemo-Instruct-2407** for text understanding
* Cached model loading (load once)
* Custom templates
* JSON extraction parser

---

### Voice Processing

Whisper base model:

```python
whisper_model = whisper.load_model("base")
```

The audio file is downloaded to a temp file → transcribed.

---

### Database Layer

Functions:

* `add_entry`
* `read_data`
* `export_data`
* `export_html_report`

---

## 🧪 Example Flow

### User:

> “I spent 300$ to buy a bag."

### Bot Process:

1. Classifies → type **1** (add entry)
2. Extraction →

   ```json
   [{"partner_person": null, "target": "bag", "value": -300}]
   ```
3. Saves to database
4. Sends success message

---

## 🚀 How to Run

### 1. Install libs

```bash
pip install transformers==4.52.4
pip install pyngrok
pip install openai-whisper
pip install fastapi uvicorn pandas pandas-profiling
```

### 2. Run notebook / script

It:

* Loads the model
* Starts FastAPI
* Opens an Ngrok tunnel
* Prints public URL

### 3. Connect telegram bot to URL

Set the webhook to the ngrok endpoint.

---

## 📎 Technologies Used

* **Python**
* **Transformers**
* **Mistral LLM**
* **OpenAI Whisper**
* **LangChain**
* **FastAPI**
* **Ngrok**
* **SQLite**
* **Pandas**
* **Pandas Profiling**
* **Telegram Bot API**

---

## 📌 Summary

This project builds a **full financial assistant ecosystem** combining:

* NLP
* Voice AI
* LLM reasoning
* Database systems
* Web APIs
* Automation tools
* Bot communication

It transforms natural human conversation into **structured, actionable financial data** — fully automatically.
