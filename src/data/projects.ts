export interface Project {
  name: string;
  illustration: string;
  summary: string;
  description: string;
  tools?: string;
  source?: `https://github.com/${string}`;
}

export const projects: Project[] = [
  {
    name: "Blueprint",
    illustration: "plans",
    summary: "Local-first learning app",
    description:
      "I built Blueprint so I wouldn’t have to keep telling my coding agents what I already know. The web app, CLI, and MCP server share one local record of my goals, skills, and what I still want to learn.",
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
      "I run 30 containers across 14 Docker Compose projects on a bare-metal Ubuntu server. My 14.6 TiB RAID 5 array holds everything from my Immich photo library to Minecraft backups.",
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
  },
  {
    name: "Trackmaster 125 Archive",
    illustration: "trophy",
    summary: "Family racing history",
    description:
      "I photographed my grandpa’s trophies and built a site to tell the story of his race car, the Trackmaster 125.",
  },
  {
    name: "Jev Scam Detector",
    illustration: "phone",
    summary: "Live call analysis",
    description:
      "At RowdyHacks XII, our team of four built a calling app that checks a shared transcript for signs of a scam every five seconds. I set up the starter app, deployment, and demo.",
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
