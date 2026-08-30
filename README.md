# Career AI Assistant

AI-powered career guidance platform for resume analysis, job matching, skill gap detection, and personalized career recommendations.

## Live Demo

- Vercel: https://career-ai-assistant-r9i60arhn-anikets-projects-80b57e5d.vercel.app
- GitHub: https://github.com/aniketpangavhane/career-ai-assistant

## Overview

Career AI Assistant helps users:

- analyze resumes using AI and ML
- detect missing skills and career gaps
- match profiles against job opportunities
- generate tailored career roadmaps
- explore AI-powered career guidance and recommendations

This project combines a polished React frontend with a Python FastAPI backend and Supabase-powered data services.

## Key Features

- Resume scoring and insight generation
- Role prediction and skill extraction
- Skill gap analysis and career roadmap planning
- Job matching and recommendations
- AI mentor and chatbot experience
- Modern SaaS interface with motion-rich UX
- Vercel-ready frontend deployment

## Tech Stack

- Frontend: React, TypeScript, Vite, Tailwind CSS
- UI: shadcn/ui, Framer Motion, Recharts
- Backend: FastAPI, Python
- AI/ML: TF-IDF, Naive Bayes, fuzzy matching, resume parsing
- Database/Auth: Supabase
- Deployment: Vercel

## Project Structure

```bash
.
├── backend/
│   ├── main.py
│   ├── ml/
│   ├── routers/
│   └── requirements.txt
├── src/
│   ├── ai/
│   ├── components/
│   ├── pages/
│   ├── services/
│   └── hooks/
├── supabase/
│   └── migrations/
├── public/
├── scripts/
├── .env.example
├── package.json
├── vercel.json
├── README.md
└── vite.config.ts
```

## Getting Started

### 1) Install frontend dependencies

```bash
npm install
```

### 2) Run locally

```bash
npm run dev
```

### 3) Run backend locally

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

## Environment Variables

Copy the example file and add your own values:

```bash
copy .env.example .env
```

Example:

```env
VITE_SUPABASE_URL=https://your-project.supabase.co
VITE_SUPABASE_ANON_KEY=your_supabase_anon_key
VITE_PREMIUM_UI=true
```

> Keep real secrets in Vercel environment variables, not in committed files.

## Deployment

This project is configured for deployment on Vercel.

## License

MIT

## Author

Built as a portfolio-ready AI career platform project.
