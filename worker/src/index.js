// 7am AI tilmelding: dobbelt opt-in uden database (D1 bruges kun til anonym besøgsstatistik).
// POST /subscribe  -> sender en bekræftelsesmail med et signeret link
// GET  /confirm    -> tjekker signaturen og lægger kontakten i præcis ét af Resends fire segmenter (dagligt/ugentligt, EN/DA)
// Afmelding klares af Resend via {{{RESEND_UNSUBSCRIBE_URL}}} i hver udsendelse.
// POST /hit        -> anonym besøgsstatistik i D1 "7amai-stats" (se schema.sql), læses af worker/stats
// Cron 06:30       -> mailer redaktøren (secret ALERT_TO), hvis dagens dato mangler i .agent/sent.log

import { WorkerEntrypoint } from "cloudflare:workers";
import { subscriberStats } from "./subscribers.js";

// Kun til dashboardet (worker/stats) via service binding: en navngiven entrypoint kan ikke nås over HTTP.
export class Stats extends WorkerEntrypoint {
  async subscribers(days) {
    return subscriberStats(this.env, days);
  }
}

const MAX_AGE_SECONDS = 72 * 3600;
const EMAIL_RE = /^[^\s@<>()[\]\\,;:"]+@[^\s@<>()[\]\\,;:"]+\.[a-z]{2,}$/i;

// Nøglerne er også dem, /broadcast tager imod som lang.
const segmentsOf = (env) => ({ en: env.SEGMENT_EN, da: env.SEGMENT_DA, "weekly-en": env.SEGMENT_WEEKLY_EN, "weekly-da": env.SEGMENT_WEEKLY_DA });
const segmentKey = (lang, weekly) => `${weekly ? "weekly-" : ""}${lang === "da" ? "da" : "en"}`;

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const cors = {
      "Access-Control-Allow-Origin": env.SITE,
      "Access-Control-Allow-Methods": "POST, OPTIONS",
      "Access-Control-Allow-Headers": "Content-Type",
    };

    if (request.method === "OPTIONS") return new Response(null, { status: 204, headers: cors });
    if (url.pathname === "/hit" && request.method === "POST") return hit(request, env, cors);
    // Uden hemmeligheder kører intet: et link signeret med en tom eller gætbar nøgle ville kunne forfalskes.
    if (!env.SIGNING_SECRET || env.SIGNING_SECRET.length < 32 || !env.RESEND_API_KEY) {
      return new Response(JSON.stringify({ ok: false, error: "not_configured" }), { status: 503, headers: { ...cors, "Content-Type": "application/json" } });
    }
    if (url.pathname === "/subscribe" && request.method === "POST") return subscribe(request, env, url, cors);
    if (url.pathname === "/confirm" && request.method === "GET") return confirm(url, env);
    if (url.pathname === "/broadcast" && request.method === "POST") return broadcast(request, env);
    return new Response("Not found", { status: 404 });
  },
  async scheduled(event, env) {
    await watchIssue(new Date(event.scheduledTime), env);
  },
};

// Kører uden om Claude, så alarmen også virker, når ugegrænsen er brugt op.
// Cron er UTC og rammer to gange; kun den, der er kl. 06 dansk tid, gør noget (sommer- og vintertid).
async function watchIssue(now, env) {
  const p = Object.fromEntries(new Intl.DateTimeFormat("en-CA", {
    timeZone: "Europe/Copenhagen", year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", hourCycle: "h23",
  }).formatToParts(now).map((x) => [x.type, x.value]));
  if (p.hour !== "06") return;
  if (!env.ALERT_TO || !env.RESEND_API_KEY) throw new Error("alarm: ALERT_TO eller RESEND_API_KEY mangler");

  const day = `${p.year}-${p.month}-${p.day}`;
  const missing = async (log, what) => {
    try {
      const res = await fetch(`${log}?t=${now.getTime()}`);
      if (!res.ok) return `Kunne ikke læse loggen (HTTP ${res.status}), så det er ukendt, om ${what} ${day} er sendt.`;
      return (await res.text()).split("\n").some((line) => line.trim() === day) ? "" : `Ikke sendt: ${what} ${day}. Datoen manglede i loggen kl. 06:30.`;
    } catch (e) {
      return `Kunne ikke læse loggen (${e.message}), så det er ukendt, om ${what} ${day} er sendt.`;
    }
  };
  const sunday = new Date(`${day}T12:00:00Z`).getUTCDay() === 0;
  const problem = [
    await missing(env.SENT_LOG, "udgaven"),
    sunday && env.SEGMENT_WEEKLY_EN ? await missing(env.SENT_WEEKLY_LOG, "ugeudgaven") : "",
  ].filter(Boolean).join("\n");
  if (!problem) return;

  const text = `${problem}\n\nKørslerne: https://claude.ai/code/routines\nUdkast og PR'er: https://github.com/Repzei/7amai/pulls\n\nTjek først, om Claude-planens ugegrænse er brugt op. Når der er plads igen samme dag: kør routinen "7am AI · udkast" (hvis der ingen PR er), og derefter "7am AI · SEN AFSENDELSE (manuel)".`;
  const res = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { Authorization: `Bearer ${String(env.RESEND_API_KEY).trim()}`, "Content-Type": "application/json" },
    body: JSON.stringify({ from: env.FROM, to: [String(env.ALERT_TO).trim()], subject: `7am AI: tjek udgaven ${day}`, text }),
  });
  if (!res.ok) throw new Error(`alarm: Resend ${res.status} ${(await res.text()).slice(0, 200)}`);
}

// Anonym besøgsstatistik: kun tal, intet om personen (ingen IP, user agent eller klokkeslæt gemmes).
// Siden sender med sendBeacon som text/plain, så browseren ikke laver en CORS-preflight.
const HIT_SOURCES = new Set(["mail", "bluesky", "threads", "forward", "share", "search", "social", "other", "direct", "internal"]);
async function hit(request, env, cors) {
  const done = (status) => new Response(null, { status, headers: cors });
  if (request.headers.get("Origin") !== env.SITE) return done(403);
  if (!env.DB) return done(204);
  let b;
  try {
    const raw = await request.text();
    if (raw.length > 1000) return done(413);
    b = JSON.parse(raw);
  } catch { return done(400); }

  const path = String(b.p || "");
  const seconds = Math.round(Number(b.t));
  const scroll = Math.round(Number(b.y));
  if (!/^\/[a-z0-9\/._-]{0,120}$/i.test(path) || !Number.isFinite(seconds) || !Number.isFinite(scroll)) return done(400);
  const lang = b.l === "da" ? "da" : "en";
  const src = HIT_SOURCES.has(b.s) ? b.s : "other";
  const day = new Intl.DateTimeFormat("en-CA", { timeZone: "Europe/Copenhagen" }).format(new Date());

  await env.DB.prepare("INSERT INTO visits (day, path, lang, src, seconds, scroll) VALUES (?, ?, ?, ?, ?, ?)")
    .bind(day, path, lang, src, Math.min(Math.max(seconds, 0), 1800), Math.min(Math.max(scroll, 0), 100))
    .run();
  return done(204);
}

// Mindste adgang: agenten har ikke Resend-nøglen med fuld adgang. Den kan kun bede workeren
// om at sende dagens udgave til et af 7am AI-segmenterne (BROADCAST_TOKEN som network secret).
async function broadcast(request, env) {
  const json = (status, body) => new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json" } });
  const given = (request.headers.get("Authorization") || "").replace(/^Bearer\s+/i, "");
  if (!env.BROADCAST_TOKEN || !(await sameSecret(given, env.BROADCAST_TOKEN))) return json(401, { ok: false, error: "unauthorized" });

  let b;
  try { b = await request.json(); } catch { return json(400, { ok: false, error: "bad_request" }); }
  const segments = segmentsOf(env);
  const segment = typeof b.lang === "string" && Object.hasOwn(segments, b.lang) ? segments[b.lang] : "";
  if (!segment || !b.subject || !b.html) return json(400, { ok: false, error: "missing_fields" });

  // Samme udgave må aldrig gå ud to gange (fx sen afsendelse efter en kørsel, der nåede at sende, men ikke at logge).
  // Testmails ([TEST]) tæller ikke. Er databasen nede, sendes der som normalt: en udgave er vigtigere end spærren.
  const day = new Intl.DateTimeFormat("en-CA", { timeZone: "Europe/Copenhagen" }).format(new Date());
  let claimed = false;
  if (env.DB && !String(b.subject).startsWith("[TEST]")) {
    try {
      await env.DB.prepare("CREATE TABLE IF NOT EXISTS sends (day TEXT NOT NULL, lang TEXT NOT NULL, PRIMARY KEY (day, lang))").run();
      const r = await env.DB.prepare("INSERT OR IGNORE INTO sends (day, lang) VALUES (?, ?)").bind(day, b.lang).run();
      if (r.meta.changes === 0) return json(200, { ok: true, skipped: "already_sent" });
      claimed = true;
    } catch (e) { console.log("sends-spærren virkede ikke", e.message); }
  }
  const release = async () => {
    if (!claimed) return;
    try { await env.DB.prepare("DELETE FROM sends WHERE day = ? AND lang = ?").bind(day, b.lang).run(); } catch (e) { console.log("sends-spærren blev ikke fjernet", e.message); }
  };

  const unsub = b.lang.endsWith("da") ? "Afmeld" : "Unsubscribe";
  const footer = `<p style="font-family:Helvetica,Arial,sans-serif;font-size:12px;color:#51585F;text-align:center;margin:16px 0;"><a href="{{{RESEND_UNSUBSCRIBE_URL}}}" style="color:#51585F;">${unsub}</a></p>`;
  const html = b.html.includes("{{{RESEND_UNSUBSCRIBE_URL}}}") ? b.html : b.html.replace(/<\/body>/i, `${footer}</body>`);
  const text = `${b.text || ""}\n\n${unsub}: {{{RESEND_UNSUBSCRIBE_URL}}}`;

  const res = await fetch("https://api.resend.com/broadcasts", {
    method: "POST",
    headers: { Authorization: `Bearer ${String(env.RESEND_API_KEY).trim()}`, "Content-Type": "application/json" },
    // Resend tillader højst 70 tegn i det interne navn; emnet (det læserne ser) forkortes aldrig her.
    body: JSON.stringify({ segment_id: segment, from: env.FROM, subject: String(b.subject).slice(0, 200), html, text, name: String(b.name || b.subject).slice(0, 70), send: true }),
  });
  const out = await res.text();
  // Kun et klart afslag (4xx) fjerner spærren. Ved 5xx eller netværksfejl kan mailen være sendt alligevel.
  if (res.status >= 400 && res.status < 500) await release();
  // Et segment uden tilmeldte (fx det danske i starten) er ikke en fejl: der er bare ingen at sende til.
  if (res.status === 422 && /no contacts/i.test(out)) return json(200, { ok: true, skipped: "empty_segment" });
  return json(res.ok ? 200 : 502, res.ok ? { ok: true, resend: JSON.parse(out || "{}") } : { ok: false, error: "resend_failed", detail: out.slice(0, 300) });
}

// Sammenligner hemmeligheder uden at afsløre noget via svartid.
async function sameSecret(a, b) {
  const k = await hmacKey("cmp");
  const [x, y] = await Promise.all([crypto.subtle.sign("HMAC", k, enc.encode(a)), crypto.subtle.sign("HMAC", k, enc.encode(b))]);
  const ua = new Uint8Array(x), ub = new Uint8Array(y);
  let d = 0;
  for (let i = 0; i < ua.length; i++) d |= ua[i] ^ ub[i];
  return d === 0;
}

async function subscribe(request, env, url, cors) {
  const json = (status, body) => new Response(JSON.stringify(body), { status, headers: { ...cors, "Content-Type": "application/json" } });
  let data;
  try {
    data = request.headers.get("Content-Type")?.includes("application/json")
      ? await request.json()
      : Object.fromEntries(await request.formData());
  } catch {
    return json(400, { ok: false, error: "bad_request" });
  }

  // Honeypot: et skjult felt, som kun bots udfylder. Svar "ok", så de ikke lærer noget.
  if (data.website) return json(200, { ok: true });

  const email = String(data.email || "").trim().toLowerCase();
  const lang = data.lang === "da" ? "da" : "en";
  if (email.length > 254 || !EMAIL_RE.test(email)) return json(400, { ok: false, error: "invalid_email" });
  const weekly = data.freq === "weekly";
  if (weekly && !segmentsOf(env)[segmentKey(lang, weekly)]) return json(503, { ok: false, error: "weekly_not_configured" });

  const token = await sign({ e: email, l: lang, t: Math.floor(Date.now() / 1000), ...(weekly && { f: "w" }) }, env.SIGNING_SECRET);
  const link = `${url.origin}/confirm?token=${encodeURIComponent(token)}`;
  const mail = confirmationMail(lang, link, env.SITE, weekly);

  const res = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { Authorization: `Bearer ${String(env.RESEND_API_KEY).trim()}`, "Content-Type": "application/json" },
    body: JSON.stringify({ from: env.FROM, to: [email], subject: mail.subject, html: mail.html, text: mail.text }),
  });
  if (!res.ok) {
    const detail = await res.text();
    const k = String(env.RESEND_API_KEY); console.log("resend /emails fejlede", res.status, detail.slice(0, 300), "noegle: laengde", k.trim().length, "re_", k.trim().startsWith("re_"), "mellemrum", /\s/.test(k));
    return json(502, { ok: false, error: "send_failed", status: res.status });
  }
  return json(200, { ok: true });
}

async function confirm(url, env) {
  const go = (lang, status) => Response.redirect(`${env.SITE}${lang === "da" ? "/da" : ""}/welcome/${status ? `?s=${status}` : ""}`, 302);
  const payload = await verify(url.searchParams.get("token") || "", env.SIGNING_SECRET);
  if (!payload) return go("en", "invalid");
  if (Math.floor(Date.now() / 1000) - payload.t > MAX_AGE_SECONDS) return go(payload.l, "expired");

  const segments = segmentsOf(env);
  const key = segmentKey(payload.l, payload.f === "w");
  const segment = segments[key];
  if (!segment) return go(payload.l, "error");

  const auth = { Authorization: `Bearer ${String(env.RESEND_API_KEY).trim()}`, "Content-Type": "application/json" };
  // Resend tillader få kald i sekundet: prøv igen ved 429, 5xx og netværksfejl. Alle kaldene kan gentages uden skade.
  const call = async (method, path, body) => {
    for (let attempt = 1; ; attempt++) {
      const r = await fetch(`https://api.resend.com/contacts${path}`, { method, headers: auth, body: body && JSON.stringify(body) })
        .catch(() => ({ ok: false, status: 0 }));
      if (attempt === 3 || (r.status !== 0 && r.status !== 429 && r.status < 500)) return r;
      await new Promise((done) => setTimeout(done, 700 * attempt));
    }
  };
  const contact = `/${encodeURIComponent(payload.e)}`;

  const res = await call("POST", "", { email: payload.e, unsubscribed: false, segments: [{ id: segment }] });
  // Findes kontakten allerede (fx en, der har afmeldt sig og tilmelder sig igen), så slå den til igen.
  if (!res.ok && !(await call("PATCH", contact, { unsubscribed: false })).ok) return go(payload.l, "error");
  // En eksisterende kontakt får ikke nødvendigvis segmentet via POST. Tilføj før fjern, så en fejl aldrig efterlader læseren uden mail.
  // Resends svar, når kontakten allerede er i segmentet, er ikke dokumenteret: slå op, før det kaldes en fejl.
  if (!(await call("POST", `${contact}/segments/${segment}`)).ok) {
    const list = await call("GET", `${contact}/segments`);
    const found = list.ok ? (await list.json().catch(() => ({}))).data : [];
    if (!Array.isArray(found) || !found.some((s) => s.id === segment)) return go(payload.l, "error");
  }
  let moved = true;
  for (const [other, id] of Object.entries(segments)) {
    if (!id || id === segment) continue;
    const del = await call("DELETE", `${contact}/segments/${id}`);
    if (!del.ok && del.status !== 404) { moved = false; console.log("kontakten blev ikke fjernet fra segmentet", other, del.status); }
  }
  // Ellers ville læseren få begge mails. Linket kan bruges igen.
  if (!moved) return go(payload.l, "error");
  return go(payload.l, payload.f === "w" ? "weekly" : "");
}

// --- signerede tokens (HMAC-SHA256), så bekræftelseslinket ikke kan forfalskes ---
const enc = new TextEncoder();
const b64url = (buf) => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const unb64url = (s) => Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/")), (c) => c.charCodeAt(0));
const hmacKey = (secret) => crypto.subtle.importKey("raw", enc.encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign", "verify"]);

async function sign(payload, secret) {
  const body = b64url(enc.encode(JSON.stringify(payload)));
  const sig = await crypto.subtle.sign("HMAC", await hmacKey(secret), enc.encode(body));
  return `${body}.${b64url(sig)}`;
}

async function verify(token, secret) {
  const [body, sig] = token.split(".");
  if (!body || !sig) return null;
  try {
    const ok = await crypto.subtle.verify("HMAC", await hmacKey(secret), unb64url(sig), enc.encode(body));
    if (!ok) return null;
    const p = JSON.parse(new TextDecoder().decode(unb64url(body)));
    return typeof p.e === "string" && typeof p.t === "number" ? p : null;
  } catch {
    return null;
  }
}

// --- bekræftelsesmailen (Kildesporet, se DESIGN.md; mail-sikre skrifttyper) ---
function confirmationMail(lang, link, site, weekly) {
  const t = lang === "da"
    ? { subject: "Bekræft din tilmelding til 7am AI", h: "Bekræft din tilmelding", p: "Tryk på knappen, så får du hver morgen før kl. 7 dagens AI-nyheder på 7 minutter, med kilden ved hver historie.", b: "Bekræft tilmelding", n: "Har du ikke bedt om det, kan du bare ignorere mailen. Linket virker i 3 døgn." }
    : { subject: "Confirm your 7am AI subscription", h: "Confirm your subscription", p: "Tap the button and you will get daily AI news before 7am every morning, in 7 minutes, every story sourced.", b: "Confirm subscription", n: "If you did not ask for this, just ignore this email. The link works for 3 days." };
  if (weekly) t.p = lang === "da"
    ? "Tryk på knappen, så får du hver søndag morgen før kl. 7 ugens vigtigste AI-historier fra vores syv udgaver, og hvor hver sag står."
    : "Tap the button and every Sunday morning before 7am you will get the week's most important AI stories from our seven issues, and where each one stands.";
  const html = `<!DOCTYPE html><html><body style="margin:0;padding:0;background:#FFFFFF;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td align="center" style="padding:16px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:560px;font-family:Arial,Helvetica,sans-serif;color:#14171A;"><tr><td style="padding:0 0 10px;border-bottom:3px solid #14171A;font-size:24px;line-height:1.1;font-weight:700;">7am AI</td></tr><tr><td style="padding:20px 0;"><h1 style="font-size:24px;line-height:1.16;margin:0 0 10px;">${t.h}</h1><p style="font-size:16px;line-height:1.5;margin:0 0 20px;">${t.p}</p><a href="${link}" style="display:inline-block;background:#1F3FBF;color:#FFFFFF;text-decoration:none;font-weight:700;font-size:16px;line-height:1.2;padding:12px 20px;border-radius:4px;">${t.b}</a><p style="font-size:14px;line-height:1.5;color:#51585F;margin:20px 0 0;">${t.n}</p></td></tr></table></td></tr></table></body></html>`;
  const text = `${t.h}\n\n${t.p}\n\n${t.b}: ${link}\n\n${t.n}`;
  return { subject: t.subject, html, text };
}
