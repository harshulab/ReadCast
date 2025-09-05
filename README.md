# ReadCast
From page to play — your PDFs, now podcasts.

## What is this tool, and why am I using it?
### 1. Celery:
Celery is a task queue system in Python — used to handle asynchronous, background, or long-running tasks.
Pros:
1. Offloads heavy tasks (like PDF conversion, TTS, etc.) from the main web/API server
2. Enables parallel processing of tasks
3. Can retry failed jobs
4. Works with distributed workers (scale easily)