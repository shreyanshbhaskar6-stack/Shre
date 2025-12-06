# llm.py - Lightweight wrapper / stubs for LLM based features.
# Replace stubs with real API calls (OpenAI, PaLM, etc.) as needed.
import os
import json

def chat_reply(message, context_course_id=None):
    # Very simple deterministic reply for demo purposes.
    return f"SurferScholar (demo) heard: '{message}'. Ask me to 'generate study pack' with chapter text."

def generate_studypack(text):
    # Naive study pack generator: returns summary, 5 flashcards, and 5 Q&A.
    # For real use, call an LLM with the prompt templates described in the repo.
    summary = text[:800] + ('...' if len(text)>800 else '')
    flashcards = []
    for i in range(1,6):
        front = f"Key concept {i}"
        back = f"Short explanation of concept {i} (derived from text).\nSource preview: {summary[:120]}"
        flashcards.append({'front': front, 'back': back})
    qas = []
    for i in range(1,6):
        qas.append({'q': f"Practice question {i}?",
                    'a': f"Model answer {i} - explain step by step.",
                    'difficulty': 'medium'})
    return {
        'summary_short': summary[:200],
        'summary_long': summary,
        'flashcards': flashcards,
        'qas': qas
    }
