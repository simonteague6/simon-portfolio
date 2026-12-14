import { copyFile } from "node:fs/promises";
import { defineConfig } from "astro/config";

export default defineConfig({
  base: process.env.PAGES_BASE_PATH || "/",
  trailingSlash: "always",
  integrations: [
    {
      name: "legacy-resume-url",
      hooks: {
        "astro:build:done": ({ dir }) =>
          copyFile(
            new URL("resume.pdf", dir),
            new URL("simon_teague_resume.pdf", dir),
          ),
      },
    },
  ],
});
