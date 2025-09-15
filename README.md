# AI-Powered Knowledge Graph → Manim Animation System

# 📖Overview-
This project explores how we can automatically turn concepts from textbooks or knowledge graphs into animated educational videos using AI + Manim.
Imagine asking:
"Explain Gradient Descent with a simple animation."

The system will:

-> Find relevant content from a knowledge graph of books

-> Then it will generate slides and a narration script with an AI model

-> Next,it will automatically turn that script into a Manim animation

-> At last,output is a ready-to-watch educational video


This makes learning faster and personalized.




# 🎯 Problem We’re Solving

Creating educational content manually takes a huge amount of time.
Our solution automates this process by:
✅ Understanding natural-language questions

✅ Retrieving accurate content from a structured knowledge graph

✅ Creating concise slides & scripts using AI

✅ Rendering animated videos programmatically with Manim


# System Architecture (High Level)

Our system is made up of four main parts:

📚 Knowledge Graph – A Neo4j database that stores concepts, relationships, and book content

🤖 AI Content Generation – Uses an LLM to produce slides + narration scripts from retrieved concepts

🎬 Manim Animation Engine – Converts slides into Python scenes and renders them into videos

🌐 API & Backend – A FastAPI service that glues everything together and handles requests

# 📂 Repository Structure
docs/                (Technical documentation & design approach)

pseudocode/          (Pseudocode for core components)

diagrams/           (Architecture diagrams & data flow charts)

design-decisions/   (Tech choices + trade-offs explained)

sample-outputs/      (Example API responses, slide JSON, sample videos)

