## Hi, I'm Vadim

**Full-stack developer · AI agents orchestration** · Kazakhstan

I build chat bots, RAG services and backends around LLMs, mostly in Python. These days most of my code is written by a small team of AI agents: I plan the work, split it into tasks and review what comes back.

When a tool I use breaks, I'd rather fix it upstream than work around it.

<p>
  <img src="https://skillicons.dev/icons?i=python,fastapi,django,postgres,redis,docker,react,linux,git" alt="Python, FastAPI, Django, PostgreSQL, Redis, Docker, React, Linux, Git" height="40">
</p>

<sub>Also: aiogram, Celery, LangChain, LangGraph, Qdrant</sub>

### Open source

Some fixes that landed in tools developers use every day:

| | Project | Stars | What I fixed |
|:-:|---|:-:|---|
| <img src="https://github.com/pingdotgg.png?size=40" width="20" height="20" alt=""> | [**T3 Code**](https://github.com/pingdotgg/t3code) | ![stars](https://img.shields.io/github/stars/pingdotgg/t3code?style=flat-square&label=%E2%98%85&color=555) | `go.mod` previewed as audio; Go module files now open as text · [#54136](https://github.com/pingdotgg/t3code/pull/54136) |
| <img src="https://github.com/rtk-ai.png?size=40" width="20" height="20" alt=""> | [**rtk**](https://github.com/rtk-ai/rtk) | ![stars](https://img.shields.io/github/stars/rtk-ai/rtk?style=flat-square&label=%E2%98%85&color=555) | Read delegation no longer swallows images and PDFs · [#5122](https://github.com/rtk-ai/rtk/pull/5122) |
| <img src="https://github.com/MemPalace.png?size=40" width="20" height="20" alt=""> | [**MemPalace**](https://github.com/MemPalace/mempalace) | ![stars](https://img.shields.io/github/stars/MemPalace/mempalace?style=flat-square&label=%E2%98%85&color=555) | Clear MCP error when a file is passed where a directory is expected · [#3024](https://github.com/MemPalace/mempalace/pull/3024) |
| <img src="https://github.com/yamadashy.png?size=40" width="20" height="20" alt=""> | [**Repomix**](https://github.com/yamadashy/repomix) | ![stars](https://img.shields.io/github/stars/yamadashy/repomix?style=flat-square&label=%E2%98%85&color=555) | Memory trace logging can no longer break a run · [#2043](https://github.com/yamadashy/repomix/pull/2043) |
| <img src="https://github.com/kepano.png?size=40" width="20" height="20" alt=""> | [**Defuddle**](https://github.com/kepano/defuddle) | ![stars](https://img.shields.io/github/stars/kepano/defuddle?style=flat-square&label=%E2%98%85&color=555) | Author, share and counter text inside code blocks is kept · [#475](https://github.com/kepano/defuddle/pull/475) |
| <img src="https://github.com/traceloop.png?size=40" width="20" height="20" alt=""> | [**OpenLLMetry**](https://github.com/traceloop/openllmetry) | ![stars](https://img.shields.io/github/stars/traceloop/openllmetry?style=flat-square&label=%E2%98%85&color=555) | Brought back the LLM call duration histogram · [#4706](https://github.com/traceloop/openllmetry/pull/4706) |
| <img src="https://github.com/pylint-dev.png?size=40" width="20" height="20" alt=""> | [**Pylint**](https://github.com/pylint-dev/pylint) | ![stars](https://img.shields.io/github/stars/pylint-dev/pylint?style=flat-square&label=%E2%98%85&color=555) | `TypeAlias` and `TypeVar` in class bodies follow their own naming rules · [#11811](https://github.com/pylint-dev/pylint/pull/11811) |
| <img src="https://github.com/punkpeye.png?size=40" width="20" height="20" alt=""> | [**mcp-remote**](https://github.com/punkpeye/mcp-remote) | ![stars](https://img.shields.io/github/stars/punkpeye/mcp-remote?style=flat-square&label=%E2%98%85&color=555) | OAuth token refresh retries without scope when the server rejects it · [#397](https://github.com/punkpeye/mcp-remote/pull/397) |

#### Recently merged

<sub>Updated daily by a GitHub Action.</sub>

<!-- PRS:START -->
| Project | Pull request | Merged |
|---|---|--:|
| [**scheduler-component**](https://github.com/nielsfaber/scheduler-component) | [Reconnect dispatcher listeners when a schedule entity is re-added](https://github.com/nielsfaber/scheduler-component/pull/577) | 2 Jan |
| [**cantools**](https://github.com/cantools/cantools) | [c\_source: write integer constants that fit int64\_t and uint64\_t](https://github.com/cantools/cantools/pull/1075) | 2 Jan |
| [**homeassistant-solax-modbus**](https://github.com/wills106/homeassistant-solax-modbus) | [Fix Growatt EGR APX BMS1 module 1 input register mapping](https://github.com/wills106/homeassistant-solax-modbus/pull/2615) | 1 Jan |
| [**orval**](https://github.com/orval-labs/orval) | [send Date path parameters in ISO format](https://github.com/orval-labs/orval/pull/5187) | 31 Dec |
| [**orval**](https://github.com/orval-labs/orval) | [send boolean header parameters with the value false](https://github.com/orval-labs/orval/pull/5185) | 31 Dec |
| [**orval**](https://github.com/orval-labs/orval) | [let a request header replace an outer one in any letter case](https://github.com/orval-labs/orval/pull/5184) | 31 Dec |
| [**solis_modbus**](https://github.com/Pho3niX90/solis_modbus) | [let Peak Max Usable Grid Power be set above 15 kW (\#610)](https://github.com/Pho3niX90/solis_modbus/pull/611) | 31 Dec |
| [**pySigma**](https://github.com/SigmaHQ/pySigma) | [Matching: resolve nested fields and lists in correlation rules](https://github.com/SigmaHQ/pySigma/pull/721) | 28 Dec |
<!-- PRS:END -->

<sub>[All merged pull requests →](https://github.com/search?q=is%3Apr+author%3Amccalpink+is%3Amerged+-user%3Amccalpink&type=pullrequests)</sub>

### My projects

- [**harnos**](https://harnos.app) — open-source control panel over the AI agents you already run: Claude Code, Codex and Grok. Sessions, tasks and memory in one place, one queue for everything that needs you. Early development, code opens soon.
- [**maxogram**](https://github.com/mccalpink/maxogram) — async Python framework for bots in the Max messenger, modelled on aiogram. Typed, on PyPI.

### Contact

[didenko.it.ai@gmail.com](mailto:didenko.it.ai@gmail.com) · [LinkedIn](https://www.linkedin.com/in/vadim-didenko-012a85454) · [harnos.app](https://harnos.app) — open to project work, remote.
