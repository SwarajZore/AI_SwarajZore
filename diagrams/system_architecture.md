## 🏗️ System Architecture (ASCII)

```text
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────────┐
│   User Query    │───▶│  Query Handler  │───▶│  Knowledge Graph    │
│   Interface     │    │    (NLP)        │    │ (Neo4j / ArangoDB)  │
└─────────────────┘    └─────────────────┘    └─────────────────────┘
                                │                        │
                                ▼                        │
┌─────────────────┐    ┌─────────────────┐              │
│ Content         │◀───│  AI Content     │◀─────────────┘
│ Generator       │    │  Generator      │
│ (LLM API)       │    │   (Gemini)   │
└─────────────────┘    └─────────────────┘
        │                       │
        ▼                       ▼
┌─────────────────┐    ┌─────────────────┐
│ Script & Slide  │    │ Content         │
│ Formatter       │    │ Validator       │
└─────────────────┘    └─────────────────┘
        │                       │
        ▼                       ▼
┌─────────────────┐    ┌─────────────────┐
│ Manim Engine    │    │ Video Quality   │
│ Automation      │    │ Controller      │
└─────────────────┘    └─────────────────┘
        │                       │
        ▼                       ▼
┌─────────────────┐    ┌─────────────────┐
│ Video Storage   │    │ Metadata        │
│ & CDN           │    │ Database        │
└─────────────────┘    └─────────────────┘
