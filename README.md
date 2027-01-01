# 🤖AI-Powered Customer Support System

An AI-powered customer support platform designed to manage customer queries, support tickets, agent assignments, and automated responses.

## 🌐Live Demo

[Open the live application](https://ai-customer-support-system-one.vercel.app/)

## ✨Features

- User registration and login
- Role-based access for customers, agents, and administrators
- Ticket creation and management
- Agent assignment and ticket tracking
- AI-powered ticket classification and sentiment analysis
- Retrieval-Augmented Generation (RAG) for FAQ-based responses
- Customer-agent messaging
- Admin dashboard and analytics
- Password reset functionality

## 🛠️Technology Stack

- **Frontend:** React.js, Vite, JavaScript, CSS
- **Backend:** Python, FastAPI
- **Database:** PostgreSQL
- **AI & NLP:** Transformers, Sentence Transformers, RAG
- **Tools:** Git, VS Code, Alembic

## 🖼️Preview

### Landing Page

![AI Customer Support landing page](frontend/public/landing-preview.png.png)

### Demo

![AI Customer Support demo page](frontend/public/demo-preview.png.png)

## 📁Repository Layout

- `backend/` — FastAPI application, PostgreSQL models and migrations, authentication, ticket workflows, and AI/RAG services.
- `frontend/` — React and Vite application, including customer, agent, and admin pages.
- `README.md` — Project overview and setup instructions.

## 🚀Setup Instructions

### ⚙️Backend Setup

1. Navigate to the backend directory:

   ```bash
   cd backend
   ```

2. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment on Windows:

   ```bash
   venv\Scripts\activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Create a `.env` file using `.env.example` as a reference and configure your database credentials.

6. Start the FastAPI server:

   ```bash
   uvicorn main:app --reload
   ```

### 💻Frontend Setup

1. Navigate to the frontend directory:

   ```bash
   cd frontend
   ```

2. Install dependencies:

   ```bash
   npm install
   ```

3. Start the development server:

   ```bash
   npm run dev
   ```

## 🔧Configuration

Create a `.env` file inside the backend folder using the provided `.env.example` as a reference. Add your own database credentials and required configuration values.

**🔒Security:** Never commit your `.env` file, database passwords, or API keys to GitHub.

## 📌Project Status

Developed as a full-stack AI-powered customer support project.

⭐ If you find this project interesting, feel free to explore the repository!
