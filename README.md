```
    ╔═══════════════════════════════════════════════════════════════╗
    ║                                                               ║
    ║     ╔═══════════════════════════════════════════════════╗     ║
    ║     ║   🤖  A G E N T I C A I - Task Priority Agent    ║     ║
    ║     ║                                                   ║     ║
    ║     ║     Powered by Google Gemini 2.5 Flash          ║     ║
    ║     ║     Intelligent Task Categorization              ║     ║
    ║     ╚═══════════════════════════════════════════════════╝     ║
    ║                                                               ║
    ╚═══════════════════════════════════════════════════════════════╝
```

# 🤖 AgenticAI - Intelligent Task Priority Planning Agent

> An AI-powered task management system that intelligently categorizes and prioritizes your tasks using Google's advanced Gemini 2.5 Flash model.

## 🌟 Overview

AgenticAI is a sophisticated task planning agent that leverages cutting-edge generative AI to automatically analyze and prioritize your tasks. Simply provide a list of tasks, and the agent intelligently categorizes them into **High Priority**, **Medium Priority**, and **Low Priority** buckets based on urgency and importance.

## ✨ Key Features

- **🧠 AI-Powered Analysis**: Uses Google Gemini 2.5 Flash, a state-of-the-art language model for intelligent task categorization
- **⚡ Lightning-Fast Processing**: Instant task analysis and priority assignment
- **🔐 Secure API Management**: Environment-based API key management using dotenv for security
- **📋 Simple File-Based Input**: Process tasks directly from text files
- **🎯 Smart Categorization**: Intelligently groups tasks by priority level using natural language understanding
- **🔄 Error Handling**: Robust exception handling for seamless operation

---

## 📊 How It Works

```
┌─────────────────────────────────────────────────────────────────┐
│                     AgenticAI Workflow                          │
└─────────────────────────────────────────────────────────────────┘

   📝 tasks.txt              🔄 Processing              ✅ Output
   ┌──────────────┐       ┌─────────────────┐      ┌──────────────┐
   │ Task List    │──────→│  Read & Parse   │─────→│  High Prio   │
   │ - Task 1     │       │                 │      │  - Task 1    │
   │ - Task 2     │       │  Gemini 2.5     │      │  - Task 2    │
   │ - Task 3     │──────→│  Flash API      │─────→│ Mid Prio     │
   └──────────────┘       │  Categorize     │      │  - Task 3    │
                          └─────────────────┘      │ Low Prio     │
                                 ▲                 │  - Task 4    │
                                 │                 └──────────────┘
                          🔑 API Key (.env)
```

---

## 🛠️ Technology Stack

| Component | Technology | Purpose | Version |
|-----------|-----------|---------|---------|
| **Language** | Python 3.x | Core application | 3.8+ |
| **AI Model** | 🤖 Google Gemini 2.5 Flash | Task analysis & categorization | Latest |
| **API Client** | `google-genai` | Communication with Gemini API | ✓ |
| **Environment Management** | `python-dotenv` | Secure API key management | ✓ |

## 📦 Requirements

- Python 3.8 or higher
- Google Gemini API credentials
- Required packages:
  - `google-genai` - Google's Generative AI Python SDK
  - `python-dotenv` - Environment variable management

---

## 🚀 Quick Start

### 1. Clone & Setup

```bash
git clone <repository-url>
cd Agenticai
```

### 2. Install Dependencies

```bash
pip install google-genai python-dotenv
```

### 3. Configure API Key

Create a `.env` file in the project root:

```env
GEN_API_KEY=your_google_gemini_api_key_here
```

> Get your API key from [Google AI Studio](https://makersuite.google.com/app/apikey)

### 4. Run the Agent

```bash
python ai-agent.py
```

## 📝 Usage

### Input Format

Edit `tasks.txt` and add your tasks, one per line:

```
Buy groceries from the supermarket
Fix critical bug in production server
Reply to John's email about the meeting
Submit tax returns before deadline
Watch a new movie on Netflix
```

### Execution

```bash
python ai-agent.py
```

### Example Output

```
 Task Summary 

------------------------------
High Priority:
- Fix critical bug in production server
- Submit tax returns before deadline
- Deploy hotfix for payment gateway failure
- Respond to customer complaint about data loss
- Renew car insurance before it expires

Medium Priority:
- Schedule dentist appointment
- Prepare presentation for tomorrow's client meeting
- Update project documentation
- Call mom on her birthday

Low Priority:
- Buy groceries from the supermarket
- Reply to John's email about the meeting
- Watch a new movie on Netflix
- Read a book this weekend
- Learn a new recipe to try this weekend
- Clean the house
------------------------------
```

## 🔍 How It Works - Deep Dive

```
┌─────────────────────────────────────────────────────────────────────┐
│                    AgenticAI Processing Pipeline                    │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  📂 Input           🔄 Process          🧠 AI Magic     ✨ Output   │
│  ──────             ────────             ─────────      ──────     │
│                                                                     │
│  tasks.txt  ──→  read_tasks()  ──→  Gemini API  ──→  Categorized  │
│                                   (2.5 Flash)      Priority List   │
│                                                                     │
│                                    ↑          ↓                    │
│                                  Authentication                    │
│                                  (API Key)                         │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Architecture Breakdown

```
┌─────────────────────────┐
│   📝 Task Manager       │
├─────────────────────────┤
│ • File Reader           │
│ • Task Parser           │
│ • Input Validator       │
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│   🤖 AI Engine          │
├─────────────────────────┤
│ • Prompt Builder        │
│ • Gemini 2.5 Flash      │
│ • Response Handler      │
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│   📊 Output Formatter   │
├─────────────────────────┤
│ • Priority Buckets      │
│ • Text Formatting       │
│ • Display Manager       │
└─────────────────────────┘
```

## Code Structure

```
ai-agent.py
├── Imports & Configuration
├── read_tasks()           # 📂 File I/O - Reads tasks.txt
├── summarize_tasks()      # 🤖 AI Processing - Calls Gemini API
└── main block             # 🎯 Orchestration - Runs the pipeline
```

## 🛡️ Security Best Practices

- ✅ API keys stored in `.env` (never committed to git)
- ✅ Environment variables loaded via dotenv
- ✅ No hardcoded credentials
- ✅ Add `.env` to `.gitignore` for security

### Example `.env` File

```env
GEN_API_KEY=your_google_gemini_api_key_here
```

---

## 🤖 Why Gemini 2.5 Flash?

```
╔════════════════════════════════════════════════════════════╗
║          Gemini 2.5 Flash Advantages                      ║
╠════════════════════════════════════════════════════════════╣
║  ⚡ Ultra-Fast Inference    → Sub-second responses         ║
║  🧠 Smart Context          → Accurately priorities tasks   ║
║  💰 Cost-Effective         → Best performance/$ ratio      ║
║  ✅ Production-Ready       → Battle-tested by Google       ║
║  🔒 Secure & Reliable      → Enterprise-grade security    ║
║  📈 Continuously Improved   → Latest AI capabilities      ║
╚════════════════════════════════════════════════════════════╝
```

---

## 🚀 Advanced Features

- **Smart Priority Detection**: Uses natural language understanding to assess task urgency
- **Context-Aware Analysis**: Understands implicit urgency from task descriptions
- **Error Resilience**: Gracefully handles API errors and network issues
- **Formatted Output**: Easy-to-read, well-organized task categorization
- **Extensible Design**: Easy to modify prompt for different categorization schemes

---

## 📊 Project Status & Badges

```
╔═══════════════════════════════════════════════════════════╗
║  Status: ✅ Active & Maintained                           ║
║  Python: 🐍 3.8+                                          ║
║  License: 📄 MIT                                          ║
║  AI Engine: 🤖 Google Gemini 2.5 Flash                   ║
║  Last Updated: 📅 March 31, 2026                         ║
╚═══════════════════════════════════════════════════════════╝
```

---

## 🎯 Use Cases

- ✨ **Personal Task Management**: Organize daily tasks by priority
- 📊 **Team Workflow**: Prioritize team workload and sprints
- 🏢 **Project Management**: Categorize project tasks and deadlines
- 📋 **Time Management**: Efficiently allocate time based on priority
- 🎓 **Academic Planning**: Organize study tasks and assignments
- 🐛 **Bug Triage**: Categorize reported bugs efficiently

---

## 🔧 Future Enhancements

```
Planned Features:
├── 📱 Web UI Dashboard
├── 🔔 Priority Notifications  
├── 💾 Task History & Analytics
├── 👥 Multi-user Support
├── 🎨 Custom Priority Schemes
├── 📧 Email Integration
├── 🔄 Recurring Task Support
└── 📊 Performance Metrics
```

---

## 💡 Tips & Tricks

- **Pro Tip**: Use detailed task descriptions for better AI categorization
- **Performance**: First run may take 1-2 seconds due to API latency
- **Customization**: Modify the prompt in `summarize_tasks()` for different categorization criteria
- **Batch Processing**: Process multiple task lists sequentially

---

## ❓ Troubleshooting

| Issue | Solution |
|-------|----------|
| **API Key Error** | Verify `.env` file exists and `GEN_API_KEY` is set |
| **Import Error** | Run `pip install google-genai python-dotenv` |
| **Slow Response** | Check internet connection and API quota |
| **Empty Tasks** | Ensure `tasks.txt` has at least one task per line |

---

## 📝 License & Contributing

This project is open-source and welcomes contributions! Feel free to submit issues, fork the repository, and create pull requests.

---

## 👨‍💻 Author

**Created with ❤️ & powered by Google Gemini AI**

---

## 📧 Support & Questions

For issues, feature requests, or questions, please open an issue on the repository.

```
╔═══════════════════════════════════════════════════════════╗
║                 Built with 🤖 & 💻                        ║
║            AgenticAI - Task Priority Agent               ║
║           Intelligent Task Planning at Scale             ║
╚═══════════════════════════════════════════════════════════╝
```

## 🔧 Error Handling

The agent includes comprehensive error handling:

```python
try:
    response = client.models.generate_content(...)
except Exception as e:
    print(f"API Error: {e}")
```

This ensures graceful degradation if the API is unavailable.

## 💡 Example Workflow

```
Input Tasks:
- Buy groceries
- Fix production bug
- Watch movie
- Submit tax returns

↓ AgenticAI Processing

Output Priorities:
HIGH: Fix production bug, Submit tax returns
MEDIUM: Buy groceries
LOW: Watch movie
```

## 🚀 Future Enhancements

- 🔄 Multi-format input support (CSV, JSON, API endpoints)
- 💾 Task persistence with database storage
- 📊 Priority analytics and reporting
- 🔔 Notification system for high-priority tasks
- 🌐 Web interface dashboard
- 📱 Mobile app integration

## 📄 License

This project is open source and available under the MIT License.

## 🤖 Built With ❤️

Powered by [Google Gemini AI](https://deepmind.google/technologies/gemini/) and Python

---

**Ready to prioritize smarter? Try AgenticAI today! 🚀**
