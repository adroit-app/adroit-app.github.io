#!/bin/sh
# Prepares a throwaway macOS account for the screenshots: the demo agents
# under the names of the real ones, and made-up repositories for them to work
# in. Never run it in an account in use: it takes the names `claude`, `codex`
# and `opencode` on its PATH, and empties ~/src.
set -eu

here=$(cd "$(dirname "$0")" && pwd)
bin="$HOME/.local/bin"

mkdir -p "$bin" "$HOME/.local/share/demo-agent"
cp "$here/demo-agent.py" "$here/scenarios.json" "$HOME/.local/share/demo-agent/"
chmod +x "$HOME/.local/share/demo-agent/demo-agent.py"
for name in claude codex opencode; do
  ln -sf "$HOME/.local/share/demo-agent/demo-agent.py" "$bin/$name"
done
# shellcheck disable=SC2016
printf '%s\n' 'export PATH="$HOME/.local/bin:/opt/homebrew/bin:/Applications/Adroit.app/Contents/MacOS:$PATH"' >"$HOME/.zprofile"

git config --global user.name "Demo"
git config --global user.email "demo@example.com"
git config --global init.defaultBranch main

rm -rf "$HOME/src"
mkdir -p "$HOME/src/tidewatch/src" "$HOME/src/tidewatch/test" "$HOME/src/kettle/src" "$HOME/src/lanternfish/docs"

cd "$HOME/src/tidewatch"
cat >README.md <<'MD'
# tidewatch

Tide forecasts in the terminal.

```sh
tidewatch forecast "Port Merrow"
```

| Command | What it prints |
| --- | --- |
| `forecast` | the next highs and lows of a station |
| `stations` | the stations near a place |
MD
cat >package.json <<'JSON'
{
  "name": "tidewatch",
  "version": "1.4.0",
  "type": "module",
  "scripts": { "test": "vitest run" }
}
JSON
cat >src/stations.ts <<'TS'
import { get } from "./http.ts";

export interface Station {
  id: string;
  name: string;
  offsetMinutes: number;
}

/** The station whose name is closest to `query`. */
export async function findStation(query: string): Promise<Station> {
  const found = await get<Station[]>(`/stations?q=${encodeURIComponent(query)}`);
  const [station] = found;
  if (!station) throw new Error(`no station matches "${query}"`);
  return station;
}
TS
cat >src/http.ts <<'TS'
const BASE = "https://tides.example.com/v2";

export async function get<T>(path: string): Promise<T> {
  const response = await fetch(BASE + path);
  if (!response.ok) throw new Error(`${response.status} for ${path}`);
  return (await response.json()) as T;
}
TS
cat >src/forecast.ts <<'TS'
import type { Station } from "./stations.ts";

export interface Tide {
  at: Date;
  height: number;
  kind: "high" | "low";
}

/** The local time a tide falls at. */
export function localTime(tide: Tide, station: Station): Date {
  return new Date(tide.at.getTime() + station.offsetMinutes * 60_000);
}
TS
cat >test/forecast.test.ts <<'TS'
import { expect, test } from "vitest";
import { localTime } from "../src/forecast.ts";

test("a tide is told in the station's own time", () => {
  const station = { id: "pm", name: "Port Merrow", offsetMinutes: 60, zone: "Europe/London" };
  const tide = { at: new Date("2026-07-01T05:12:00Z"), height: 4.1, kind: "high" as const };
  expect(localTime(tide, station).toISOString()).toBe("2026-07-01T06:12:00.000Z");
});
TS
git init -q && git add -A && git commit -qm "feat: print the next tides of a station"
printf '\nForecasts come from a public service; be gentle with it.\n' >>README.md
git commit -qam "docs: ask readers to be gentle with the service"

cd "$HOME/src/kettle"
cat >README.md <<'MD'
# kettle

A timer that whistles.
MD
cat >src/main.rs <<'RS'
use std::{thread, time::Duration};

fn main() {
    let minutes: u64 = std::env::args().nth(1).and_then(|m| m.parse().ok()).unwrap_or(4);
    thread::sleep(Duration::from_secs(minutes * 60));
    println!("\x07The kettle is ready.");
}
RS
git init -q && git add -A && git commit -qm "feat: whistle after a while"

cd "$HOME/src/lanternfish"
cat >docs/index.md <<'MD'
# Lanternfish

Notes that find their way back to you.
MD
cat >CHANGELOG.md <<'MD'
# Changelog

## 1.9.0

- Search looks into attachments.
MD
git init -q && git add -A && git commit -qm "docs: start the changelog"
