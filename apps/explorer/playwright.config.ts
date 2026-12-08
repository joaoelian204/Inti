import { defineConfig } from "@playwright/test";

export default defineConfig({
  testDir: "./tests",
  use: { baseURL: "http://127.0.0.1:8010", headless: true },
  reporter: "list",
  projects: [{ name: "desktop", use: { viewport: { width: 1440, height: 960 } } },
             { name: "mobile", use: { viewport: { width: 390, height: 844 } } }]
});
