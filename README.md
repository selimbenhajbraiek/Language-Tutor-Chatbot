# Language-Tutor-Chatbot


A Streamlit-based interactive **Language Tutor** that helps users practice their target language through natural conversation and receive feedback at the end of the session.  
This app uses **OpenAI GPT-4o** for intelligent dialogue and real-time feedback generation.


## Features

**Personalized Setup:**  
Before the chat starts, users provide:
- Name  
- Target language (English, French, Spanish, etc.)  
- Proficiency level (Beginner, Intermediate, Advanced)  
- Learning goal (e.g., improve vocabulary, grammar, conversation)

**Interactive Chat:**  
The chatbot acts as a friendly tutor and conducts a short 5-turn conversation based on the user’s inputs.  
Each response is powered by **GPT-4o** for realistic and adaptive dialogue.

**Automatic Feedback:**  
After the session, the app generates:
- An **Overall Score (1–10)** for fluency and accuracy.  
- Constructive **feedback** with suggestions for improvement.

**Restart Anytime:**  
Users can restart a new session instantly without reloading manually.



## 🧠 Tech Stack

- **Streamlit** – Front-end and session management  
- **OpenAI API (GPT-4o)** – Natural language generation  
- **streamlit-js-eval** – For reloading sessions in the browser  


## ⚙️ Installation & Setup

```bash
# 1 Clone the repository
git clone https://github.com/selimbenhajbraiek/Language-Tutor-Chatbot.git
cd language-tutor-chatbot

# 2 Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate

# 3 Install dependencies
pip install -r requirements.txt
```

## 👨‍💻 Author

**Selim Ben Haj Braiek**  
🎓 Master’s Student in **Data Science & Artificial Intelligence**  
🏫 *Budapest University of Technology and Economics (BME)*  
 
---

## 🪪 License

This project is licensed under the **MIT License**.  
You’re free to use, modify, and share it for **educational or personal purposes**.  
If you find it useful, feel free to ⭐ star the repo and share it with others! 🚀  

