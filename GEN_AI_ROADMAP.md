# Generative AI Roadmap

A practical, project-based path from programming fundamentals to building and deploying reliable generative AI applications. The timeline is flexible: spend more time on topics that are new to you, and build something at every stage.

## Learning path

| Stage | Focus | What you should be able to do |
| --- | --- | --- |
| 1. Programming and data foundations | Python, Git, notebooks, APIs, JSON, basic SQL, data cleaning, and essential probability and linear algebra | Write small Python programs, work with datasets, and call a REST API |
| 2. Machine learning and deep learning | Supervised learning, train/validation/test splits, overfitting, embeddings, neural networks, and basic PyTorch | Train a simple model and explain how to evaluate it |
| 3. NLP and transformers | Tokens, attention, transformer architecture, pretrained models, inference, and fine-tuning concepts | Use a pretrained language model and describe its input/output constraints |
| 4. Generative AI application basics | Prompt structure, system instructions, model parameters, structured output, context windows, and API error handling | Build a small application that uses an LLM API safely and predictably |
| 5. Retrieval-augmented generation (RAG) | Document parsing, chunking, embeddings, vector search, metadata filters, retrieval, and citations | Answer questions from a small document collection and show supporting sources |
| 6. Tools and agentic workflows | Function/tool calling, workflow design, state, permissions, timeouts, and human approval | Build a bounded workflow that uses tools only when appropriate |
| 7. Evaluation, safety, and privacy | Test sets, quality metrics, hallucination checks, prompt injection awareness, PII handling, and cost/latency measurement | Evaluate failure cases and add safeguards before deployment |
| 8. Production and operations | Backend design, authentication, rate limits, caching, observability, deployment, and model/version management | Deploy a monitored application with documented limitations |

## Suggested 16-week schedule

### Weeks 1–2: Foundations
- Practice Python, Git, HTTP requests, JSON, and working with tabular data.
- Review probability, vectors, and basic linear algebra as needed.
- **Build:** a command-line app that reads a dataset and summarizes it.

### Weeks 3–4: Machine learning and neural networks
- Learn training versus inference, loss, optimization, generalization, and evaluation splits.
- Train a small classifier with a familiar ML library; inspect errors rather than only accuracy.
- **Build:** a text classifier with a short evaluation report.

### Weeks 5–6: Language models and transformers
- Learn tokenization, embeddings, attention, and the role of pretrained models.
- Run a pretrained model, compare outputs, and explore limits such as context length.
- **Build:** a text summarizer with input validation and a few representative tests.

### Weeks 7–8: LLM application development
- Practice clear prompts, structured outputs, model API usage, retries, and error handling.
- Keep secrets out of source control and set usage limits.
- **Build:** a small assistant that returns validated JSON for a narrow task.

### Weeks 9–10: RAG
- Create a small, permission-appropriate document collection; parse, chunk, embed, and retrieve it.
- Return citations and test questions with answers present, absent, and ambiguous in the collection.
- **Build:** a document Q&A app that can say when its sources do not contain an answer.

### Weeks 11–12: Tools and workflows
- Add one or two narrowly scoped tools with explicit input validation and permissions.
- Prefer predictable workflows; require user confirmation for consequential actions.
- **Build:** a research or task-planning assistant that uses read-only tools and records its sources.

### Weeks 13–14: Evaluation and safety
- Create a small, versioned test set and assess correctness, groundedness, refusal behavior, latency, and cost.
- Test malformed inputs, prompt injection attempts, sensitive data exposure, and tool misuse.
- **Build:** an evaluation script and a regression report for your RAG or assistant project.

### Weeks 15–16: Deployment and capstone
- Add authentication, rate limits, logging that avoids sensitive content, monitoring, and a deployment guide.
- Document data handling, known limitations, and how to reproduce evaluation results.
- **Build:** deploy one polished capstone and share a demo, architecture diagram, and test results.

## Capstone ideas

- **Knowledge assistant:** answers questions from a curated set of public documents and cites its sources.
- **Study companion:** creates practice questions from learner-provided notes and checks answers against those notes.
- **Support-ticket triage:** categorizes sample tickets and drafts responses for human review; it does not send responses automatically.
- **Meeting notes organizer:** extracts action items from user-provided transcripts with clear uncertainty and source references.

Choose a project with data you are permitted to use. Avoid putting private or confidential data into third-party models unless the data handling terms and your authorization allow it.

## Definition of done for each project

- The use case and non-goals are clearly stated.
- Inputs and outputs are validated, and failures are surfaced clearly.
- A small test set covers normal, edge, and adversarial inputs.
- Quality, latency, and approximate cost are measured.
- Sensitive data is handled deliberately; credentials are stored outside the codebase.
- The README explains setup, usage, limitations, and evaluation results.

## Weekly study rhythm

1. Learn one concept and summarize it in your own words.
2. Implement a small, working example.
3. Test it with ordinary and failure cases; keep notes on what did not work.
4. Improve one measurable aspect, such as groundedness, latency, or usability.
5. Publish the code and a concise write-up when the data and licenses permit.

## Recommended references

Use current official documentation for Python, PyTorch, Hugging Face, and the model/API provider you choose. Check the model's license, data-handling terms, and current API behavior before using it. Treat frameworks as replaceable tools: focus on concepts, evaluation, and safe application design.
