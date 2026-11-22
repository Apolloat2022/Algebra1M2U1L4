// Saves bell work / exit ticket / homework scores sent by mc.js (Vercel Blob, private store, same as api/retest.js).
// POST {first, initial, period, page, title, score, total, missed: [question numbers]} -> {saved: true}.
// GET with "Authorization: Bearer <TEACHER_PASSWORD>" -> every attempt, newest first.
// Each attempt is one blob whose *name* holds the row (base64url JSON), so GET is one list() call per 1000 attempts, no reads.
import { put, list } from "@vercel/blob";
import { createHash, timingSafeEqual, randomBytes } from "node:crypto";

const PREFIX = "scores/";
const json = (body, status = 200) => Response.json(body, { status, headers: { "Cache-Control": "no-store" } });
const int = (v, lo, hi) => Number.isInteger(v) && v >= lo && v <= hi;

export async function POST(request) {
  let b;
  try { b = await request.json(); } catch { return json({ error: "Bad request" }, 400); }
  const first = String(b?.first ?? "").trim().replace(/\s+/g, " ").slice(0, 24);
  const initial = String(b?.initial ?? "").trim().slice(0, 1).toUpperCase();
  const period = String(b?.period ?? "").trim().slice(0, 3);
  if (!/^[\p{L}][\p{L}' -]*$/u.test(first) || !/^\p{L}$/u.test(initial) || !/^[1-8]$/.test(period)
      || !int(b.total, 1, 60) || !int(b.score, 0, b.total) || !Array.isArray(b.missed) || b.missed.length > b.total
      || !b.missed.every(n => int(n, 1, b.total))) return json({ error: "First name, last initial, period and score are required" }, 400);
  const row = { t: new Date().toISOString(), f: first, i: initial, p: period, pg: String(b.page ?? "").slice(0, 160),
    ti: String(b.title ?? "").slice(0, 120), s: b.score, n: b.total, m: b.missed };
  const name = Buffer.from(JSON.stringify(row)).toString("base64url");
  await put(`${PREFIX}${name}.${randomBytes(4).toString("hex")}.json`, "{}", { access: "private", contentType: "application/json", addRandomSuffix: false });
  return json({ saved: true });
}

const hash = s => createHash("sha256").update(String(s)).digest();
export async function GET(request) {
  const pw = process.env.TEACHER_PASSWORD, given = (request.headers.get("authorization") || "").replace(/^Bearer /, "");
  if (!pw || !timingSafeEqual(hash(pw), hash(given))) return json({ error: "Wrong password" }, 401);
  const rows = [];
  let cursor;
  do {
    const page = await list({ prefix: PREFIX, cursor, limit: 1000 });
    for (const x of page.blobs) {
      try { rows.push(JSON.parse(Buffer.from(x.pathname.slice(PREFIX.length).split(".")[0], "base64url").toString())); } catch {}
    }
    cursor = page.cursor;
  } while (cursor);
  return json(rows.sort((a, b) => b.t.localeCompare(a.t)));
}
