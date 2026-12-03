import { defineConfig, devices } from "@playwright/test";

// Browser tests for the whole story. The API runs with recorded AI replies (no keys, no network)
// on a fresh SQLite file; each test file resets the demo data first.
const API = "http://localhost:8011";
const WEB = "http://localhost:3011";
const CI = Boolean(process.env.CI);

export default defineConfig({
  testDir: "e2e",
  fullyParallel: false,
  workers: 1,
  retries: CI ? 1 : 0,
  reporter: CI ? [["github"], ["list"]] : "list",
  timeout: 45_000,
  use: {
    baseURL: WEB,
    trace: "retain-on-failure",
    ...devices["Desktop Chrome"],
    channel: CI ? undefined : "chrome",
  },
  webServer: [
    {
      command: "uv run uvicorn shetu_api.main:app --port 8011",
      cwd: "../api",
      url: `${API}/healthz`,
      reuseExistingServer: !CI,
      timeout: 120_000,
      env: {
        SHETU_DATABASE_URL: "sqlite:///./e2e.db",
        SHETU_AI_PROVIDER: "replay",
        SHETU_AI_RECORD: "false",
        SHETU_CORS_ORIGINS: `["${WEB}"]`,
      },
    },
    {
      command: CI ? "pnpm exec next start -p 3011" : "pnpm exec next dev -p 3011",
      url: `${WEB}/sign-in`,
      reuseExistingServer: !CI,
      timeout: 180_000,
      env: { NEXT_PUBLIC_API_URL: API, NEXT_TELEMETRY_DISABLED: "1" },
    },
  ],
});
