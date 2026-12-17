"""Local Web UI (pure asyncio HTTP + SSE) for open-reach.

Works completely offline (no external CDN assets) and binds to 127.0.0.1 by default.
SAFETY NOTICE: Exposes ONLY read-only SOS session status; no SOS trigger/cancel endpoints exist.
"""
from __future__ import annotations

import asyncio
import html
import json
import time
import uuid as uuid_mod
import webbrowser
from typing import Any

from .client import InReachClient, scan_garmin_devices
from .models import (
  EMERGENCY_STATUS_NAMES,
  decode_mediums,
  decode_message_status,
  message_pb_to_dict,
  normalize_contact_dict,
  uuid_pb_to_str,
)
from .pb import gdi_smart_pb2
from .protobuf import fmt_ts

INDEX_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>open-reach — Garmin inReach BLE Console</title>
<style>
  :root {
    --bg: #0f1419; --panel: #161d24; --panel2: #1d2730; --border: #2a3744;
    --text: #e6edf3; --muted: #8b9bb0; --accent: #38bdf8; --accent2: #0ea5e9;
    --sat: #a78bfa; --net: #34d399; --warn: #fbbf24; --danger: #f87171;
    --out-bg: #16324f; --in-bg: #1e293b;
    --sidebar-w: 268px;
  }
  * { box-sizing: border-box; }
  html, body { height: 100%; overflow: hidden; }
  body {
    margin: 0;
    font: 14px/1.45 -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    background: var(--bg);
    color: var(--text);
    height: 100vh;
    height: 100dvh;
    display: flex;
    flex-direction: column;
    -webkit-text-size-adjust: 100%;
  }

  /* Header */
  header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px 12px;
    padding: 9px 14px;
    background: var(--panel);
    border-bottom: 1px solid var(--border);
    flex-wrap: wrap;
    flex-shrink: 0;
  }
  .header-left {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
    min-width: 0;
  }
  .brand {
    font-weight: 700;
    font-size: 15px;
    letter-spacing: .3px;
    color: var(--accent);
    display: flex;
    align-items: center;
    gap: 6px;
    white-space: nowrap;
  }
  .pills {
    display: flex;
    align-items: center;
    gap: 6px;
    flex-wrap: wrap;
  }
  .pill {
    padding: 2px 8px;
    border-radius: 999px;
    font-size: 11.5px;
    font-weight: 600;
    background: var(--panel2);
    border: 1px solid var(--border);
    color: var(--muted);
    white-space: nowrap;
  }
  .pill.ok { color: var(--net); border-color: rgba(52,211,153,.4); }
  .pill.warn { color: var(--warn); border-color: rgba(251,191,36,.4); }
  .pill.danger { color: #fff; background: #b91c1c; border-color: #ef4444; animation: pulse 1.2s infinite; }
  @keyframes pulse { 0%,100% { opacity: 1; } 50% { opacity: .65; } }

  .header-controls {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
  }
  .ble-device-group {
    display: flex;
    align-items: center;
    gap: 8px;
  }
  #dev-select { min-width: 185px; max-width: 260px; }
  .mobile-only { display: none; }

  button {
    background: var(--panel2);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 7px;
    padding: 6px 11px;
    min-height: 34px;
    font: inherit;
    cursor: pointer;
    font-weight: 500;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 5px;
    white-space: nowrap;
    touch-action: manipulation;
  }
  button:hover { border-color: var(--accent); }
  button.primary { background: var(--accent2); border-color: var(--accent2); color: #04131c; font-weight: 600; }
  button.primary:hover { background: var(--accent); }
  button.icon-btn { padding: 5px 9px; min-width: 34px; font-size: 15px; line-height: 1; }
  button.sm { min-height: 28px; padding: 3px 9px; font-size: 12px; }
  button:disabled { opacity: .5; cursor: not-allowed; }
  input, select, textarea {
    background: var(--bg);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 7px;
    padding: 7px 10px;
    min-height: 34px;
    font: inherit;
  }
  input[type="checkbox"] { min-height: 16px; width: 16px; height: 16px; margin: 0; accent-color: var(--accent); }
  input:focus, textarea:focus, select:focus { outline: none; border-color: var(--accent); }

  /* Tabs */
  nav.tabs {
    display: flex;
    gap: 4px;
    padding: 6px 14px 0;
    background: var(--panel);
    border-bottom: 1px solid var(--border);
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
    scrollbar-width: none;
    flex-shrink: 0;
  }
  nav.tabs::-webkit-scrollbar { display: none; }
  nav.tabs button {
    border-radius: 7px 7px 0 0;
    border-bottom: none;
    padding: 7px 13px;
    min-height: 34px;
    color: var(--muted);
    background: transparent;
    border-color: transparent;
    flex-shrink: 0;
  }
  nav.tabs button.active { background: var(--bg); color: var(--text); border-color: var(--border); }

  main { flex: 1; min-height: 0; overflow: hidden; display: flex; }
  .view { display: none; width: 100%; height: 100%; overflow: hidden; position: relative; }
  .view.active { display: flex; }

  /* Messages layout + collapsible sidebar */
  .sidebar-backdrop {
    display: none;
    position: absolute;
    inset: 0;
    background: rgba(4, 9, 14, 0.62);
    z-index: 30;
  }
  .sidebar {
    width: var(--sidebar-w);
    flex-shrink: 0;
    border-right: 1px solid var(--border);
    background: var(--panel);
    display: flex;
    flex-direction: column;
    overflow: hidden;
    transition: width .18s ease, opacity .16s ease, transform .2s ease;
  }
  #view-messages.sidebar-collapsed .sidebar {
    width: 0;
    border-right-width: 0;
    opacity: 0;
    pointer-events: none;
  }
  .sidebar-hdr {
    padding: 9px 11px;
    border-bottom: 1px solid var(--border);
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 6px;
    font-weight: 600;
    font-size: 13px;
    color: var(--muted);
    flex-shrink: 0;
  }
  .sidebar-hdr-actions { display: flex; align-items: center; gap: 6px; }
  .thread-list { flex: 1; overflow-y: auto; -webkit-overflow-scrolling: touch; }
  .thread-item {
    padding: 10px 12px;
    border-bottom: 1px solid rgba(42,55,68,.5);
    cursor: pointer;
    transition: background .12s ease;
  }
  .thread-item:hover { background: var(--panel2); }
  .thread-item.active { background: var(--out-bg); border-left: 3px solid var(--accent); padding-left: 9px; }
  .thread-title { font-weight: 600; display: flex; justify-content: space-between; align-items: center; gap: 6px; }
  .thread-name { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .thread-count { color: var(--muted); font-size: 11px; flex-shrink: 0; }
  .thread-sub { font-size: 12px; color: var(--muted); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; margin-top: 2px; }

  .chat-pane { flex: 1; min-width: 0; display: flex; flex-direction: column; overflow: hidden; }
  .chat-hdr {
    padding: 8px 14px;
    border-bottom: 1px solid var(--border);
    background: var(--panel);
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    flex-shrink: 0;
  }
  .chat-hdr-left {
    display: flex;
    align-items: center;
    gap: 10px;
    min-width: 0;
    flex: 1;
  }
  .chat-title-wrap { min-width: 0; display: flex; align-items: baseline; gap: 8px; flex-wrap: wrap; }
  #chat-title { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; max-width: 100%; }
  #chat-sub { font-size: 12px; color: var(--muted); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .chat-safety { font-size: 12px; color: var(--muted); white-space: nowrap; flex-shrink: 0; }

  .chat-msgs {
    flex: 1;
    min-height: 0;
    overflow-y: auto;
    -webkit-overflow-scrolling: touch;
    padding: 14px 16px;
    display: flex;
    flex-direction: column;
    gap: 10px;
  }
  .bubble {
    max-width: min(74%, 640px);
    padding: 10px 13px;
    border-radius: 12px;
    border: 1px solid var(--border);
  }
  .bubble.out { align-self: flex-end; background: var(--out-bg); border-color: rgba(56,189,248,.35); }
  .bubble.in { align-self: flex-start; background: var(--in-bg); }
  .bubble-text { white-space: pre-wrap; word-break: break-word; font-size: 14px; }
  .bubble-meta { margin-top: 6px; font-size: 11px; color: var(--muted); display: flex; gap: 6px 8px; flex-wrap: wrap; align-items: center; }
  .badge { padding: 1px 6px; border-radius: 4px; font-weight: 600; font-size: 10px; text-transform: uppercase; }
  .badge.sat { background: rgba(167,139,250,.18); color: var(--sat); }
  .badge.net { background: rgba(52,211,153,.18); color: var(--net); }
  .badge.pend { background: rgba(251,191,36,.18); color: var(--warn); }

  .compose {
    padding: 10px 14px max(10px, env(safe-area-inset-bottom));
    border-top: 1px solid var(--border);
    background: var(--panel);
    display: flex;
    flex-direction: column;
    gap: 8px;
    flex-shrink: 0;
  }
  .compose-meta-row { display: flex; gap: 8px; align-items: center; flex-wrap: wrap; }
  #send-to { flex: 1 1 200px; min-width: 0; }
  #qt-select { flex: 0 1 190px; min-width: 0; max-width: 100%; }
  .gps-toggle {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 12px;
    color: var(--muted);
    cursor: pointer;
    white-space: nowrap;
    user-select: none;
  }
  .compose-input-row { display: flex; gap: 8px; align-items: flex-end; }
  .compose textarea {
    flex: 1;
    min-width: 0;
    min-height: 44px;
    max-height: 120px;
    resize: vertical;
    line-height: 1.4;
  }
  .compose-actions { display: flex; flex-direction: column; align-items: flex-end; gap: 4px; flex-shrink: 0; }
  .char-count { font-size: 11.5px; color: var(--muted); }

  /* Generic scroll views */
  .scroll-view { flex: 1; min-width: 0; overflow-y: auto; -webkit-overflow-scrolling: touch; padding: 16px 20px; }
  .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(280px, 100%), 1fr)); gap: 14px; }
  .card { background: var(--panel); border: 1px solid var(--border); border-radius: 10px; padding: 14px; min-width: 0; }
  .card h3 { margin: 0 0 10px; font-size: 14px; color: var(--accent); }
  .card-hdr { display: flex; justify-content: space-between; align-items: center; gap: 8px; margin-bottom: 10px; flex-wrap: wrap; }
  .card-hdr h3 { margin: 0; }
  .card-note { font-size: 12px; color: var(--muted); margin: -4px 0 10px; line-height: 1.4; }
  .editor-box {
    background: var(--bg);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 10px;
    margin-bottom: 10px;
    display: none;
    flex-direction: column;
    gap: 8px;
  }
  .editor-box.open { display: flex; }
  .editor-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(140px, 1fr)); gap: 8px; }
  .editor-box label { display: flex; flex-direction: column; gap: 3px; font-size: 11.5px; color: var(--muted); }
  .editor-box input { width: 100%; min-width: 0; }
  .editor-actions { display: flex; gap: 6px; justify-content: flex-end; flex-wrap: wrap; }
  .inline-add { display: flex; gap: 6px; margin-bottom: 10px; }
  .inline-add input { flex: 1; min-width: 0; }
  .row-actions { display: flex; gap: 5px; flex-shrink: 0; flex-wrap: wrap; justify-content: flex-end; }
  button.danger-btn { color: var(--danger); border-color: rgba(248,113,113,.35); }
  button.danger-btn:hover { border-color: var(--danger); background: rgba(248,113,113,.1); }
  .kv { display: grid; grid-template-columns: minmax(105px, 140px) 1fr; gap: 6px 10px; font-size: 13px; }
  .kv > div { min-width: 0; word-break: break-word; }
  .kv .k { color: var(--muted); }
  .table-wrap { overflow-x: auto; -webkit-overflow-scrolling: touch; margin: 0 -4px; padding: 0 4px; }
  table { width: 100%; border-collapse: collapse; font-size: 13px; min-width: 440px; }
  th, td { text-align: left; padding: 7px 10px; border-bottom: 1px solid var(--border); white-space: nowrap; }
  th { color: var(--muted); font-weight: 600; }
  .list-row {
    padding: 8px 0;
    border-bottom: 1px solid var(--border);
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
  }
  .list-row:last-child { border-bottom: none; }
  .list-row-main { min-width: 0; word-break: break-word; }
  .log-box { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 12px; background: #0a0e12; border: 1px solid var(--border); border-radius: 8px; padding: 10px; max-height: 360px; overflow-y: auto; }
  .log-line { padding: 2px 0; border-bottom: 1px solid rgba(42,55,68,.3); word-break: break-word; }
  .toast {
    position: fixed;
    bottom: max(16px, env(safe-area-inset-bottom));
    right: 16px;
    background: var(--panel2);
    border: 1px solid var(--accent);
    padding: 10px 14px;
    border-radius: 8px;
    display: none;
    z-index: 99;
    max-width: calc(100vw - 32px);
    box-shadow: 0 6px 20px rgba(0,0,0,.45);
  }

  /* Tablet & Mobile Responsive */
  @media (max-width: 900px) {
    .chat-safety { display: none; }
  }

  @media (max-width: 768px) {
    header { padding: 8px 10px; gap: 8px; }
    .header-left { width: 100%; justify-content: space-between; }
    .pills { gap: 4px; }
    .pill { font-size: 11px; padding: 2px 7px; }
    .header-controls { width: 100%; gap: 6px; }
    .mobile-only { display: inline-flex; }
    .ble-device-group {
      width: 100%;
      order: 2;
      gap: 6px;
    }
    .ble-device-group.collapsed { display: none; }
    #dev-select { flex: 1; min-width: 0; max-width: none; }
    #btn-conn, #btn-sync, #btn-ble-toggle { flex: 1; }

    button { min-height: 38px; padding: 7px 11px; }
    button.icon-btn { min-height: 36px; min-width: 36px; }
    input, select, textarea { font-size: 16px; min-height: 38px; }
    .compose textarea { font-size: 16px; min-height: 44px; max-height: 110px; }

    nav.tabs { padding: 4px 10px 0; }
    nav.tabs button { padding: 7px 11px; font-size: 13px; }

    /* Mobile slide-over conversation drawer */
    #view-messages .sidebar {
      position: absolute;
      top: 0;
      bottom: 0;
      left: 0;
      width: min(300px, 85vw);
      z-index: 40;
      box-shadow: 8px 0 28px rgba(0, 0, 0, .55);
      transform: translateX(0);
      opacity: 1;
      pointer-events: auto;
    }
    #view-messages.sidebar-collapsed .sidebar {
      width: min(300px, 85vw);
      transform: translateX(-105%);
      border-right-width: 1px;
      opacity: 1;
      pointer-events: none;
    }
    #view-messages:not(.sidebar-collapsed) .sidebar-backdrop {
      display: block;
    }

    .chat-hdr { padding: 7px 10px; }
    .chat-msgs { padding: 10px; gap: 8px; }
    .bubble { max-width: 88%; padding: 9px 11px; }
    .compose { padding: 8px 10px max(8px, env(safe-area-inset-bottom)); gap: 6px; }
    #send-to { flex: 1 1 100%; }
    #qt-select { flex: 1 1 140px; }
    .gps-toggle { font-size: 12px; }
    .gps-code { display: none; }

    .scroll-view { padding: 12px; }
    .card { padding: 12px; }
    .kv { grid-template-columns: minmax(95px, 120px) 1fr; font-size: 12.5px; }
    .toast { left: 12px; right: 12px; text-align: center; }
  }
</style>
</head>
<body>
<header>
  <div class="header-left">
    <div class="brand">🛰️ open-reach</div>
    <div class="pills">
      <span id="conn-pill" class="pill">Disconnected</span>
      <span id="batt-pill" class="pill">Batt: —</span>
      <span id="sos-pill" class="pill">SOS: —</span>
      <span id="trk-pill" class="pill">Trk: —</span>
    </div>
  </div>
  <div class="header-controls">
    <div id="ble-device-group" class="ble-device-group">
      <select id="dev-select"><option value="">Auto-discover Garmin BLE</option></select>
      <button id="btn-scan" onclick="doScan()">Scan</button>
    </div>
    <button id="btn-ble-toggle" class="mobile-only" onclick="toggleBleDrawer()" aria-expanded="true">Devices ▾</button>
    <button id="btn-conn" class="primary" onclick="toggleConnect()">Connect</button>
    <button id="btn-sync" onclick="doSync()" disabled>Sync</button>
  </div>
</header>

<nav class="tabs">
  <button class="active" data-tab="messages" onclick="showTab('messages')">Messages</button>
  <button data-tab="contacts" onclick="showTab('contacts')">Contacts &amp; Presets</button>
  <button data-tab="tracks" onclick="showTab('tracks')">GPS Tracks</button>
  <button data-tab="device" onclick="showTab('device')">Device &amp; Events</button>
</nav>

<main>
  <!-- MESSAGES -->
  <section id="view-messages" class="view active">
    <div class="sidebar-backdrop" onclick="setSidebarCollapsed(true)"></div>
    <aside class="sidebar" aria-label="Conversations">
      <div class="sidebar-hdr">
        <span>Conversations</span>
        <div class="sidebar-hdr-actions">
          <button class="sm" onclick="selectThread('__new__')">+ New</button>
          <button class="icon-btn sm" onclick="setSidebarCollapsed(true)" title="Collapse conversations" aria-label="Collapse conversations">‹</button>
        </div>
      </div>
      <div id="thread-list" class="thread-list"></div>
    </aside>
    <div class="chat-pane">
      <div class="chat-hdr">
        <div class="chat-hdr-left">
          <button id="btn-sidebar-toggle" class="icon-btn" onclick="toggleSidebar()" title="Toggle conversations sidebar" aria-label="Toggle conversations sidebar">☰</button>
          <div class="chat-title-wrap">
            <strong id="chat-title">All Messages</strong>
            <span id="chat-sub"></span>
          </div>
        </div>
        <span class="chat-safety">Read-only SOS monitor • Casual messaging only</span>
      </div>
      <div id="chat-msgs" class="chat-msgs"></div>
      <div class="compose">
        <div class="compose-meta-row">
          <input id="send-to" placeholder="Recipient (+15551234567, email, or inReach)">
          <select id="qt-select" onchange="insertQuickText(this)"><option value="">Quick Text…</option></select>
          <label class="gps-toggle">
            <input id="send-gps" type="checkbox" checked> Include GPS <code class="gps-code">(supplyLocation)</code>
          </label>
        </div>
        <div class="compose-input-row">
          <textarea id="send-text" placeholder="Type satellite message (max 160 chars)…" oninput="updateCharCount()" onkeydown="handleComposeKey(event)"></textarea>
          <div class="compose-actions">
            <button id="btn-send" class="primary" onclick="doSend()" disabled>Send</button>
            <span id="char-count" class="char-count">0 / 160</span>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- CONTACTS & PRESETS -->
  <section id="view-contacts" class="view">
    <div class="scroll-view">
      <div class="grid">
        <div class="card">
          <div class="card-hdr">
            <h3>Contacts</h3>
            <button id="btn-add-contact" class="sm" onclick="openContactEditor(-1)">+ Add Contact</button>
          </div>
          <div id="contact-editor" class="editor-box">
            <strong id="ce-title" style="font-size:13px">Add Contact</strong>
            <div class="editor-grid">
              <label>First Name<input id="ce-first" placeholder="Jane"></label>
              <label>Last Name<input id="ce-last" placeholder="Doe"></label>
            </div>
            <label>Organization<input id="ce-org" placeholder="Optional"></label>
            <label>Mobile Phone<input id="ce-mobile" placeholder="+15551234567"></label>
            <label>Email<input id="ce-email" placeholder="jane@example.com"></label>
            <label>inReach Address<input id="ce-inreach" placeholder="user@inreach.garmin.com"></label>
            <div class="editor-actions">
              <button class="sm" onclick="closeContactEditor()">Cancel</button>
              <button id="btn-save-contact" class="sm primary" onclick="saveContactEditor()">Save to inReach</button>
            </div>
          </div>
          <div id="contacts-list"></div>
        </div>

        <div class="card">
          <div class="card-hdr">
            <h3>Check-In / Preset Messages</h3>
            <label class="gps-toggle"><input id="preset-gps" type="checkbox" checked> Include GPS</label>
          </div>
          <div class="card-note">Tap <strong>Send</strong> to transmit a Check-In via satellite (<code>Smart.29</code> <code>preset_mesg_id</code>). On modern Garmin Check-In accounts, recipients apply over satellite while Check-In text for slots 1–3 is expanded by Garmin's server.</div>
          <div id="preset-editor" class="editor-box">
            <strong id="pe-title" style="font-size:13px">Edit Preset</strong>
            <label>Recipients (comma-separated phones, emails, or inReach)<input id="pe-addrs" placeholder="+15551234567, friend@example.com"></label>
            <label>Message Text<input id="pe-text" placeholder="Checking in, everything is okay."></label>
            <div class="editor-actions">
              <button class="sm" onclick="closePresetEditor()">Cancel</button>
              <button id="btn-save-preset" class="sm primary" onclick="savePresetEditor()">Save to inReach</button>
            </div>
          </div>
          <div id="presets-list"></div>
        </div>

        <div class="card">
          <div class="card-hdr">
            <h3>Quick Texts</h3>
          </div>
          <div class="inline-add">
            <input id="qt-new-input" placeholder="Add quick text (e.g. At camp, all good)…" onkeydown="if(event.key==='Enter')addQuickText()">
            <button id="btn-add-qt" class="sm primary" onclick="addQuickText()">Add</button>
          </div>
          <div id="qt-editor" class="editor-box">
            <strong style="font-size:13px">Edit Quick Text</strong>
            <input id="qe-text" placeholder="Quick text message">
            <div class="editor-actions">
              <button class="sm" onclick="closeQtEditor()">Cancel</button>
              <button id="btn-save-qt" class="sm primary" onclick="saveQtEditor()">Save to inReach</button>
            </div>
          </div>
          <div id="quicktexts-list"></div>
        </div>
      </div>
    </div>
  </section>

  <!-- TRACKS -->
  <section id="view-tracks" class="view">
    <div class="scroll-view">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:12px">
        <h3 style="margin:0;color:var(--accent)">Stored GPS Track Points</h3>
        <a href="/api/tracks.gpx" download="open-reach-tracks.gpx"><button>Download GPX</button></a>
      </div>
      <div class="card" style="margin-bottom:14px">
        <svg id="track-svg" viewBox="0 0 600 180" style="width:100%;height:180px;background:#0a0e12;border-radius:6px;display:block"></svg>
      </div>
      <div class="card">
        <div class="table-wrap">
          <table>
            <thead><tr><th>Timestamp</th><th>Latitude</th><th>Longitude</th><th>Altitude (m)</th><th>Fix</th></tr></thead>
            <tbody id="tracks-tbody"></tbody>
          </table>
        </div>
      </div>
    </div>
  </section>

  <!-- DEVICE, WEATHER & EVENTS -->
  <section id="view-device" class="view">
    <div class="scroll-view">
      <div class="grid" style="margin-bottom:14px">
        <div class="card">
          <div class="card-hdr">
            <h3>Device &amp; Account</h3>
            <button id="btn-mbox" class="sm" onclick="doMailboxCheck()" disabled>Check Sat Mailbox</button>
          </div>
          <div id="dev-kv" class="kv"></div>
        </div>
        <div class="card"><h3>Plan &amp; Usage</h3><div id="plan-kv" class="kv"></div></div>
        <div class="card"><h3>Weather Capabilities</h3><div id="weather-kv" class="kv"></div></div>
      </div>
      <div class="card">
        <h3>Live Protocol Events (SSE)</h3>
        <div id="event-log" class="log-box"></div>
      </div>
    </div>
  </section>
</main>
<div id="toast" class="toast"></div>

<script>
let STATE = null;
let ACTIVE_THREAD = "__all__";
let EDIT_CONTACT_IDX = null;
let EDIT_PRESET_IDX = null;
let EDIT_QT_IDX = null;
const MOBILE_MQ = window.matchMedia("(max-width: 768px)");
let BLE_DRAWER_USER_SET = false;

function isMobile() { return MOBILE_MQ.matches; }

function setSidebarCollapsed(collapsed, savePref = false) {
  const view = document.getElementById("view-messages");
  view.classList.toggle("sidebar-collapsed", collapsed);
  const btn = document.getElementById("btn-sidebar-toggle");
  if (btn) btn.setAttribute("aria-expanded", String(!collapsed));
  if (savePref && !isMobile()) {
    try { localStorage.setItem("openreach.sidebarCollapsed", collapsed ? "1" : "0"); } catch (_) {}
  }
}

function toggleSidebar() {
  const view = document.getElementById("view-messages");
  setSidebarCollapsed(!view.classList.contains("sidebar-collapsed"), true);
}

function initSidebarLayout() {
  if (isMobile()) {
    setSidebarCollapsed(true, false);
  } else {
    let saved = false;
    try { saved = localStorage.getItem("openreach.sidebarCollapsed") === "1"; } catch (_) {}
    setSidebarCollapsed(saved, false);
  }
}

function setBleDrawerCollapsed(collapsed) {
  const grp = document.getElementById("ble-device-group");
  const btn = document.getElementById("btn-ble-toggle");
  if (!grp || !btn) return;
  grp.classList.toggle("collapsed", collapsed);
  btn.textContent = collapsed ? "Devices ▾" : "Devices ▴";
  btn.setAttribute("aria-expanded", String(!collapsed));
}

function toggleBleDrawer() {
  BLE_DRAWER_USER_SET = true;
  const grp = document.getElementById("ble-device-group");
  setBleDrawerCollapsed(!grp.classList.contains("collapsed"));
}

MOBILE_MQ.addEventListener("change", () => {
  initSidebarLayout();
  if (!isMobile()) setBleDrawerCollapsed(false);
  else if (!BLE_DRAWER_USER_SET && STATE?.connected) setBleDrawerCollapsed(true);
});

function toast(msg) {
  const el = document.getElementById("toast");
  el.textContent = msg;
  el.style.display = "block";
  clearTimeout(window._t);
  window._t = setTimeout(() => el.style.display = "none", 3500);
}

function esc(s) {
  return String(s ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
}

function showTab(name) {
  document.querySelectorAll("nav.tabs button").forEach(b => b.classList.toggle("active", b.dataset.tab === name));
  document.querySelectorAll("main .view").forEach(v => v.classList.toggle("active", v.id === "view-" + name));
  if (name !== "messages" && isMobile()) setSidebarCollapsed(true);
}

function contactNameFor(addr) {
  if (!STATE || !addr) return addr || "(unknown)";
  for (const c of (STATE.contacts || [])) {
    if (c.mobile === addr || c.email === addr || c.inreach === addr) return c.name;
  }
  return addr;
}

function render() {
  if (!STATE) return;
  const conn = STATE.connected;
  const pill = document.getElementById("conn-pill");
  pill.textContent = conn ? (STATE.demo_mode ? "Demo" : "Connected") : "Disconnected";
  pill.className = "pill " + (conn ? "ok" : "");
  document.getElementById("btn-conn").textContent = conn ? "Disconnect" : "Connect";
  document.getElementById("btn-sync").disabled = !conn;
  document.getElementById("btn-send").disabled = !conn;
  document.getElementById("btn-mbox").disabled = !conn;
  document.getElementById("btn-add-contact").disabled = !conn;
  document.getElementById("btn-add-qt").disabled = !conn;

  if (isMobile() && !BLE_DRAWER_USER_SET) {
    setBleDrawerCollapsed(!!conn);
  }

  document.getElementById("batt-pill").textContent = "Batt: " + (STATE.battery_pct != null ? STATE.battery_pct + "%" : "—");
  const sos = STATE.device?.sos_status || "—";
  const sosEl = document.getElementById("sos-pill");
  sosEl.textContent = "SOS: " + sos;
  sosEl.className = "pill " + (sos === "OFF" ? "ok" : (["DECLARED","CONFIRMED","ATTEMPTING_TO_CANCEL"].includes(sos) ? "danger" : ""));

  const trk = STATE.tracking?.tracking_state || "—";
  const trkEl = document.getElementById("trk-pill");
  trkEl.textContent = "Trk: " + trk;
  trkEl.className = "pill " + (trk === "NORMAL" ? "ok" : (trk === "EMERGENCY" ? "danger" : ""));

  renderThreads();
  renderMessages();
  renderContacts();
  renderTracks();
  renderDevice();
}

function renderThreads() {
  const msgs = STATE.messages || [];
  const byAddr = new Map();
  for (const m of msgs) {
    const a = m.address || "(unknown)";
    if (!byAddr.has(a)) byAddr.set(a, []);
    byAddr.get(a).push(m);
  }
  const el = document.getElementById("thread-list");
  let html = `<div class="thread-item ${ACTIVE_THREAD==='__all__'?'active':''}" onclick="selectThread('__all__')">
    <div class="thread-title"><span class="thread-name">All Messages</span><span class="thread-count">${msgs.length}</span></div>
    <div class="thread-sub">Combined device history</div>
  </div>`;
  for (const [addr, list] of byAddr.entries()) {
    const last = list[list.length - 1];
    html += `<div class="thread-item ${ACTIVE_THREAD===addr?'active':''}" onclick="selectThread('${esc(addr)}')">
      <div class="thread-title"><span class="thread-name">${esc(contactNameFor(addr))}</span><span class="thread-count">${list.length}</span></div>
      <div class="thread-sub">${esc(last.text)}</div>
    </div>`;
  }
  el.innerHTML = html;
}

function selectThread(addr) {
  ACTIVE_THREAD = addr;
  if (addr !== "__all__" && addr !== "__new__") {
    document.getElementById("send-to").value = addr;
  } else if (addr === "__new__") {
    document.getElementById("send-to").value = "";
  }
  renderThreads();
  renderMessages();
  if (isMobile()) setSidebarCollapsed(true);
  if (addr === "__new__") document.getElementById("send-to").focus();
}

function renderMessages() {
  const msgs = (STATE.messages || []).filter(m => ACTIVE_THREAD === "__all__" || ACTIVE_THREAD === "__new__" || m.address === ACTIVE_THREAD);
  document.getElementById("chat-title").textContent = ACTIVE_THREAD === "__all__" ? "All Messages" : (ACTIVE_THREAD === "__new__" ? "New Message" : contactNameFor(ACTIVE_THREAD));
  document.getElementById("chat-sub").textContent = (ACTIVE_THREAD !== "__all__" && ACTIVE_THREAD !== "__new__") ? ACTIVE_THREAD : "";
  const box = document.getElementById("chat-msgs");
  if (!msgs.length) {
    box.innerHTML = `<div style="color:var(--muted);margin:auto;text-align:center">No messages to display. Connect &amp; Sync your inReach.</div>`;
    return;
  }
  box.innerHTML = msgs.map(m => {
    const isOut = m.direction === "OUTBOUND";
    const tBadge = m.transport === "SATELLITE" ? `<span class="badge sat">Iridium Sat</span>`
      : (m.transport === "INTERNET" ? `<span class="badge net">Internet</span>`
      : (m.transport === "SATELLITE+INTERNET" ? `<span class="badge sat">Sat+Net</span>`
      : `<span class="badge pend">${esc(m.state)}</span>`));
    const gps = (m.lat != null && m.lon != null)
      ? `<span>📍 ${m.lat}, ${m.lon}${m.alt_m != null ? ` (${m.alt_m}m)` : ""}</span>` : "";
    const who = ACTIVE_THREAD === "__all__" ? `<span>${isOut ? "→" : "←"} ${esc(contactNameFor(m.address))}</span>` : "";
    return `<div class="bubble ${isOut ? 'out' : 'in'}">
      <div class="bubble-text">${esc(m.text)}</div>
      <div class="bubble-meta">${tBadge}${who}<span>${esc(m.created)}</span>${gps}</div>
    </div>`;
  }).join("");
  box.scrollTop = box.scrollHeight;
}

function renderContacts() {
  const conn = !!STATE.connected;
  const qtSel = document.getElementById("qt-select");
  qtSel.innerHTML = `<option value="">Quick Text…</option>` +
    (STATE.quick_texts || []).map(q => `<option value="${esc(q)}">${esc(q)}</option>`).join("");

  const contacts = STATE.contacts || [];
  document.getElementById("contacts-list").innerHTML = contacts.map((c, idx) => {
    const addr = c.mobile || c.email || c.inreach || "";
    const meta = [c.organization, c.mobile, c.email, c.inreach].filter(Boolean).join(" • ");
    const dis = conn ? "" : "disabled";
    const roTag = c.read_only ? ` <span class="badge pend" title="Locked on device buttons (Garmin Explore synced); editable via BLE host">Device RO</span>` : "";
    return `<div class="list-row">
      <div class="list-row-main"><strong>${esc(c.name)}</strong>${roTag}<div style="font-size:12px;color:var(--muted)">${esc(meta || "(no details)")}</div></div>
      <div class="row-actions">
        ${addr ? `<button class="sm" onclick="messageContact(${idx})">Msg</button>` : ""}
        <button class="sm" ${dis} onclick="openContactEditor(${idx})">Edit</button>
        <button class="sm danger-btn" ${dis} onclick="deleteContact(${idx})">×</button>
      </div>
    </div>`;
  }).join("") || "<span style='color:var(--muted)'>No contacts loaded.</span>";

  const presets = STATE.presets || [];
  document.getElementById("presets-list").innerHTML = presets.map((p, idx) =>
    `<div class="list-row">
      <div class="list-row-main">
        <div><strong>[${esc(p.code)}]</strong> ${esc(p.text)}</div>
        <div style="font-size:12px;color:var(--muted)">To: ${esc((p.addresses||[]).join(", ") || "(none)")}</div>
      </div>
      <div class="row-actions">
        <button class="sm primary" ${conn ? "" : "disabled"} onclick="sendPreset(${idx})">Send</button>
        <button class="sm" ${conn ? "" : "disabled"} onclick="openPresetEditor(${idx})">Edit</button>
      </div>
    </div>`
  ).join("") || "<span style='color:var(--muted)'>No presets loaded.</span>";

  const qts = STATE.quick_texts || [];
  document.getElementById("quicktexts-list").innerHTML = qts.map((q, idx) =>
    `<div class="list-row">
      <span class="list-row-main">${esc(q)}</span>
      <div class="row-actions">
        <button class="sm" onclick="useQuickText(${idx})">Use</button>
        <button class="sm" ${conn ? "" : "disabled"} onclick="openQtEditor(${idx})">Edit</button>
        <button class="sm danger-btn" ${conn ? "" : "disabled"} onclick="deleteQuickText(${idx})">×</button>
      </div>
    </div>`
  ).join("") || "<span style='color:var(--muted)'>No quick texts loaded.</span>";
}

function messageContact(idx) {
  const c = (STATE?.contacts || [])[idx];
  if (!c) return;
  const addr = c.mobile || c.email || c.inreach || "";
  if (!addr) return;
  showTab("messages");
  selectThread(addr);
}

function useQuickText(idx) {
  const q = (STATE?.quick_texts || [])[idx];
  if (q == null) return;
  showTab("messages");
  document.getElementById("send-text").value = q;
  updateCharCount();
}

function openContactEditor(idx) {
  EDIT_CONTACT_IDX = idx;
  const c = idx >= 0 ? (STATE?.contacts || [])[idx] : null;
  document.getElementById("ce-title").textContent = c ? "Edit Contact" : "Add Contact";
  document.getElementById("ce-first").value = c ? (c.first_name || (!c.last_name ? c.name : "")) : "";
  document.getElementById("ce-last").value = c?.last_name || "";
  document.getElementById("ce-org").value = c?.organization || "";
  document.getElementById("ce-mobile").value = c?.mobile || "";
  document.getElementById("ce-email").value = c?.email || "";
  document.getElementById("ce-inreach").value = c?.inreach || "";
  document.getElementById("contact-editor").classList.add("open");
  document.getElementById("ce-first").focus();
}

function closeContactEditor() {
  EDIT_CONTACT_IDX = null;
  document.getElementById("contact-editor").classList.remove("open");
}

async function saveContactEditor() {
  const first_name = document.getElementById("ce-first").value.trim();
  const last_name = document.getElementById("ce-last").value.trim();
  const organization = document.getElementById("ce-org").value.trim();
  const mobile = document.getElementById("ce-mobile").value.trim();
  const email = document.getElementById("ce-email").value.trim();
  const inreach = document.getElementById("ce-inreach").value.trim();
  if (!first_name && !last_name && !organization) { toast("Enter a name or organization"); return; }
  if (!mobile && !email && !inreach) { toast("Enter at least one phone, email, or inReach address"); return; }

  const list = (STATE?.contacts || []).map(c => ({ ...c }));
  const now = Math.floor(Date.now() / 1000);
  if (EDIT_CONTACT_IDX != null && EDIT_CONTACT_IDX >= 0 && list[EDIT_CONTACT_IDX]) {
    const prev = list[EDIT_CONTACT_IDX];
    list[EDIT_CONTACT_IDX] = {
      ...prev,
      read_only: false,
      first_name, last_name, organization, mobile, email, inreach,
      name: `${first_name} ${last_name}`.trim() || organization,
      name_edit_time: now, email_edit_time: now, mobile_edit_time: now, inreach_edit_time: now,
    };
  } else {
    list.push({
      first_name, last_name, organization, mobile, email, inreach,
      name: `${first_name} ${last_name}`.trim() || organization,
      name_edit_time: now, email_edit_time: now, mobile_edit_time: now, inreach_edit_time: now,
    });
  }
  toast("Pushing contacts to inReach…");
  try {
    await api("/api/contacts", "POST", { contacts: list, deleted_uuids: [] });
    closeContactEditor();
    toast("Contacts saved to inReach!");
    await refreshState();
  } catch (e) { toast("Contact sync failed: " + e.message); }
}

async function deleteContact(idx) {
  const list = (STATE?.contacts || []).map(c => ({ ...c }));
  const target = list[idx];
  if (!target) return;
  if (!confirm(`Delete contact "${target.name}" from inReach?`)) return;
  list.splice(idx, 1);
  const deleted_uuids = target.uuid ? [target.uuid] : [];
  toast("Deleting contact on inReach…");
  try {
    await api("/api/contacts", "POST", { contacts: list, deleted_uuids });
    if (EDIT_CONTACT_IDX === idx) closeContactEditor();
    toast("Contact deleted from inReach!");
    await refreshState();
  } catch (e) { toast("Delete failed: " + e.message); }
}

function openPresetEditor(idx) {
  const p = (STATE?.presets || [])[idx];
  if (!p) return;
  EDIT_PRESET_IDX = idx;
  document.getElementById("pe-title").textContent = `Edit Preset [${p.code}]`;
  document.getElementById("pe-addrs").value = (p.addresses || []).join(", ");
  document.getElementById("pe-text").value = p.text || "";
  document.getElementById("preset-editor").classList.add("open");
  document.getElementById("pe-addrs").focus();
}

function closePresetEditor() {
  EDIT_PRESET_IDX = null;
  document.getElementById("preset-editor").classList.remove("open");
}

async function sendPreset(idx) {
  const p = (STATE?.presets || [])[idx];
  if (!p) return;
  const include_location = document.getElementById("preset-gps").checked;
  const toStr = (p.addresses || []).join(", ") || "(preset recipients)";
  if (!confirm(`Send Check-In [${p.code}] "${p.text}" to ${toStr}${include_location ? " with GPS" : ""}?`)) return;
  toast(`Queueing Check-In [${p.code}] via inReach…`);
  try {
    const res = await api("/api/send_preset", "POST", { code: p.code, include_location });
    toast(`Check-In [${p.code}] queued! UUID: ${(res.uuid || "").slice(0, 8)}`);
    await refreshState();
  } catch (e) { toast("Check-In failed: " + e.message); }
}

async function savePresetEditor() {
  if (EDIT_PRESET_IDX == null) return;
  const presets = (STATE?.presets || []).map(p => ({ ...p, addresses: [...(p.addresses || [])] }));
  const target = presets[EDIT_PRESET_IDX];
  if (!target) return;
  target.addresses = document.getElementById("pe-addrs").value.split(",").map(s => s.trim()).filter(Boolean);
  target.text = document.getElementById("pe-text").value.trim();
  toast("Pushing presets to inReach…");
  try {
    await api("/api/presets", "POST", { presets });
    closePresetEditor();
    toast("Presets saved to inReach!");
    await refreshState();
  } catch (e) { toast("Preset sync failed: " + e.message); }
}

async function addQuickText() {
  const inp = document.getElementById("qt-new-input");
  const val = inp.value.trim();
  if (!val) { toast("Enter quick text"); return; }
  const qts = [...(STATE?.quick_texts || []), val];
  toast("Pushing quick texts to inReach…");
  try {
    await api("/api/quick_texts", "POST", { quick_texts: qts });
    inp.value = "";
    toast("Quick text added to inReach!");
    await refreshState();
  } catch (e) { toast("Quick text sync failed: " + e.message); }
}

function openQtEditor(idx) {
  const val = (STATE?.quick_texts || [])[idx];
  if (val == null) return;
  EDIT_QT_IDX = idx;
  document.getElementById("qe-text").value = val;
  document.getElementById("qt-editor").classList.add("open");
  document.getElementById("qe-text").focus();
}

function closeQtEditor() {
  EDIT_QT_IDX = null;
  document.getElementById("qt-editor").classList.remove("open");
}

async function saveQtEditor() {
  if (EDIT_QT_IDX == null) return;
  const val = document.getElementById("qe-text").value.trim();
  if (!val) { toast("Quick text cannot be empty"); return; }
  const qts = [...(STATE?.quick_texts || [])];
  qts[EDIT_QT_IDX] = val;
  toast("Pushing quick texts to inReach…");
  try {
    await api("/api/quick_texts", "POST", { quick_texts: qts });
    closeQtEditor();
    toast("Quick texts saved to inReach!");
    await refreshState();
  } catch (e) { toast("Quick text sync failed: " + e.message); }
}

async function deleteQuickText(idx) {
  const qts = [...(STATE?.quick_texts || [])];
  if (idx < 0 || idx >= qts.length) return;
  qts.splice(idx, 1);
  toast("Updating quick texts on inReach…");
  try {
    await api("/api/quick_texts", "POST", { quick_texts: qts });
    if (EDIT_QT_IDX === idx) closeQtEditor();
    toast("Quick text removed from inReach!");
    await refreshState();
  } catch (e) { toast("Quick text sync failed: " + e.message); }
}

async function doMailboxCheck() {
  toast("Triggering satellite mailbox check…");
  try {
    await api("/api/mailbox_check", "POST", {});
    toast("Satellite mailbox check triggered");
    await refreshState();
  } catch (e) { toast("Mailbox check failed: " + e.message); }
}

function renderTracks() {
  const pts = (STATE.tracks || []).filter(p => p.lat != null && p.lon != null);
  document.getElementById("tracks-tbody").innerHTML = pts.map(p =>
    `<tr><td>${esc(p.timestamp)}</td><td>${p.lat}</td><td>${p.lon}</td><td>${p.alt_m ?? "—"}</td><td>${esc(p.fix || "—")}</td></tr>`
  ).join("") || `<tr><td colspan="5" style="color:var(--muted)">No track points loaded.</td></tr>`;

  const svg = document.getElementById("track-svg");
  if (!pts.length) { svg.innerHTML = `<text x="300" y="95" fill="#8b9bb0" text-anchor="middle">No GPS track points</text>`; return; }
  const lats = pts.map(p => p.lat), lons = pts.map(p => p.lon);
  const minLat = Math.min(...lats), maxLat = Math.max(...lats);
  const minLon = Math.min(...lons), maxLon = Math.max(...lons);
  const dx = (maxLon - minLon) || 0.001, dy = (maxLat - minLat) || 0.001;
  const coords = pts.map(p => {
    const x = 30 + ((p.lon - minLon) / dx) * 540;
    const y = 155 - ((p.lat - minLat) / dy) * 130;
    return [x.toFixed(1), y.toFixed(1)];
  });
  const poly = coords.map(c => c.join(",")).join(" ");
  const dots = coords.map(c => `<circle cx="${c[0]}" cy="${c[1]}" r="3.5" fill="#38bdf8"/>`).join("");
  svg.innerHTML = `<polyline fill="none" stroke="#38bdf8" stroke-width="2" points="${poly}"/>${dots}`;
}

function renderKV(elId, obj) {
  const entries = Object.entries(obj || {}).filter(([,v]) => v != null && v !== "");
  document.getElementById(elId).innerHTML = entries.map(([k, v]) =>
    `<div class="k">${esc(k)}</div><div>${esc(Array.isArray(v) ? v.join(", ") : v)}</div>`
  ).join("") || `<div class="k">—</div><div>Not loaded</div>`;
}

function renderDevice() {
  renderKV("dev-kv", STATE.device);
  renderKV("plan-kv", STATE.plan);
  renderKV("weather-kv", STATE.weather);
  const log = document.getElementById("event-log");
  log.innerHTML = (STATE.events || []).slice(-100).map(e => `<div class="log-line">${esc(e)}</div>`).join("") || "<div style='color:var(--muted)'>Waiting for events…</div>";
  log.scrollTop = log.scrollHeight;
}

function insertQuickText(sel) {
  if (!sel.value) return;
  document.getElementById("send-text").value = sel.value;
  sel.value = "";
  updateCharCount();
}

function updateCharCount() {
  const n = document.getElementById("send-text").value.length;
  const el = document.getElementById("char-count");
  el.textContent = n + " / 160";
  el.style.color = n > 160 ? "var(--danger)" : "var(--muted)";
}

function handleComposeKey(ev) {
  if ((ev.metaKey || ev.ctrlKey) && ev.key === "Enter") {
    ev.preventDefault();
    if (!document.getElementById("btn-send").disabled) doSend();
  }
}

async function api(path, method="GET", body=null) {
  const opts = { method, headers: {} };
  if (body !== null) { opts.headers["Content-Type"] = "application/json"; opts.body = JSON.stringify(body); }
  const r = await fetch(path, opts);
  const data = await r.json();
  if (!r.ok) throw new Error(data.error || r.statusText);
  return data;
}

async function refreshState() {
  STATE = await api("/api/state");
  render();
}

async function doScan() {
  toast("Scanning BLE for Garmin devices…");
  try {
    const devs = await api("/api/scan", "POST", {});
    const sel = document.getElementById("dev-select");
    sel.innerHTML = `<option value="">Auto-discover Garmin BLE</option>` +
      devs.map(d => `<option value="${esc(d.address)}">${esc(d.name)} (${esc(d.address)}, RSSI ${d.rssi})</option>`).join("");
    toast(`Found ${devs.length} Garmin device(s)`);
  } catch (e) { toast("Scan error: " + e.message); }
}

async function toggleConnect() {
  try {
    if (STATE?.connected) {
      await api("/api/disconnect", "POST", {});
      toast("Disconnected");
    } else {
      const id = document.getElementById("dev-select").value || null;
      toast("Connecting & syncing…");
      await api("/api/connect", "POST", { id });
      toast("Connected!");
    }
    await refreshState();
  } catch (e) { toast("Error: " + e.message); }
}

async function doSync() {
  toast("Syncing messages, contacts, tracks…");
  try { await api("/api/sync", "POST", {}); await refreshState(); toast("Sync complete"); }
  catch (e) { toast("Sync error: " + e.message); }
}

async function doSend() {
  const to = document.getElementById("send-to").value.trim();
  const text = document.getElementById("send-text").value.trim();
  const include_location = document.getElementById("send-gps").checked;
  if (!to || !text) { toast("Enter recipient and message text"); return; }
  try {
    const res = await api("/api/send", "POST", { to, text, include_location });
    document.getElementById("send-text").value = "";
    updateCharCount();
    toast("Queued for satellite! UUID: " + (res.uuid || "").slice(0, 8));
    await refreshState();
  } catch (e) { toast("Send failed: " + e.message); }
}

initSidebarLayout();
const es = new EventSource("/api/events");
es.onmessage = () => refreshState();
refreshState();
</script>
</body>
</html>
"""


class WebAppController:
  """Manages BLE session (or synthetic demo state) and SSE broadcast subscribers."""

  def __init__(self, target_id: str | None = None, demo: bool = False, verbose: bool = False):
    self.target_id = target_id
    self.demo = demo
    self.verbose = verbose
    self.client: InReachClient | None = None
    self._lock = asyncio.Lock()
    self._sse_queues: set[asyncio.Queue[str]] = set()
    self.state: dict[str, Any] = {
      "connected": False,
      "demo_mode": demo,
      "device_id": target_id,
      "battery_pct": None,
      "device": {},
      "plan": {},
      "tracking": {},
      "weather": {},
      "messages": [],
      "contacts": [],
      "presets": [],
      "quick_texts": [],
      "tracks": [],
      "events": [],
    }
    if demo:
      self._load_demo_state()

  def _load_demo_state(self) -> None:
    now = int(time.time())
    self.state.update({
      "connected": True,
      "demo_mode": True,
      "device_id": "DEMO-INREACH-MESSENGER",
      "battery_pct": 84,
      "device": {
        "model_name": "inReach® Messenger (Demo)",
        "firmware": "4.12",
        "product_id": 4134,
        "unit_id": 1234567890,
        "imei": "300000000000000",
        "activation_status": "ACTIVE",
        "transports": ["SBD", "PHONE"],
        "inreach_address": "demo@inreach.garmin.com",
        "messenger_phone": "+15550001111",
        "mailbox_check_status": "NOT_CHECKING",
        "last_mailbox_check": fmt_ts(now - 900),
        "sos_status": "OFF",
      },
      "plan": {
        "plan_name": "inReach Enabled Plan",
        "usage_cycle_start": fmt_ts(now - 86400 * 10),
        "text_messages_used": 4,
        "presets_used": 2,
        "track_points_used": 12,
      },
      "tracking": {"tracking_state": "OFF", "last_track_end": fmt_ts(now - 3600)},
      "weather": {
        "max_protocol_version": 1,
        "forecast_types": ["BASIC", "PREMIUM", "MARINE"],
        "forecast_providers": ["DARK_SKY", "OCENS", "METEOBLUE"],
        "sync_forecast_types": ["BASIC", "PREMIUM", "MARINE"],
      },
      "contacts": [
        {
          "type": "contact",
          "uuid": "00000000-0000-4000-8000-000000000101",
          "read_only": False,
          "name": "Jane Doe",
          "first_name": "Jane",
          "last_name": "Doe",
          "organization": "",
          "mobile": "+15551234567",
          "email": "jane@example.com",
          "inreach": "",
          "imei": "",
        },
        {
          "type": "contact",
          "uuid": "00000000-0000-4000-8000-000000000102",
          "read_only": False,
          "name": "Alex Trail",
          "first_name": "Alex",
          "last_name": "Trail",
          "organization": "",
          "mobile": "",
          "email": "",
          "inreach": "alex@inreach.garmin.com",
          "imei": "",
        },
      ],
      "presets": [
        {"type": "preset", "code": 1, "text": "Checking in, everything is okay.", "addresses": ["+15551234567"]},
        {"type": "preset", "code": 2, "text": "Starting camp here.", "addresses": ["+15551234567"]},
      ],
      "quick_texts": ["On my way", "Running 30 mins late", "At the trailhead"],
      "messages": [
        {
          "uuid": "00000000-0000-8000-8000-000000000001",
          "direction": "OUTBOUND",
          "address": "+15551234567",
          "text": "Reached summit ridge, clear sky!",
          "created": fmt_ts(now - 1800),
          "created_unix": now - 1800,
          "modified": fmt_ts(now - 1740),
          "state": "SENT",
          "transport": "SATELLITE",
          "lat": 37.7749,
          "lon": -122.4194,
          "alt_m": 420.5,
        },
        {
          "uuid": "00000000-0000-8000-8000-000000000002",
          "direction": "INBOUND",
          "address": "+15551234567",
          "text": "Copy that! Safe hike down.",
          "created": fmt_ts(now - 1200),
          "created_unix": now - 1200,
          "modified": fmt_ts(now - 1150),
          "state": "SENT",
          "transport": "SATELLITE",
          "lat": None,
          "lon": None,
          "alt_m": None,
        },
      ],
      "tracks": [
        {"timestamp": fmt_ts(now - 7200), "unix_ts": now - 7200, "lat": 37.7710, "lon": -122.4250, "alt_m": 210.0, "fix": "THREE_D"},
        {"timestamp": fmt_ts(now - 5400), "unix_ts": now - 5400, "lat": 37.7731, "lon": -122.4222, "alt_m": 315.2, "fix": "THREE_D"},
        {"timestamp": fmt_ts(now - 3600), "unix_ts": now - 3600, "lat": 37.7749, "lon": -122.4194, "alt_m": 420.5, "fix": "THREE_D"},
      ],
      "events": [f"[{fmt_ts(now)}] Demo mode initialized (no live BLE hardware required)"],
    })

  def _log_event(self, line: str) -> None:
    entry = f"[{fmt_ts(int(time.time()))}] {line}"
    self.state["events"].append(entry)
    self.state["events"] = self.state["events"][-200:]
    self._notify_sse("update")

  def _notify_sse(self, msg: str) -> None:
    for q in list(self._sse_queues):
      try:
        q.put_nowait(msg)
      except asyncio.QueueFull:
        pass

  def _on_smart_event(self, rid: int, smart: gdi_smart_pb2.Smart, _raw: bytes) -> None:
    if smart.HasField("inreach_messaging_service"):
      m = smart.inreach_messaging_service
      if m.HasField("message_received_notification"):
        d = message_pb_to_dict(m.message_received_notification.mesg)
        self.state["messages"].append(d)
        self._log_event(f"29.21 MESSAGE {d['direction']} {d['address']}: {d['text']!r}")
        return
      if m.HasField("message_status_notification"):
        st = m.message_status_notification
        u_str = uuid_pb_to_str(st.uuid)
        st_name = decode_message_status(st.status)
        med_name = decode_mediums(st.mediums if st.HasField("mediums") else 0)
        for existing in self.state["messages"]:
          if existing.get("uuid") == u_str:
            existing["state"] = st_name
            existing["transport"] = med_name
            if st.HasField("modified_time"):
              existing["modified"] = fmt_ts(st.modified_time)
        self._log_event(f"29.20 STATUS uuid={u_str} state={st_name} transport={med_name}")
        return
      if m.HasField("emergency_messaging_status_notification"):
        es = m.emergency_messaging_status_notification.session
        st_name = EMERGENCY_STATUS_NAMES.get(es.status, str(es.status))
        self.state["device"]["sos_status"] = st_name
        self._log_event(f"29.22 SOS_STATUS (read-only) -> {st_name}")
        return
    self._log_event(f"Unsolicited Smart event #{rid}")

  async def connect(self, dev_id: str | None = None) -> None:
    if self.demo:
      self.state["connected"] = True
      self._log_event("Demo connected")
      return
    async with self._lock:
      if self.client and self.client.is_connected:
        await self.client.disconnect()
      self.client = InReachClient(dev_id or self.target_id, verbose=self.verbose)
      self.client.on_smart_event = self._on_smart_event
      await self.client.connect()
      self.state["connected"] = True
      self.state["device_id"] = self.client.target_id
      await self.client.subscribe_messaging()
      self._log_event(f"Connected to {self.client.target_id} and subscribed (29.17)")
    await self.sync_all()

  async def disconnect(self) -> None:
    if self.demo:
      self.state["connected"] = False
      self._log_event("Demo disconnected")
      return
    async with self._lock:
      if self.client:
        await self.client.disconnect()
        self.client = None
      self.state["connected"] = False
      self._log_event("Disconnected")

  async def sync_all(self) -> None:
    if self.demo:
      self._log_event("Demo sync complete")
      return
    async with self._lock:
      if not self.client or not self.client.is_connected:
        raise RuntimeError("Not connected")
      self.state["battery_pct"] = await self.client.read_battery()
      self.state["device"] = await self.client.get_device_account_info()
      self.state["plan"] = await self.client.get_plan_info()
      self.state["tracking"] = await self.client.get_tracking_status()
      self.state["weather"] = await self.client.get_weather_capabilities()
      msgs = await self.client.list_and_read_messages(limit=50)
      msgs.sort(key=lambda m: m.get("created_unix") or 0)
      self.state["messages"] = msgs
      c_data = await self.client.read_contacts_presets_quicktexts(limit=50)
      self.state["contacts"] = c_data["contacts"]
      self.state["presets"] = c_data["presets"]
      self.state["quick_texts"] = c_data["quick_texts"]
      self.state["tracks"] = await self.client.read_tracks(limit=50)
      self._log_event(f"Synced {len(msgs)} msgs, {len(c_data['contacts'])} contacts, {len(self.state['tracks'])} track pts")

  async def send_message(self, to: str, text: str, include_location: bool = True) -> dict[str, Any]:
    if self.demo:
      now = int(time.time())
      u = str(uuid_mod.uuid4())
      self.state["messages"].append({
        "uuid": u,
        "direction": "OUTBOUND",
        "address": to,
        "text": text,
        "created": fmt_ts(now),
        "created_unix": now,
        "modified": fmt_ts(now),
        "state": "PENDING",
        "transport": "NONE",
        "lat": 37.7749 if include_location else None,
        "lon": -122.4194 if include_location else None,
        "alt_m": 420.5 if include_location else None,
      })
      self._log_event(f"[DEMO] Queued message to {to} (supplyLocation={include_location})")
      return {"ok": True, "status": 1, "uuid": u}
    async with self._lock:
      if not self.client or not self.client.is_connected:
        raise RuntimeError("Not connected")
      chk = await self.client.check_recipient(to)
      if not chk.get("ok"):
        raise RuntimeError(f"Recipient check failed: {chk}")
      if len(text) > (chk.get("max_chars") or 160):
        raise RuntimeError(f"Message exceeds {chk.get('max_chars') or 160} characters")
      res = await self.client.send_message(to, text, include_location=include_location)
      if res.get("ok"):
        now = res["sent_unix"]
        self.state["messages"].append({
          "uuid": res["uuid"],
          "direction": "OUTBOUND",
          "address": to,
          "text": text,
          "created": fmt_ts(now),
          "created_unix": now,
          "modified": fmt_ts(now),
          "state": "PENDING",
          "transport": "NONE",
          "lat": None,
          "lon": None,
          "alt_m": None,
        })
        self._log_event(f"Queued outbound message to {to} (uuid={res['uuid']}, supplyLocation={include_location})")
      return res

  async def send_preset(self, code: int, include_location: bool = True) -> dict[str, Any]:
    preset_obj = next((p for p in self.state.get("presets", []) if int(p.get("code") or 0) == int(code)), None)
    p_text = preset_obj["text"] if preset_obj else f"Check-In [{code}]"
    p_addrs = preset_obj.get("addresses", []) if preset_obj else []
    primary_addr = ", ".join(p_addrs) if p_addrs else f"Preset #{code}"

    if self.demo:
      now = int(time.time())
      u = str(uuid_mod.uuid4())
      self.state["messages"].append({
        "uuid": u,
        "direction": "OUTBOUND",
        "msg_type": "PRESET",
        "preset_mesg_id": int(code),
        "address": primary_addr,
        "text": p_text,
        "created": fmt_ts(now),
        "created_unix": now,
        "modified": fmt_ts(now),
        "state": "PENDING",
        "transport": "NONE",
        "lat": 37.7749 if include_location else None,
        "lon": -122.4194 if include_location else None,
        "alt_m": 420.5 if include_location else None,
      })
      self._log_event(f"[DEMO] Queued Check-In [{code}] (supplyLocation={include_location})")
      return {"ok": True, "status": 1, "preset_code": int(code), "uuid": u}
    async with self._lock:
      if not self.client or not self.client.is_connected:
        raise RuntimeError("Not connected")
      res = await self.client.send_preset(int(code), include_location=include_location)
      if not res.get("ok"):
        raise RuntimeError(res.get("error") or f"Send preset failed (status={res.get('status')})")
      now = res["sent_unix"]
      self.state["messages"].append({
        "uuid": res["uuid"],
        "direction": "OUTBOUND",
        "msg_type": "PRESET",
        "preset_mesg_id": int(code),
        "address": primary_addr,
        "text": p_text,
        "created": fmt_ts(now),
        "created_unix": now,
        "modified": fmt_ts(now),
        "state": "PENDING",
        "transport": "NONE",
        "lat": None,
        "lon": None,
        "alt_m": None,
      })
      self._log_event(f"Queued Check-In [{code}] (uuid={res['uuid']}, supplyLocation={include_location})")
      return res

  async def save_quick_texts(self, quick_texts: list[str]) -> dict[str, Any]:
    cleaned = [str(q).strip() for q in quick_texts if str(q).strip()]
    if self.demo:
      self.state["quick_texts"] = cleaned
      self._log_event(f"[DEMO] Saved {len(cleaned)} quick text(s)")
      return {"ok": True, "quick_texts": cleaned}
    async with self._lock:
      if not self.client or not self.client.is_connected:
        raise RuntimeError("Not connected")
      res = await self.client.push_quick_texts(cleaned)
      if not res.get("ok"):
        raise RuntimeError(res.get("error") or f"Push quick texts failed: {res}")
      c_data = await self.client.read_contacts_presets_quicktexts(limit=50)
      self.state["quick_texts"] = c_data["quick_texts"]
      self._log_event(f"Pushed {len(cleaned)} quick text(s) to inReach (device now has {len(c_data['quick_texts'])})")
      return {**res, "quick_texts": self.state["quick_texts"]}

  async def save_presets(self, presets: list[dict[str, Any]]) -> dict[str, Any]:
    cleaned: list[dict[str, Any]] = []
    for idx, p in enumerate(presets, 1):
      cleaned.append({
        "type": "preset",
        "code": int(p.get("code") if p.get("code") is not None else idx),
        "addresses": [str(a).strip() for a in (p.get("addresses") or []) if str(a).strip()],
        "special_addresses": [int(sa) for sa in (p.get("special_addresses") or [])],
        "text": str(p.get("text") or "").strip(),
      })
    if self.demo:
      self.state["presets"] = cleaned
      self._log_event(f"[DEMO] Saved {len(cleaned)} preset(s)")
      return {"ok": True, "presets": cleaned}
    async with self._lock:
      if not self.client or not self.client.is_connected:
        raise RuntimeError("Not connected")
      res = await self.client.push_presets(cleaned)
      if not res.get("ok"):
        raise RuntimeError(res.get("error") or f"Push presets failed: {res}")
      c_data = await self.client.read_contacts_presets_quicktexts(limit=50)
      self.state["presets"] = c_data["presets"]
      self._log_event(f"Pushed {len(cleaned)} preset(s) to inReach (device now has {len(c_data['presets'])})")
      return {**res, "presets": self.state["presets"]}

  async def save_contacts(
    self,
    contacts: list[dict[str, Any]],
    deleted_uuids: list[str] | None = None,
  ) -> dict[str, Any]:
    now = int(time.time())
    normalized = [normalize_contact_dict(c, now) for c in contacts]
    del_list = [str(u).strip() for u in (deleted_uuids or []) if str(u).strip()]
    if self.demo:
      self.state["contacts"] = normalized
      self._log_event(f"[DEMO] Saved {len(normalized)} contact(s) ({len(del_list)} deleted)")
      return {"ok": True, "contacts": normalized}
    async with self._lock:
      if not self.client or not self.client.is_connected:
        raise RuntimeError("Not connected")
      res = await self.client.push_contacts(normalized, deleted_uuids=del_list)
      if not res.get("ok"):
        raise RuntimeError(res.get("error") or f"Push contacts failed: {res}")
      c_data = await self.client.read_contacts_presets_quicktexts(limit=50)
      self.state["contacts"] = c_data["contacts"]
      self._log_event(f"Pushed {len(normalized)} contact(s) to inReach (device now has {len(c_data['contacts'])})")
      return {**res, "contacts": self.state["contacts"]}

  async def mailbox_check(self) -> dict[str, Any]:
    if self.demo:
      self.state["device"]["mailbox_check_status"] = "CHECKING"
      self.state["device"]["last_mailbox_check"] = fmt_ts(int(time.time()))
      self._log_event("[DEMO] Triggered satellite mailbox check (29.5)")
      return {"ok": True, "status": 1}
    async with self._lock:
      if not self.client or not self.client.is_connected:
        raise RuntimeError("Not connected")
      res = await self.client.trigger_mailbox_check()
      if not res.get("ok"):
        raise RuntimeError(res.get("error") or f"Mailbox check failed: {res}")
      self.state["device"] = await self.client.get_device_account_info()
      self._log_event(f"Triggered satellite mailbox check (29.5 -> status={res.get('status')})")
      return res

  def tracks_to_gpx(self) -> str:
    pts = [p for p in self.state.get("tracks", []) if p.get("lat") is not None and p.get("lon") is not None]
    trkpts = []
    for p in pts:
      ele = f"<ele>{p['alt_m']}</ele>" if p.get("alt_m") is not None else ""
      ts_iso = ""
      if p.get("unix_ts"):
        ts_iso = f"<time>{time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(p['unix_ts']))}</time>"
      trkpts.append(f'      <trkpt lat="{p["lat"]}" lon="{p["lon"]}">{ele}{ts_iso}</trkpt>')
    body = "\n".join(trkpts)
    return (
      '<?xml version="1.0" encoding="UTF-8"?>\n'
      '<gpx version="1.1" creator="open-reach" xmlns="http://www.topografix.com/GPX/1/1">\n'
      '  <trk><name>open-reach Track Export</name><trkseg>\n'
      f'{body}\n'
      '  </trkseg></trk>\n'
      '</gpx>\n'
    )


async def _send_http(writer: asyncio.StreamWriter, status: int, content_type: str, body: bytes) -> None:
  reason = {200: "OK", 400: "Bad Request", 404: "Not Found", 500: "Internal Server Error"}.get(status, "OK")
  hdr = (
    f"HTTP/1.1 {status} {reason}\r\n"
    f"Content-Type: {content_type}\r\n"
    f"Content-Length: {len(body)}\r\n"
    f"Cache-Control: no-store\r\n"
    f"Connection: close\r\n\r\n"
  ).encode("ascii")
  writer.write(hdr + body)
  await writer.drain()


async def create_web_server(
  ctrl: WebAppController,
  host: str = "127.0.0.1",
  port: int = 8765,
) -> asyncio.AbstractServer:
  async def handle_conn(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
    try:
      req_line = await asyncio.wait_for(reader.readline(), timeout=10.0)
      if not req_line:
        return
      parts = req_line.decode("latin1").strip().split()
      if len(parts) < 2:
        return
      method, path = parts[0], parts[1].split("?", 1)[0]
      headers: dict[str, str] = {}
      while True:
        line = await reader.readline()
        if not line or line in (b"\r\n", b"\n"):
          break
        if b":" in line:
          k, v = line.decode("latin1").split(":", 1)
          headers[k.strip().lower()] = v.strip()
      clen = int(headers.get("content-length", "0"))
      body_bytes = await reader.readexactly(clen) if clen > 0 else b""

      if method == "GET" and path == "/":
        await _send_http(writer, 200, "text/html; charset=utf-8", INDEX_HTML.encode("utf-8"))
      elif method == "GET" and path == "/api/state":
        await _send_http(writer, 200, "application/json", json.dumps(ctrl.state).encode("utf-8"))
      elif method == "GET" and path == "/api/tracks.gpx":
        await _send_http(writer, 200, "application/gpx+xml; charset=utf-8", ctrl.tracks_to_gpx().encode("utf-8"))
      elif method == "GET" and path == "/api/events":
        writer.write(
          b"HTTP/1.1 200 OK\r\nContent-Type: text/event-stream\r\n"
          b"Cache-Control: no-cache\r\nConnection: keep-alive\r\n\r\n"
        )
        await writer.drain()
        q: asyncio.Queue[str] = asyncio.Queue(maxsize=32)
        ctrl._sse_queues.add(q)
        try:
          while True:
            try:
              msg = await asyncio.wait_for(q.get(), timeout=15.0)
              writer.write(f"data: {msg}\n\n".encode("utf-8"))
            except TimeoutError:
              writer.write(b": keepalive\n\n")
            await writer.drain()
        except Exception:
          pass
        finally:
          ctrl._sse_queues.discard(q)
        return
      elif method == "POST" and path == "/api/scan":
        if ctrl.demo:
          res = [{"address": "DEMO-INREACH-MESSENGER", "name": "inReach Messenger (Demo)", "rssi": -48}]
        else:
          devs = await scan_garmin_devices(timeout=5.0)
          res = [{k: v for k, v in d.items() if k != "device"} for d in devs]
        await _send_http(writer, 200, "application/json", json.dumps(res).encode("utf-8"))
      elif method == "POST" and path == "/api/connect":
        payload = json.loads(body_bytes or b"{}")
        await ctrl.connect(payload.get("id"))
        await _send_http(writer, 200, "application/json", json.dumps({"ok": True}).encode("utf-8"))
      elif method == "POST" and path == "/api/disconnect":
        await ctrl.disconnect()
        await _send_http(writer, 200, "application/json", json.dumps({"ok": True}).encode("utf-8"))
      elif method == "POST" and path == "/api/sync":
        await ctrl.sync_all()
        await _send_http(writer, 200, "application/json", json.dumps({"ok": True}).encode("utf-8"))
      elif method == "POST" and path == "/api/send":
        payload = json.loads(body_bytes or b"{}")
        res = await ctrl.send_message(
          str(payload.get("to", "")).strip(),
          str(payload.get("text", "")).strip(),
          include_location=bool(payload.get("include_location", True)),
        )
        await _send_http(writer, 200, "application/json", json.dumps(res).encode("utf-8"))
      elif method == "POST" and path == "/api/send_preset":
        payload = json.loads(body_bytes or b"{}")
        res = await ctrl.send_preset(
          int(payload["code"]),
          include_location=bool(payload.get("include_location", True)),
        )
        await _send_http(writer, 200, "application/json", json.dumps(res).encode("utf-8"))
      elif method == "POST" and path == "/api/quick_texts":
        payload = json.loads(body_bytes or b"{}")
        res = await ctrl.save_quick_texts(list(payload.get("quick_texts") or []))
        await _send_http(writer, 200, "application/json", json.dumps(res).encode("utf-8"))
      elif method == "POST" and path == "/api/presets":
        payload = json.loads(body_bytes or b"{}")
        res = await ctrl.save_presets(list(payload.get("presets") or []))
        await _send_http(writer, 200, "application/json", json.dumps(res).encode("utf-8"))
      elif method == "POST" and path == "/api/contacts":
        payload = json.loads(body_bytes or b"{}")
        res = await ctrl.save_contacts(
          list(payload.get("contacts") or []),
          deleted_uuids=list(payload.get("deleted_uuids") or []),
        )
        await _send_http(writer, 200, "application/json", json.dumps(res).encode("utf-8"))
      elif method == "POST" and path == "/api/mailbox_check":
        res = await ctrl.mailbox_check()
        await _send_http(writer, 200, "application/json", json.dumps(res).encode("utf-8"))
      else:
        await _send_http(writer, 404, "application/json", json.dumps({"error": f"not found: {path}"}).encode("utf-8"))
    except Exception as exc:
      try:
        await _send_http(writer, 500, "application/json", json.dumps({"error": str(exc)}).encode("utf-8"))
      except Exception:
        pass
    finally:
      try:
        writer.close()
        await writer.wait_closed()
      except Exception:
        pass

  return await asyncio.start_server(handle_conn, host, port)


async def run_web_ui(
  target_id: str | None = None,
  host: str = "127.0.0.1",
  port: int = 8765,
  demo: bool = False,
  auto_connect: bool = False,
  open_browser: bool = True,
  verbose: bool = False,
) -> None:
  ctrl = WebAppController(target_id=target_id, demo=demo, verbose=verbose)
  server = await create_web_server(ctrl, host=host, port=port)
  url = f"http://{host}:{port}"
  print(f"open-reach Web UI listening on {url} (Ctrl-C to stop)", flush=True)
  if auto_connect and not demo:
    try:
      await ctrl.connect(target_id)
    except Exception as exc:
      print(f"Initial auto-connect failed (you can connect from the UI): {exc}", flush=True)
  if open_browser:
    try:
      webbrowser.open(url)
    except Exception:
      pass
  try:
    async with server:
      await server.serve_forever()
  finally:
    await ctrl.disconnect()
