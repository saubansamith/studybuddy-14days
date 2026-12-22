# Large Language Models (LLMs) – Fundamentals

## 1. What is an LLM?

A Large Language Model (LLM) is an AI model trained on large amounts of text data to understand and generate human-like language.

LLMs are used in chatbots, content generation, coding assistants, summarization, and question-answering systems.

Examples:
- GPT (OpenAI)
- Llama (Meta)
- Gemini (Google)
- Claude (Anthropic)

## 2. How Does an LLM Work?

An LLM predicts the next token based on the previous tokens in a sequence.

It generates a response one token at a time until the output is complete.

Example:

Input: Artificial Intelligence is

Possible continuation: transforming the world.

## 3. What is Tokenization?

Tokenization is the process of breaking text into smaller units called tokens.

A token can represent:
- A complete word.
- Part of a word.
- A number.
- Punctuation.

Tokens are the basic units processed by language models.

## 4. What is a Context Window?

A context window is the maximum amount of information a model can process at one time.

It includes relevant conversation history, user input, and other information provided to the model.

## 5. How Are LLMs Trained?

### Pre-training
The model learns language patterns and relationships from large datasets, commonly through next-token prediction.

### Instruction Tuning
The model is further trained on examples of instructions and appropriate responses to improve its ability to follow user requests.

### RLHF (Reinforcement Learning from Human Feedback)
Human preferences are used to improve the quality and helpfulness of model responses.

## 6. What Are LLM Hallucinations?

Hallucinations occur when an LLM generates incorrect, misleading, or fabricated information while presenting it confidently.

Example:
An AI model may provide an incorrect government announcement or an invented reference.

## 7. Limitations of LLMs

- Can generate incorrect information.
- May have outdated knowledge.
- Can misunderstand ambiguous questions.
- Have context-window limitations.
- Can produce biased responses based on training data.

## 8. Applications of LLMs

- Chatbots and virtual assistants.
- Text summarization.
- Code generation.
- Document question answering.
- Language translation.
- AI-powered research assistants.

## References

- https://huggingface.co/learn/llm-course/chapter1/1
- https://platform.openai.com/docs/concepts