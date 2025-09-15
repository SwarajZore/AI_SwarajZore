# 🏗️ System Overview

## 🔑 Component Breakdown

Our system is designed as a series of well-defined building blocks, each responsible for a clear task in the pipeline.  
Here’s a deeper look at each part, explained in a more natural way:

---

### 🧑‍🎓 **User Query Interface**
This is the entry point for learners.  
It could be:
- A **simple web dashboard** where students type:  
  > “Explain Binary Search visually”  
- Or even a **command-line interface (CLI)** for developers or researchers.

The interface takes the user’s request and sends it to the backend system.  
Our goal is to keep this interface **intuitive, lightweight, and accessible** so that any student can interact with the system without technical barriers.

---

### 🧠 **Query Handler (NLP Layer)**
Once we receive the question, it needs to be cleaned and understood by the system.  
The Query Handler:
- Performs **text preprocessing** like tokenization, lemmatization, and stop-word removal.  
- Maps the processed question to a **canonical concept node** inside our Knowledge Graph.  
- Handles spelling variations, synonyms, and even follow-up questions like  
  > “How is this different from Linear Search?”

This step is crucial because **precision matters** — retrieving the wrong concept can lead to completely irrelevant videos.

---

### 🗂 **Knowledge Graph (Neo4j / ArangoDB)**
The Knowledge Graph is our **brain** of structured educational knowledge.  
It stores:
- **Concepts** (e.g., Binary Search, Recursion, Trees)  
- **Prerequisites** (you should know arrays before binary search)  
- **Examples** and **applications**  

When queried, the KG not only returns the requested concept but also suggests **related and prerequisite nodes**.  
This ensures that the generated video provides enough **context** so students aren’t lost.

---

### 🤖 **AI Content Generator (LLM API)**
This is where the magic happens.  
We send the retrieved knowledge graph context to a **Large Language Model** like GPT-4, Claude, or even an open-source alternative.

The AI then:
- Creates **slides** — each with a title, concise bullet points, and suggested visuals  
- Writes a **narration script** to go along with the slides  
- Ensures the tone is **student-friendly** and avoids unnecessary jargon

Essentially, this step turns raw knowledge into **ready-to-teach content**.

---

### 🔗 **Content Generator (Orchestrator)**
This component acts like the **director of the workflow**.  
It takes:
- The KG results  
- Any additional context from a **vector database** (semantic search)  
And merges them into a single, **well-structured context package** for the AI.

A key responsibility here is attaching **citations** and references to each piece of generated content — preventing hallucinations and making the system **trustworthy for students**.

---

### 📝 **Script & Slide Formatter**
AI output is usually free-form text.  
This component takes that output and:
- Converts it into a **structured JSON format**  
- Organizes it slide by slide, with:
  - **Titles**
  - **Bullet points**
  - **Suggested images/animations**
  - **Estimated durations**

This ensures that every slide follows a consistent style, making the final video look polished and professional.

---

### ✅ **Content Validator**
Even the best AI models can make mistakes.  
The Content Validator:
- Cross-checks facts against the Knowledge Graph  
- Uses heuristics (e.g., “does this claim appear in at least two trusted sources?”)  
- Flags low-confidence slides for **human review** (optional step)

This step is crucial to avoid teaching students incorrect information.

---

### 🎥 **Manim Engine Automation**
This is where we move from **text** to **visuals**.  
The formatter’s JSON is converted into **Manim Python scenes**.  
For example:
- Titles might be rendered using `Write(Text("Binary Search"))`
- Arrays might be animated with highlights to show mid-point checks  
- Narration is synced with the animations

The result is a fully animated, **professionally looking educational video** — all generated programmatically.

---

### 🎚 **Video Quality Controller**
Not all renders are created equal.  
This controller decides:
- When to use **low-quality quick previews** (`-ql` flag in Manim) — useful during testing  
- When to switch to **high-quality final renders** (1080p or even 4K for production)

This ensures fast iterations during development while still producing **crisp, high-quality final videos**.

---

### 🗄 **Video Storage & CDN**
Once a video is rendered, it’s saved to a **cloud storage system** like AWS S3 or GCP Storage.  
From there, it can be:
- Delivered through a **CDN** for fast global access  
- Embedded in LMS platforms or shared via public links

This makes the generated content **instantly accessible** to students worldwide.

---

### 📑 **Metadata Database**
Finally, every piece of content — the video, the script, the slides, and even the source citations — is stored in a metadata database.  
This enables:
- **Version control** (you can regenerate videos if knowledge changes)  
- **Searchability** (find all videos related to “Sorting Algorithms”)  
- **Analytics** (track which topics students are requesting most)

This layer ensures the system is **future-proof** and easy to maintain.

---

## 💡 Why This Breakdown Matters
Breaking the system into these components gives us:
- **Scalability** – we can independently upgrade the AI model, swap out the storage layer, or add new templates without affecting other parts  
- **Reliability** – validation and citations prevent misinformation  
- **Flexibility** – easily expand to new domains like GIS or Space Tech  
- **Automation** – most of the workflow is hands-off once set up, saving hours of manual video creation
