---
title: MindEase Mental Health Chatbot
emoji: 🌿
colorFrom: blue
colorTo: purple
sdk: streamlit
sdk_version: 1.32.0
app_file: app.py
pinned: true
license: mit
short_description: A warm, empathetic AI mental health support companion
---

# 🌿 MindEase — Mental Health Support Chatbot

MindEase is a professional-grade, empathetic AI chatbot built to support people dealing with anxiety, depression, stress, grief, loneliness, burnout, and more.

## Features
- 💙 Empathy-first responses powered by Llama 3.3 70B via Groq
- 😔 Mood check-in buttons (Sad, Anxious, Angry, Numb, Exhausted, Okay)
- 💬 Quick starter prompts for common struggles
- 🆘 Always-visible crisis resources (988, Crisis Text Line)
- 🎨 Beautiful dark glassmorphism UI

## Setup — Add your GROQ API Key as a Secret

> ⚠️ You **must** add your Groq API key as a secret before the app will work.

1. Go to your Space → **Settings** tab
2. Scroll to **Variables and Secrets**
3. Click **New Secret**
4. Name: `GROQ_API_KEY`
5. Value: your key from [console.groq.com/keys](https://console.groq.com/keys)
6. Click **Save** — the Space will restart automatically

## Disclaimer
MindEase is an AI companion and is **not a substitute** for professional mental health care.
If you are in crisis, please call **988** (US) or visit **findahelpline.com**.
