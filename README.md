# CodeAlpha-_-AI-chatbot
# 🤖 AI-Powered Internship Support Chatbot

## 📌 Project Overview

The AI-Powered Internship Support Chatbot is an intelligent web-based chatbot system designed to provide instant responses to user queries.

The chatbot uses a retrieval-based Artificial Intelligence approach with predefined training patterns to understand user questions and provide accurate responses.

It is designed for commercial website integration where users can receive quick support regarding internships, projects, submissions, certificates, technical issues, and career guidance.


---

## 🎯 Objectives

- Design an AI-powered chatbot using a retrieval-based model.
- Enable instant responses to user queries through a website interface.
- Train the chatbot with predefined input patterns for commercial use.
- Integrate chatbot functionality with a modern web application.
- Store and manage user conversation history.
- Optimize chatbot accuracy and improve user engagement.


---

## ✨ Features

✔ AI-based response generation  
✔ Natural Language Processing support  
✔ TF-IDF text vectorization  
✔ Cosine Similarity matching algorithm  
✔ 300+ trained question patterns  
✔ Modern ChatGPT-style interface  
✔ Real-time chat experience  
✔ Typing animation  
✔ Automatic timestamps  
✔ Chat history storage  
✔ SQLite database integration  
✔ Responsive web design  
✔ Cloud deployment ready


---

## 🧠 AI Model Approach

This project uses a Retrieval-Based AI model.

### Working Process:

1. User enters a message.
2. Input text is preprocessed.
3. TF-IDF converts text into numerical vectors.
4. Cosine Similarity compares user input with trained patterns.
5. The chatbot selects the best matching intent.
6. Relevant response is returned to the user.


---

## 🛠 Technologies Used

### Frontend

- HTML5
- CSS3
- JavaScript


### Backend

- Python
- Flask Framework


### AI / Machine Learning

- Scikit-learn
- TF-IDF Vectorizer
- Cosine Similarity


### Database

- SQLite


### Deployment

- Render Cloud Platform
- GitHub


---

## 📂 Project Structure

```
AI-Chatbot/

│── app.py
│── chatbot.py
│── database.py
│── intents.json
│── chat_history.db
│── requirements.txt
│── Procfile
│── runtime.txt
│── README.md

├── templates/
│      ├── index.html
│      └── history.html

├── static/
│      ├── style.css
│      └── chatbot.js
```


---

## 📚 Training Dataset

The chatbot is trained using predefined intents.

Training categories include:

- Greetings
- Internship Details
- Artificial Intelligence
- Cloud Computing
- Python Programming
- Web Development
- Java Development
- Data Science
- Cyber Security
- Registration Queries
- Certificates
- Project Submission
- GitHub Support
- Technical Help
- Career Guidance


---

## ⚙️ Installation Steps

### 1. Clone Repository

```bash
git clone <your-github-repository-link>
```

Move into project folder:

```bash
cd AI-Chatbot
```


---

### 2. Install Requirements

```bash
pip install -r requirements.txt
```


---

### 3. Run Application

```bash
python app.py
```


---

### 4. Open Browser

Visit:

```
http://127.0.0.1:5000
```


---

## Example Questions

Users can ask:

```
Hello

What internships are available?

Tell me about AI internship

How to submit project?

How can I upload GitHub link?

Will I receive certificate?

How to prepare resume?
```


---

## Database

SQLite database stores:

- User messages
- Chatbot responses
- Conversation timestamps


Database:

```
chat_history.db
```


---

## Deployment

Application deployed using Render Cloud.

Deployment files:

### Procfile

```
web: gunicorn app:app
```


### requirements.txt

Contains all required Python libraries.


---

## future Enhancements

- Add Generative AI model integration
- Voice assistant support
- User authentication
- Multi-language chatbot
- Advanced analytics dashboard
- Cloud database integration


---

## Conclusion

This AI chatbot provides an automated support solution by combining Artificial Intelligence, Natural Language Processing, web technologies, and database management.

It improves user engagement by providing fast and accurate responses through an interactive chatbot interface.


---

##Developed For

AI Chatbot Development Internship Project

```
CodeAlpha Internship
```
