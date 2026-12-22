# Day 01 – What is an AI Agent?

**Challenge:** 14 Days of AI Agents  
**Organized by:** Indian Data Club & Codebasics  
**Date:** 21 December 2026

## 1. What is an AI Agent?

An AI agent is an intelligent system powered by an LLM that can understand goals, make decisions, use tools, and perform actions to achieve a specific objective.

A traditional chatbot mainly responds to user questions, whereas an AI agent can interact with external tools, take actions, and complete multi-step tasks.

## 2. AI, ML, DL and Generative AI

Artificial Intelligence, Machine Learning, Deep Learning, and Generative AI are interconnected concepts arranged in a nested hierarchy.

### 2.1 Artificial Intelligence (AI)

AI is a broad field of computer science that focuses on creating machines capable of performing tasks that typically require human intelligence.

**Real-world examples:**
- Chess-playing AI
- GPS navigation systems

### 2.2 Machine Learning (ML)

Machine Learning is a subset of AI that enables computers to learn patterns from data and make predictions or decisions without explicitly programming every rule.

**Real-world examples:**
- Email spam detection
- House price prediction

### 2.3 Deep Learning (DL)

Deep Learning is a subset of Machine Learning that uses multi-layered artificial neural networks to learn complex patterns from large amounts of data.

**Real-world examples:**
- Face recognition and face unlock
- Speech recognition

### 2.4 Generative AI (GenAI)

Generative AI is a subset of Deep Learning that can generate new content such as text, images, audio, and code based on patterns learned during training.

**Real-world examples:**
- ChatGPT
- Google Gemini

**Hierarchy:**

AI → Machine Learning → Deep Learning → Generative AI

## 3. How Does an LLM Work?

A Large Language Model (LLM) is an AI model trained on large amounts of text data to understand and generate human-like language.

LLMs generate responses by predicting the next token based on the previously processed tokens, one token at a time.

### LLM Training Process

1. **Pre-training:** The model learns language patterns and relationships from massive amounts of text data.
2. **Instruction Tuning:** The model is trained to understand and follow instructions.
3. **RLHF (Reinforcement Learning from Human Feedback):** Human feedback helps improve the quality and helpfulness of model responses.

### Tokens and Context Window

- **Token:** A small unit of text processed by an LLM. It can be a complete word, part of a word, or punctuation.
- **Context Window:** The maximum amount of information an LLM can process at a given time.

## 4. Chatbot Comparison Experiment

**Chatbot Used:** ChatGPT

**Question Asked:**

Explain what an AI agent is and how it differs from a traditional chatbot. Give two real-world examples.

### Response 1

The first response explained that an AI agent can understand goals, make decisions, and perform tasks autonomously using available tools.

Examples:
- Travel booking AI agent
- Email management AI agent

### Response 2

The second response provided a more detailed explanation, including planning, decision-making, and multi-step task execution.

Examples:
- AI Customer Support Agent
- AI Travel Planning Agent

### Observations

- Both responses explained the fundamental difference between a chatbot and an AI agent.
- Response 1 was short and straightforward.
- Response 2 was more detailed and included a comparison table.
- The examples and wording differed between the two responses.
- Both responses communicated the same underlying concept.

### Conclusion

When I asked ChatGPT the same question twice, I received two different responses. The first response was concise, while the second provided more explanation and examples. This experiment demonstrated that LLM responses can vary in wording, structure, and level of detail even when the same question is asked.

## 5. Hallucination Experiment

**Chatbot Used:** ChatGPT

**Question Asked:**

Who is the current municipal commissioner of Ambattur as of December 21, 2026? Provide the official government source.

### Response Received

ChatGPT clarified that M.P. Thanigaivelan is the Assistant Commissioner, Senior Grade, responsible for Zone VII (Ambattur), while Dr. G.S. Sameeran, IAS, is the Greater Chennai Corporation Commissioner.

### Verification Source

Greater Chennai Corporation – Official Who's Who:

https://chennaicorporation.gov.in/gcc/who-is-who/index_data.jsp

Greater Chennai Corporation – City Disaster Management Plan 2026:

https://www.chennaicorporation.gov.in/gcc/pdf/CDMP%20DIRECTORY%202026.pdf

### Observation

The official government references supported the distinction between the Ambattur Zonal Officer and the Greater Chennai Corporation Commissioner.

No hallucination was confirmed in this experiment.

### Learning

This experiment helped me understand that AI-generated information should always be verified using reliable and official sources before trusting it.

## 6. Key Learnings

1. Understood the difference between AI agents and traditional chatbots.
2. Learned the relationship between AI, ML, DL, and Generative AI.
3. Understood how LLMs predict the next token.
4. Learned the three major stages of LLM training.
5. Understood tokens and context windows.
6. Observed how chatbot responses can differ when the same question is asked twice.
7. Learned about LLM hallucinations and the importance of fact verification.

## 7. StudyBuddy Project Progress

Started the StudyBuddy project as part of the 14 Days of AI Agents challenge.

**StudyBuddy Topic:** Generative AI, Large Language Models, and AI Agents.

The project aims to develop an AI-powered study assistant that can explain technical concepts, summarize learning materials, answer questions, and help learners understand complex topics.

**Day 01 Status:** Completed learning fundamentals and practical experiments. Initial GitHub repository and project documentation created.

