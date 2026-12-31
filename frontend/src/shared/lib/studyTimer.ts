/**
 * Daily study time tracker (stored per local calendar day YYYY-MM-DD).
 * Strictly supportive: shows today's minutes toward daily_goal_minutes with ZERO streak penalties.
 */

const STORAGE_KEY = "em_study_time_v1";

function todayKey(): string {
  const d = new Date();
  const yyyy = d.getFullYear();
  const mm = String(d.getMonth() + 1).padStart(2, "0");
  const dd = String(d.getDate()).padStart(2, "0");
  return `${yyyy}-${mm}-${dd}`;
}

function readMap(): Record<string, number> {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return {};
    const parsed = JSON.parse(raw) as Record<string, unknown>;
    const clean: Record<string, number> = {};
    for (const [k, v] of Object.entries(parsed)) {
      if (typeof v === "number" && Number.isFinite(v) && v >= 0) {
        clean[k] = v;
      }
    }
    return clean;
  } catch {
    return {};
  }
}

function writeMap(map: Record<string, number>) {
  try {
    // Keep last 90 days max
    const entries = Object.entries(map).sort((a, b) => b[0].localeCompare(a[0])).slice(0, 90);
    localStorage.setItem(STORAGE_KEY, JSON.stringify(Object.fromEntries(entries)));
  } catch {
    // Ignore storage errors
  }
}

export function getTodayStudySeconds(): number {
  const map = readMap();
  return map[todayKey()] || 0;
}

export function addStudySeconds(deltaSec: number): number {
  if (deltaSec <= 0) return getTodayStudySeconds();
  const map = readMap();
  const key = todayKey();
  const next = (map[key] || 0) + deltaSec;
  map[key] = next;
  writeMap(map);
  return next;
}

export function getRecentStudyDays(days = 7): { date: string; minutes: number }[] {
  const map = readMap();
  const result: { date: string; minutes: number }[] = [];
  for (let i = days - 1; i >= 0; i--) {
    const d = new Date();
    d.setDate(d.getDate() - i);
    const key = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
    result.push({ date: key, minutes: Math.round((map[key] || 0) / 60) });
  }
  return result;
}
