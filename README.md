# Engineering Portfolio Website

**Goal:** To build and host my own engineering portfolio website on my home Ubuntu laptop server, learning basic / fundamental full-stack development along the way (front-end, back-end, databases, deployment).

**Minor Goals:** Learning new programming and structural languages
- HTML
- CSS
- JSON
- Javascript
- SQL

## 0. Artifical Intelligence (AI) Declaration
Artificial Intelligence (AI) will be used in this project but is restricted in the following ways:
- AI will be used as a supervisor to "steer me in the right direction"
- AI will be consulted but not left to "hands-off" development - Vibe coding
- AI will be used in formatting practises, commonplace errors and traditional programming systems
- AI will be used to suggest code snippets for rapid prototyping and initial development foundation

<details>
  <summary>Claude Chat History (Chronological Order)</summary>
  <ul>
  <li><a href="https://claude.ai/share/dbbc8243-d019-412b-9aa2-7d3e11900289">Full Stack Learning Action Plan</a></li>
  <li><a href="https://claude.ai/share/9d3769ec-cf38-4e29-8049-a4c5ac3a5a49">Phase 1 Resources</a></li>
  </ul>
</details>


## 1. Suggested Tech Stack 
AI suggested tech stack for this project
```
┌──────────────────────────────────┐
│  FRONT-END   what visitors see   │  HTML / CSS / JavaScript
├──────────────────────────────────┤
│  BACK-END    logic + API         │  Python (FastAPI) → later Rust (Axum)
├──────────────────────────────────┤
│  DATABASE    stored data         │  SQLite → PostgreSQL
├──────────────────────────────────┤
│  WEB SERVER  front door + HTTPS  │  nginx (or Caddy / Traefik)
├──────────────────────────────────┤
│  CONTAINERS  isolated apps       │  Docker + Docker Compose
├──────────────────────────────────┤
│  OS / HOST   the machine         │  Ubuntu Server (home laptop)
├──────────────────────────────────┤
│  TOOLS       workflow            │  Git + GitHub
└──────────────────────────────────┘
```

## 2. Learning Resources
These are some of the learning resources I used when making this project
<details>
    <summary>HTML</summary>
    <ul>
    <li><a href="https://developer.mozilla.org/en-US/docs/Learn_web_development/Core">MDN Core Modules - HTML</a></li>
    <li><a href="https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/showModal">MDN Core Modules - showModal</a></li>
</details>
<details>
    </ul>
    <summary>CSS</summary>
    <ul>
    <li><a href="https://developer.mozilla.org/en-US/docs/Learn_web_development/Core">MDN Core Modules - CSS</a></li>
    <li><a href="https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@starting-style">MDN Core Modules - Starting Syles</a></li>
</details>
<details>
    </ul>
    <summary>Javascript</summary>
    <ul>
    <li><a href="https://developer.mozilla.org/en-US/docs/Learn_web_development/Core">MDN Core Modules - Javascript</a></li>
    <li><a href="https://www.youtube.com/watch?v=MBaw_6cPmAw">Build a popup with Javascript</a></li>
    <li><a href="https://www.youtube.com/watch?v=r_PL0K2fGkY">Build a popup with Javascrip | 1-Minute Tutorial</a></li>
    <li><a href="https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API">Fetch API</a></li>
    <li><a href="https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch">Using the Fetch API</a></li>
    </ul>
</details>
<details>
    </ul>
    <summary>SQL</summary>
    <ul>
    <li><a href="https://sqlite.org/cli.html">SQLite download and docs</a></li>
    </ul>
</details>
<details>
    </ul>
    <summary>FASTAPI</summary>
    <ul>
    <li><a href="https://www.youtube.com/watch?v=iWS9ogMPOI0">Python FastAPI youtube tutorial #1</a></li>
    <li><a href="https://www.youtube.com/watch?v=v6G_JJK01zU">Python FastAPI youtube tutorial #2</a></li>
    </ul>
</details>

## 3. Personal Comments
This shit is quite hard. I thought this would be a small mini-project, but learning full-stack development with a non-computer science background is difficult. As such, A.I restrictions have been eased up on (if you're viewing this commit to a previous commit)

## 4. **New** - In depth commit updates
For the commit named, "Internal part of backend - API and database working"

I have learned for simplicity's sake, I'll work, run and code everything from the root directory, it just makes it so much easier compared to relative paths and pathlib. I may end up regretting this choice for when I push it live to my server, but that's a future problem.

So I can confidently say that part of the backend is now working, just not the bit where it connects to the frontend. The database is working, SQL schema and seed.py working, seeding database from .txt or .md files working, API routing and GET of projects working.