<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg"><img src="assets/hero-light.svg" width="840" alt="Krishna Das, written in track tape, with a line-following robot driving along the letters. CSE (AI and ML) at KIIT, Bhubaneswar. Tech Director at FED KIIT. Top 400 teams, Adobe University Hackathon 2026."></picture></p>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/decode-dark.svg"><img src="assets/decode-light.svg" width="840" alt="I build products people use, train models, and got a 35B LLM to write 37 tokens a second on a laptop."></picture></p>

<p align="center">
<a href="https://www.linkedin.com/in/krishna-das-a9a3ba325/"><b>LinkedIn</b></a> &nbsp;·&nbsp;
<a href="https://www.fedkiit.com"><b>fedkiit.com</b></a> &nbsp;·&nbsp;
<a href="https://faktcheck.fedkiit.com"><b>Faktcheck, live</b></a> &nbsp;·&nbsp;
<a href="#drive-the-robot"><b>Drive the robot</b></a>
</p>

## Selected work

Every card opens its repository.

<p align="center">
<a href="https://github.com/Krishna-Das20/hipep-server"><img src="assets/card-hipep.svg" width="400" alt="hipep-server: runs a 35B model on an AMD laptop at 36.7 tokens a second, against 28.2 for llama.cpp Vulkan and 22.6 for Strata"></a>
<a href="https://github.com/Krishna-Das20/TBO"><img src="assets/card-hawk.svg" width="400" alt="HAWK: attacks a travel API after each deploy, proves what broke, and retests the fix"></a>
</p>

<p align="center">
<a href="https://github.com/fed-tech/fedkiit"><img src="assets/card-fedkiit.svg" width="400" alt="FED KIIT: the society site and its FEDRick chatbot, on Next.js and TypeScript"></a>
<a href="https://github.com/Krishna-Das20/Faktcheck"><img src="assets/card-faktcheck.svg" width="400" alt="Faktcheck: proctored contests with MCQs, code and forms"></a>
</p>

<p align="center">
<a href="https://github.com/Krishna-Das20/SIH-26152"><img src="assets/card-sih.svg" width="400" alt="Audience intelligence: sentiment, trends and influence networks in social posts"></a>
<a href="https://github.com/MaiCoderHoon/matiIQ"><img src="assets/card-bhoomi.svg" width="400" alt="BhoomiIQ: a voice app that tells small farmers where a crop sells best"></a>
</p>

## Drive the robot

This is a line maze, the kind my line follower is programmed to solve. Here you steer. Pick a direction, press **Create** on the page that opens, and the robot follows the tape to the next junction. The board updates in about a minute.

<!-- maze:start -->
<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/maze-dark.svg?v=1"><img src="assets/maze-light.svg?v=1" width="840" alt="Line maze with the robot in it. The finish is the green disc on the right."></picture></p>

<p align="center"><a href="https://github.com/Krishna-Das20/Krishna-Das20/issues/new?title=robot%3A+left&amp;body=Press+Create+and+the+robot+drives+left.+Give+it+about+a+minute%2C+then+refresh+the+profile."><img src="assets/key-left.svg" width="150" alt="Drive left"></a>
<a href="https://github.com/Krishna-Das20/Krishna-Das20/issues/new?title=robot%3A+up&amp;body=Press+Create+and+the+robot+drives+up.+Give+it+about+a+minute%2C+then+refresh+the+profile."><img src="assets/key-up.svg" width="150" alt="Drive up"></a>
<a href="https://github.com/Krishna-Das20/Krishna-Das20/issues/new?title=robot%3A+right&amp;body=Press+Create+and+the+robot+drives+right.+Give+it+about+a+minute%2C+then+refresh+the+profile."><img src="assets/key-right.svg" width="150" alt="Drive right"></a></p>

Recent drivers: [Krishna-Das20](https://github.com/Krishna-Das20) →
<!-- maze:end -->

<details>
<summary><b>How the robot shortens its path</b></summary>
<br>

The real one has no map. It explores with the left-hand rule and writes down each choice: **L**eft, **R**ight, **S**traight or **U**-turn. A U-turn means the choice before it was wrong, so every `U` folds into its neighbours:

| It drove | It should have driven |
|---|---|
| `L U L` | `S` |
| `S U L` | `R` |
| `L U S` | `R` |
| `R U L` | `U` |

Repeat until no `U` is left and you have the direct route. When you finish a maze here, the same rule scores your run.

</details>

## Pick your line

<details>
<summary><b>Who I am, and what I've won</b></summary>
<br>

I'm a B.Tech student in Computer Science (AI & ML) at KIIT, graduating in 2028. I lead the 20-person tech team at FED KIIT, the university's entrepreneurship society.

- **Ships to real users.** [Faktcheck](https://faktcheck.fedkiit.com) runs the society's contests, with more than 150 registered users.
- **Goes below the framework.** [hipep-server](https://github.com/Krishna-Das20/hipep-server) changes the model graph itself to make reading a prompt 18 to 26% faster, with bit-identical output.
- **Works in teams.** I'm the top contributor to [fedkiit](https://github.com/fed-tech/fedkiit), and I contribute to [BhoomiIQ](https://github.com/MaiCoderHoon/matiIQ-backend) and [CiteSense](https://github.com/hardikguptaofficialgit/citesense).

| Result | Event |
|---|---|
| **Top 400 teams** | Adobe University Hackathon 2026 |
| **1st place** | Line Follower, Kshitij 2026, IIT Kharagpur |
| **2nd place** | Pixel AI Hack, with [SmartBite](https://github.com/Krishna-Das20/SmartBite) |
| **3rd place** | Inference X, LLM deployment and optimisation, 2026 |
| **Finalist** | Omega 4.0 Hackathon |

The best place to reach me is [LinkedIn](https://www.linkedin.com/in/krishna-das-a9a3ba325/).

</details>

<details>
<summary><b>How I run a 35B model on a laptop</b></summary>
<br>

[hipep-server](https://github.com/Krishna-Das20/hipep-server) serves Qwen4-35B-A3B on a Radeon 780M, the graphics chip inside a Ryzen 7 8840HS laptop. AMD published the model and the runtime, but no server for Linux.

| Prompt | Reads at | Writes at |
|---|---|---|
| 4.8k tokens | 642 tok/s | **37.4 tok/s** |
| 35k | 635 tok/s | **36.7 tok/s** |
| 154k | 641 tok/s | **30.0 tok/s** |
| 307k | 585 tok/s | **24.5 tok/s** |

It works with Claude Code and other coding agents unchanged. The [benchmarks](https://github.com/Krishna-Das20/hipep-server/blob/main/docs/BENCHMARKS.md) list every engine and setting I compared.

</details>

<details>
<summary><b>Everything else I've built</b></summary>
<br>

| Project | What it is | Built with |
|---|---|---|
| [Encore](https://github.com/Krishna-Das20/Event-Management-KEXPLORE) ([live](https://encore-kexplore.vercel.app)) | Event discovery and registration | React, Express, MongoDB |
| [Cadence](https://github.com/Krishna-Das20/Cadence) | Team workspace with a CLI and an MCP server for your editor | Next.js, Prisma |
| [CiteSense](https://github.com/hardikguptaofficialgit/citesense) | Checks whether AI systems can find and cite a website (team project) | Python |
| [ScamBust](https://github.com/Krishna-Das20/scambust-frontend) | Android app that warns seniors about scam calls and texts | Kotlin, Whisper |
| [Omni admin](https://github.com/Krishna-Das20/omni-admin) | Admin panel for a campus app | TypeScript, Vite |
| [FEDRick](https://github.com/Krishna-Das20/Fed-Chatbot) | The first version of the FED KIIT chatbot | React, Gemini |
| [SmartBite](https://github.com/Krishna-Das20/SmartBite) | Recipes from what's in your kitchen | Kotlin, Jetpack Compose |
| [Nifty 50 predictor](https://github.com/Krishna-Das20/Stock-Prediction-ML-Project) | Next-day closing prices with a random forest | scikit-learn |
| [Forest fire detection](https://github.com/Krishna-Das20/Forest_Fire_Detection_Using_DL_week3) | Finds fires in satellite images | TensorFlow, Keras |

</details>

## The past year, as a track

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/track-dark.svg"><img src="assets/track-light.svg" width="840" alt="My GitHub contributions over the last year, drawn week by week as a track the robot drives along. Redrawn daily."></picture></p>
