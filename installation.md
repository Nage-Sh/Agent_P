## ⚙️ Installation Guide

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Nage-Sh/Agent_P.git
```

---

### 2️⃣ Navigate to the Project Directory

```bash
cd Agent_P
```

---

## 🐍 Create the Virtual Environment

### Windows

```bash
python -m venv env
```

Activate the environment:

```bash
venv\Scripts\activate
```

---

### Linux / macOS

```bash
python -m venv env
```

Activate the environment:

```bash
source venv/bin/activate
```

---

## 📦 Install Required Dependencies

```bash
pip install -r requirements.txt
```

---

## 🌐 Install Playwright Browsers

```bash
playwright install
```

---

## 🔑 Environmental Variable Setup

Create a `.env` file in the project root directory and add:

```env
GEM_API = open_router_api_key
```

---

# 📧 Gmail API Setup

1. Create Google Cloud Project  
2. Enable Gmail API  
3. Configure OAuth  
4. Add Test Users  
5. Create OAuth Credentials  
6. Place the credentials file as:

```text
Agent_P/credentials/credentials.json
```

---

# ▶️ Running Agent P

```bash
streamlit run ui/app.py
```