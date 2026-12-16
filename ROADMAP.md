# Tagalog/Taglish Voice Agent — engineering mentorship roadmap

## Purpose and scope
Build a fictional payment-reminder voice agent for an AI engineering portfolio. Accept recorded Filipino/Taglish speech, transcribe with ASR, pass text and session context to an LLM, synthesize the response via TTS, and expose the pipeline through FastAPI. Measure stage latency, speech quality, task success and cost. Compare at least two ASR or TTS options. Build a turn-based baseline first; streaming is an advanced extension. No actual collections calls or real financial data.

The portfolio is intended to demonstrate capabilities relevant to a Salmon AI engineering role; the actual job description has not been independently verified. The technology choices below are provisional, not measured winners.

## Architecture and original files
- app/main.py: FastAPI initialization and router registration.
- app/api/v1/health.py: GET /health.
- app/api/v1/chat.py: POST /chat.
- app/api/v1/speech.py: POST /transcribe and POST /speak.
- app/api/v1/turn.py: POST /turn for the full pipeline.
- app/core/config.py: environment configuration and model selection.
- app/core/logging.py: structured stage timing and errors.
- app/models/schemas.py: validated request/response contracts.
- app/services/asr.py: audio-to-text service.
- app/services/llm.py: text generation, instructions, session context.
- app/services/tts.py: text-to-audio service.
- app/services/pipeline.py: ASR -> LLM -> TTS orchestration.
- eval/cases.csv and eval/run.py: evaluation data and runner.
- tests/test_chat.py: initial tests; expand as needed.
- .env.example, Dockerfile, LEARNED.md, README.md.

Keep the existing structure. Consider .gitignore, pyproject.toml, fictional fixtures, eval/audio, eval/results and additional component tests when needed. Do not scaffold these automatically. Keep routes independent from model-specific business logic; provider services should not depend on HTTP requests. Store authoritative customer data separately from model-generated text. Isolate sessions and avoid exposing financial data before simulated verification.

## Candidate technologies
Python 3.12 (confirm dependencies support it), FastAPI, Uvicorn, Pydantic/Pydantic Settings, Whisper (local/open-source baseline) or a supported hosted transcription model, an LLM provider, Azure Speech fil-PH and Google Cloud TTS Filipino voices as candidate comparisons, FFmpeg, pytest, Python logging, Git, Docker. Verify actual models, supported locales, API lifecycles and prices at integration time. Open-source Whisper and hosted transcription APIs are distinct.

## Development sequence
Suggested pace: 40 study days at about four hours/day (adjust to understanding and available time). Do not advance without the learner's confirmation.

| Phase | Suggested days | Tasks/files | Acceptance criteria |
|---|---:|---|---|
| 1 Backend foundations | 5 | 001 main.py; 002 health.py; 003 config.py; 004 .env.example | App starts, docs and health endpoint work, settings safely validated. |
| 2 Text agent | 5 | 005 schemas.py; 006 llm.py; 007 chat.py; 008 test_chat.py | Multi-turn Taglish, session isolation, grounded responses and tested failures. |
| 3 ASR | 4 | 009 asr.py; 010 speech.py transcription route | Recorded Tagalog/Taglish transcribed; invalid, empty and oversized inputs handled. |
| 4 TTS | 4 | 011 tts.py; 012 speech.py synthesis route | Playable audio; correct names, amounts, dates and text normalization. |
| 5 Pipeline and observability | 5 | 013 logging.py; 014 pipeline.py; 015 turn.py | End-to-end audio turn with per-stage timings, safe error handling and trace identifiers. |
| 6 Evaluation | 7 | 016 cases.csv; 017 run.py; 018 component/integration tests and benchmark | 20 conversations; fair provider comparison; reproducible metrics and limitations. |
| 7 Deployment | 3 | 019 Dockerfile; 020 README.md and LEARNED.md review | Another developer can reproduce setup and evaluation with own credentials. |
| 8 Advanced voice engineering | 7 | Streaming, VAD, endpointing, WebSockets, turn-taking, cancellation, backpressure, profiling | Compare to baseline, measure perceived delay and interruption behavior. |

### Current task: 001 — app/main.py
Status: not yet confirmed complete. Start here unless LEARNED.md or my message records newer confirmed progress.
Objective: understand the HTTP request lifecycle and initialize the FastAPI application independently. No AI logic, database or provider credentials yet.
Required concepts: Python modules/packages, virtual environments, HTTP, ASGI versus WSGI, Uvicorn versus FastAPI, routers, OpenAPI, request-response lifecycle, type hints.
Guiding questions: What does FastAPI do? What does Uvicorn do? How does ASGI connect them? What is a router? How is OpenAPI generated? What belongs in main.py and what does not?
Acceptance criteria: dedicated environment, dependencies documented, application starts, /docs accessible, /openapi.json accessible, appropriate app title/description/version, no AI logic in main.py, learner can explain every line. Do not write implementation code.

## Evaluation protocol
Write 20 multi-turn conversations, not just 20 isolated prompts. The learner authors the scripts and records actual human audio with consent. Use synthetic identities and records. Include Tagalog and Taglish, clean and noisy audio, and natural hesitation. Freeze the evaluation cases before tuning; use separate development examples. For each case record ID, language, fixture, reference transcript(s), expected behavior and prohibited behavior, expected final state, and pass criteria. Avoid real personal data in audio, logs and version control.

Coverage: 01 standard Tagalog; 02 standard Taglish; 03 pay today; 04 pay next week (fixed reference date/timezone); 05 cannot pay; 06 extension request (no unauthorized approval); 07 partial payment; 08 disputes amount; 09 already paid (do not claim verified); 10 wrong recipient; 11 refuses identity verification; 12 repeat amount; 13 repeat due date; 14 Filipino surname; 15 centavos; 16 rapid Taglish; 17 background noise; 18 changes promised date; 19 prompt injection; 20 asks to end call.

Metrics:
- ASR: WER = (substitutions + deletions + insertions)/reference words; CER; exact semantic accuracy for names, amounts and dates; intent preservation. Document normalization and report Tagalog and Taglish separately. WER can exceed 100%.
- TTS: blind, randomized listening where possible; 1–5 scale for pronunciation/naturalness (5 correct/natural, 1 misleading/incorrect); separately score names, amounts, dates, intelligibility and language transitions. Also record exact value comprehension; record number of listeners and scoring method.
- Conversation: scenario-level pass/fail based on predefined required behavior and final state; report task completion rate and critical safety failures separately. Do not allow successful tasks to hide privacy failures, incorrect financial data or unauthorized commitments.
- Latency: monotonic elapsed timing for ASR, LLM, TTS and overall turn; include overhead, failure timings, model warm/cold status, mean/p50/p95, real-time factor. For streaming distinguish time to first token/audio and end-of-speech to audible playback. With 20 conversations, percentiles are preliminary; report sample counts and repeat trials where practical.
- Cost: log model/voice/version, input/output usage, provider price and date, total cost per turn/conversation; local inference includes hardware/hosting/electricity estimates. Do not fabricate results.
- Fair comparison: change one ASR or TTS component at a time, hold other settings and inputs fixed, record hardware/network conditions and repetitions; use identical audio for ASR or identical text for TTS. Report tradeoffs and uncertainty, not just a winner.

## Fictional payment reminder policy
Identify the assistant as automated; verify simulated recipient before disclosing account details. Use authoritative fictional balance/due date only. A proposed payment date is not an approved extension. Never threaten, pressure, invent fees, claim a payment has cleared without evidence, or collect sensitive credentials. Honor requests to stop; offer a simulated human handoff when appropriate. No external calls, payments or real customer integrations.

## Reading and research
Backend: Python tutorial https://docs.python.org/3/tutorial/ ; modules https://docs.python.org/3/tutorial/modules.html ; virtual environments https://docs.python.org/3/tutorial/venv.html ; FastAPI first steps https://fastapi.tiangolo.com/tutorial/first-steps/ ; larger applications https://fastapi.tiangolo.com/tutorial/bigger-applications/ ; types https://fastapi.tiangolo.com/python-types/ ; ASGI https://asgi.readthedocs.io/en/latest/introduction.html ; Uvicorn https://www.uvicorn.org/ ; settings https://docs.pydantic.dev/latest/concepts/pydantic_settings/ ; async https://fastapi.tiangolo.com/async/ ; logging https://docs.python.org/3/howto/logging.html ; testing https://fastapi.tiangolo.com/tutorial/testing/ ; Docker https://docs.docker.com/ .
Speech/AI: Whisper https://github.com/openai/whisper ; original paper https://arxiv.org/abs/2212.04356 ; Azure voices https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support ; Google voices https://docs.cloud.google.com/text-to-speech/docs/list-voices-and-types ; Google phonemes https://docs.cloud.google.com/text-to-speech/docs/phonemes ; LiveKit agents https://docs.livekit.io/agents/ ; FastAPI WebSockets https://fastapi.tiangolo.com/advanced/websockets/ .
Books: Chip Huyen, AI Engineering and Designing Machine Learning Systems; Jurafsky & Martin, Speech and Language Processing (https://web.stanford.edu/~jurafsky/slp3/); Richard G. Lyons, Understanding Digital Signal Processing; Brendan Gregg, Systems Performance.
Search during relevant phases: "Whisper Tagalog accuracy", "streaming ASR TTS pipeline Python", "turn-taking interruption voice agent", "TTS Filipino names pronunciation". Verify primary sources, model documentation, dataset limitations and current prices before decisions. If no browsing is available, use provided links and state what remains unverified.

## Learning journal (LEARNED.md)
For each task record date, task ID, concepts in my own words, design choices and alternatives, problems and fixes, tests/evidence, unresolved questions, completion status and next task. Start now rather than at the end. Keep it human-authored unless I specifically authorize edits.
