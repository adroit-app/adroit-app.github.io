// @ts-check
import { defineConfig } from "astro/config";
import starlight from "@astrojs/starlight";
import { satteri } from "@astrojs/markdown-satteri";

const site = "https://adroit.lambdalisue.com";

export default defineConfig({
  site,
  // The default joins a word and a link that stand on two lines.
  compressHTML: true,
  markdown: {
    processor: satteri(),
  },
  redirects: {
    "/docs/github": "/docs/extensions/#github",
    "/docs/neovim": "/docs/prompt/#neovim",
  },
  integrations: [
    starlight({
      title: "Adroit",
      description:
        "How to use Adroit, an Agent Workspace for people who live in Vim: coding agent sessions side by side in one window.",
      logo: {
        light: "./src/assets/logo/adroit-logo-horizontal.svg",
        dark: "./src/assets/logo/adroit-logo-horizontal-light.svg",
        replacesTitle: true,
      },
      favicon: "/favicon.svg",
      head: [
        { tag: "link", attrs: { rel: "apple-touch-icon", href: "/apple-touch-icon.png" } },
        { tag: "meta", attrs: { property: "og:image", content: `${site}/social.png` } },
        { tag: "meta", attrs: { name: "twitter:card", content: "summary_large_image" } },
      ],
      social: [{ icon: "github", label: "GitHub", href: "https://github.com/adroit-app/Adroit" }],
      editLink: {
        baseUrl: "https://github.com/adroit-app/adroit-app.github.io/edit/main/",
      },
      components: { Head: "./src/components/Head.astro" },
      customCss: ["./src/styles/fonts.css", "./src/styles/starlight.css"],
      sidebar: [
        {
          label: "Start here",
          items: [
            { label: "Introduction", slug: "docs" },
            { label: "Install", slug: "docs/install" },
            { label: "Getting started", slug: "docs/getting-started" },
          ],
        },
        {
          label: "Everyday use",
          items: [
            { label: "Sessions", slug: "docs/sessions" },
            { label: "The window", slug: "docs/window" },
            { label: "The details panel", slug: "docs/details" },
            { label: "Writing prompts", slug: "docs/prompt" },
            { label: "Keys", slug: "docs/keys" },
            { label: "Files and editors", slug: "docs/files" },
            { label: "Terminals", slug: "docs/terminals" },
          ],
        },
        {
          label: "Set it up your way",
          items: [
            { label: "Agents and profiles", slug: "docs/agents" },
            { label: "Machines and your phone", slug: "docs/machines" },
            { label: "Environments", slug: "docs/environments" },
            { label: "Extensions", slug: "docs/extensions" },
            { label: "Settings", slug: "docs/settings" },
          ],
        },
        {
          label: "Going further",
          items: [
            { label: "Sessions that open sessions", slug: "docs/opening-sessions" },
            { label: "Command line", slug: "docs/command-line" },
            { label: "Concept", slug: "docs/concept" },
            { label: "Privacy", slug: "docs/privacy" },
          ],
        },
      ],
    }),
  ],
});
