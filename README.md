# Task: Intelligent Intent-Based Prompt Routing

A Python-based service that intelligently routes user requests to
specialized AI personas. This project demonstrates the "Classify, then
Respond" design pattern, using a lightweight LLM call to detect intent
followed by a specialized expert persona call to generate a high-quality
response.

##  Overview

Real-world AI applications perform best when using specialized prompts
rather than a single monolithic one. This system implements a two-step
process:

1.  **Classify Intent:** Uses a fast LLM call to return a JSON object
    containing the `intent` and a `confidence` score.
2.  **Route and Respond:** Maps the intent to one of four expert
    personas (**Code Expert**, **Data Analyst**, **Writing Coach**,
    **Career Advisor**) or asks for clarification if the intent is
    **unclear**.

##  Tech Stack

-   **Language:** Python 3.11
-   **LLM Provider:** Groq (via OpenAI SDK)
-   **Containerization:** Docker & Docker Compose

##  Core Requirements

-   **Expert System Prompts:** Four distinct personas stored in a
    configurable dictionary in `prompts.py`.
-   **Classifier Function:** `classify_intent` returns structured JSON:
    `{"intent": "string", "confidence": "float"}`.
-   **Routing Function:** `route_and_respond` selects the correct
    persona based on the intent label.
-   **Unclear Intent Handling:** If the intent is `unclear`, the system
    asks a clarifying question instead of guessing.
-   **JSON Logging:** All requests and responses are logged to
    `route_log.jsonl` in JSON Lines format.
-   **Error Handling:** Gracefully handles malformed LLM responses by
    defaulting to `unclear`.

------------------------------------------------------------------------

##  Getting Started

### 1. Prerequisites

-   Docker and Docker Compose installed.
-   A Groq API Key (from https://console.groq.com).

### 2. Setup Environment

Create a `.env` file in the root directory:

OPENAI_API_KEY=your_groq_api_key_here

### 3. Build and Run

Build the container:

docker-compose up --build

### 4. Interactive Usage

In a new terminal window, attach to the container to interact with the
service:

docker exec -it llm-prompt-router-prompt-router-1 python app.py

------------------------------------------------------------------------

##  Included Test Examples

The system has been verified using the following instruction-based
examples:

-   **Code:** "how do i sort a list of objects in python?"
-   **Data:** "what's the average of these numbers: 12, 45, 23, 67, 34"
-   **Writing:** "This paragraph sounds awkward, can you help me fix
    it?"
-   **Career:** "I'm preparing for a job interview, any tips?"
-   **Unclear:** "hey" or "Can you write me a poem about clouds?"

##  Project Structure

-   `app.py`: Main interactive CLI loop.
-   `classifier.py`: Intent detection logic (`classify_intent`).
-   `router.py`: Persona mapping and response logic
    (`route_and_respond`).
-   `prompts.py`: Storage for the 4 expert system prompts.
-   `logger.py`: JSON Lines logging logic.
-   `Dockerfile` & `docker-compose.yml`: Containerization files.



