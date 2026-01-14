# Gmail to Google Sheets Automation

## Author
**Akshat Negi**

---

## 📐 Architecture Diagram

[Gmail Inbox]  
   ↓ Gmail API  
[Python Script]  
   ↓ Sheets API  
[Google Sheet]

---

## 🔑 OAuth Flow
We use **OAuth 2.0 Installed App Flow**.  
User grants access via Google consent screen.  
Tokens are stored locally and reused securely.

---

## 🧠 State Persistence (Critical)
State is stored in `state.json`, which keeps processed Gmail message IDs.

### Why this approach?
- Gmail message IDs are immutable
- Prevents duplicates even if email becomes unread again
- Simple, reliable, no DB needed

---

## 🚫 Duplicate Prevention
Before processing:
- Script checks if email ID exists in `state.json`
- If yes → skipped
- If no → processed & stored

---

## 🛠 Setup Instructions

1. Create Google Cloud Project
2. Enable Gmail API & Google Sheets API
3. Create OAuth Client (Desktop App)
4. Download `credentials.json` into `/credentials`
5. Create Google Sheet & copy Sheet ID
6. Run:

```bash
pip install -r requirements.txt
python src/main.py
