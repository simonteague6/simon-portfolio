export interface Project {
  name: string;
  illustration: string;
  summary: string;
  description: string;
  tools?: string;
  source?: `https://github.com/${string}`;
  archive?: `https://${string}`;
}

export const projects: Project[] = [
  {
    name: "Blueprint",
    illustration: "plans",
    summary: "Learning planner",
    description:
      "I built Blueprint to spend less time deciding what to learn next. I can map out the steps toward a goal, save resources along the way, and choose what I’ll work on this week.",
    tools: "TypeScript, React, Hono, SQLite",
    source: "https://github.com/simonteague6/Blueprint",
  },
  {
    name: "psst",
    illustration: "terminal",
    summary: "Internship search in the terminal",
    description:
      "I built psst to work through the SimplifyJobs internship feed from my terminal. It filters listings by profile and remembers which jobs I’ve applied to or dismissed, all on my machine.",
    tools: "Go, Bubble Tea",
    source: "https://github.com/simonteague6/psst",
  },
  {
    name: "Home Lab",
    illustration: "servers",
    summary: "Self-hosted services",
    description:
      "I use my Ubuntu server to back up photos, stream movies, and host Minecraft. I manage 30 containers across 14 Docker Compose projects.",
    tools: "Linux, Docker Compose, Tailscale, Cloudflare Tunnel",
  },
  {
    name: "Skill Shelf",
    illustration: "books",
    summary: "Agent skill browser",
    description:
      "I made a read-only terminal browser for the skills installed on my coding agents. I can see where each skill came from and whether it’s available globally or only in the current project.",
    tools: "TypeScript, Ink, Node.js",
    source: "https://github.com/simonteague6/skill-shelf",
  },
  {
    name: "Next Word NN",
    illustration: "network",
    summary: "Next-word prediction",
    description:
      "For my Applied Linear Algebra class, I built a neural network that predicts which word comes next in a sequence.",
    source: "https://github.com/simonteague6/next-word-nn",
  },
  {
    name: "Trackmaster 125 Archive",
    illustration: "trophy",
    summary: "Family racing history",
    description:
      "I photographed my grandpa’s trophies and built a site to tell the story of his race car, the Trackmaster 125.",
    archive: "https://simonteague6.github.io/trackmaster-125-archive/",
  },
  {
    name: "Jev Scam Detector",
    illustration: "phone",
    summary: "Live call analysis",
    description:
      "At RowdyHacks, my team built a browser app that transcribes both sides of a call. Jev flags possible scams as you talk and highlights the lines that raised suspicion.",
    tools: "Python, FastAPI, React, Whisper, Docker Compose",
    source: "https://github.com/SamuelSaylor/Jev-Scam-Detector",
  },
  {
    name: "Help Wanted",
    illustration: "lens",
    summary: "Open source issue finder",
    description:
      "At Hacktoberfest Hack Day San Antonio, my team built a CLI that recommends beginner-friendly GitHub issues based on a short questionnaire, public repositories, and merged pull requests.",
    tools: "Python, LangGraph, Ollama, GitHub MCP",
    source: "https://github.com/SamuelSaylor/Help-Wanted",
  },
];
