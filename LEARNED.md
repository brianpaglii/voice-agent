# Project progress

## Phase 1 — Backend foundations

| Task | Status | Evidence and remaining checks |
| --- | --- | --- |
| 001 — FastAPI initialization | Completed | Implementation accepted. Learner confirmed startup and /docs. |
| 002 — Health endpoint | Completed | Static review passed. Learner confirmed / and /health work, /docs shows the health tag, and /openapi.json lists /health. |

**Current — Task 003.** Configuration management in `app/core/config.py`. Implementation and verification pending.

---

<details>
<summary>Original Task 001 notes</summary>

## task 001 — fastapi application initialization

**Date: December 16, 2026**

**Status:** Completed

### Concepts studied
---
1. Async/Await
2. ASGI and why not WSGI
3. Uvicorn
4. FastAPI Initialization
5. FastAPI Metadata
6. FastAPI Types
7. FastAPI on Bigger Applications

### My understanding
---
It all starts with concurrency and async/await. I compare it to a fastfood restaurant where the cashier can take orders continuously and the kitchen will just bring out the food, but in a computing sense. A program will wait until a certain task is done and returned.

ASGI or Asynchronous Server Gateway Interface is new, modern way to approach web requests. It is the successor of the WSGI (W for Web) to solve problems of lifetime of connections in a request.

Uvicorn is one of the implementations of ASGI in Python and also part of the *fastapi[standard]* package.

FastAPI is a fast web framework for building APIs with Python using the language's type hints. I learned about how to initialize it with uv (an alternative to pip). When building FastAPI projects, it's a good idea to put in metadata for documentation. Also there is a prescribed project layout for scalability and developer experience.

### Implementation decisions
---
I implemented the initialization of FastAPI and the projects metadata.

### Reasons behind my decisions
---
It said so.

### Problems encountered
---
I encountered a problem with the entrypoint. At first, I pointed out the main.py in the root directory.

### How I resolved them
---
I correctly pointed the path of the entry point.

### Alternative approaches
---

### Testing and verification
---
The application runs as it should be, the docs shows the metadata I added.

### Remaining questions
---
Though I read about the concurrency, I am struggling to paint the full picture of the concept of async/await, and how it plays out in doing this project.

</details>
