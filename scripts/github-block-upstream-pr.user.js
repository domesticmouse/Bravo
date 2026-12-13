// ==UserScript==
// @name         Bravo: Block Upstream PRs (config101/Bravo -> domesticmouse/Bravo)
// @namespace    https://github.com/domesticmouse/Bravo
// @version      1.0.0
// @description  Prevents accidentally opening pull requests against config101/Bravo and redirects fork compare links to domesticmouse/Bravo.
// @match        https://github.com/config101/Bravo/*
// @match        https://github.com/domesticmouse/Bravo/*
// @grant        none
// @run-at       document-idle
// ==/UserScript==

(function () {
  "use strict";

  const UPSTREAM = "config101/Bravo";
  const FORK = "domesticmouse/Bravo";
  const FORK_OWNER = "domesticmouse";
  const DEFAULT_BASE_BRANCH = "main";
  const BANNER_ID = "bravo-upstream-pr-guardrail-banner";

  /**
   * Build the equivalent fork compare URL from an upstream compare URL.
   * Example:
   *   /config101/Bravo/compare/main...domesticmouse:Bravo:my-branch?expand=1
   * -> /domesticmouse/Bravo/compare/main...my-branch?expand=1
   */
  function buildForkCompareUrl(loc) {
    const prefix = `/${UPSTREAM}/compare/`;
    if (!loc.pathname.startsWith(prefix)) {
      return `https://github.com/${FORK}/compare`;
    }
    const spec = loc.pathname.slice(prefix.length);
    const parts = spec.split("...");
    let base = DEFAULT_BASE_BRANCH;
    let head = spec;
    if (parts.length === 2) {
      base = parts[0] || DEFAULT_BASE_BRANCH;
      head = parts[1];
    }
    // Strip fork owner/repo prefixes like "domesticmouse:Bravo:" or "domesticmouse:"
    const headBranch = head
      .replace(new RegExp(`^${FORK_OWNER}:Bravo:`, "i"), "")
      .replace(new RegExp(`^${FORK_OWNER}:`, "i"), "");
    const search = loc.search || "?expand=1";
    return `https://github.com/${FORK}/compare/${base}...${headBranch}${search}`;
  }

  /**
   * On domesticmouse/Bravo, rewrite "Compare & pull request" (/pull/new/<branch>)
   * links so they open a compare view directly on the fork instead of upstream.
   */
  function rewriteForkLinks() {
    if (!location.pathname.toLowerCase().startsWith(`/${FORK.toLowerCase()}`)) {
      return;
    }
    const pullNewPrefix = `/${FORK}/pull/new/`;
    const links = document.querySelectorAll(`a[href*="/pull/new/"]`);
    for (const link of links) {
      const href = link.getAttribute("href");
      if (!href) continue;
      const url = new URL(href, location.origin);
      if (url.pathname.toLowerCase().startsWith(pullNewPrefix.toLowerCase())) {
        const branch = url.pathname.slice(pullNewPrefix.length);
        if (branch) {
          link.setAttribute(
            "href",
            `/${FORK}/compare/${DEFAULT_BASE_BRANCH}...${branch}?expand=1`
          );
          link.title = `Redirected to ${FORK} by Bravo upstream guardrail`;
        }
      }
    }
  }

  /**
   * On config101/Bravo/compare/*, disable PR creation buttons and display a
   * prominent banner with a one-click link to switch to domesticmouse/Bravo.
   */
  function guardUpstreamCompare() {
    if (
      !location.pathname
        .toLowerCase()
        .startsWith(`/${UPSTREAM.toLowerCase()}/compare`)
    ) {
      const existing = document.getElementById(BANNER_ID);
      if (existing) existing.remove();
      return;
    }

    const forkUrl = buildForkCompareUrl(location);

    if (!document.getElementById(BANNER_ID)) {
      const banner = document.createElement("div");
      banner.id = BANNER_ID;
      banner.style.cssText = [
        "background:#cf222e",
        "color:#ffffff",
        "padding:12px 16px",
        "margin:12px auto",
        "max-width:1216px",
        "border-radius:6px",
        "display:flex",
        "align-items:center",
        "justify-content:space-between",
        "gap:12px",
        "font-size:14px",
        "font-weight:600",
        "box-shadow:0 2px 8px rgba(0,0,0,0.2)",
      ].join(";");

      const text = document.createElement("span");
      text.textContent = `STOP: You are opening a PR against upstream (${UPSTREAM}). PR submission is disabled by your Bravo guardrail.`;

      const link = document.createElement("a");
      link.href = forkUrl;
      link.textContent = `Switch to ${FORK}`;
      link.style.cssText = [
        "background:#ffffff",
        "color:#cf222e",
        "padding:6px 12px",
        "border-radius:6px",
        "text-decoration:none",
        "white-space:nowrap",
        "font-weight:700",
      ].join(";");

      banner.appendChild(text);
      banner.appendChild(link);

      const container =
        document.querySelector("main") || document.body;
      container.prepend(banner);
    }

    // Disable "Create pull request" submit buttons on the upstream compare page.
    const buttons = document.querySelectorAll(
      'button[type="submit"], button.hx_create-pr-button, button.js-pull-request-button'
    );
    for (const btn of buttons) {
      const label = (btn.textContent || "").trim().toLowerCase();
      if (label.includes("create pull request") || label.includes("create draft pull request")) {
        btn.disabled = true;
        btn.style.opacity = "0.4";
        btn.style.cursor = "not-allowed";
        btn.title = `Blocked by Bravo guardrail: open PRs against ${FORK} instead`;
      }
    }
  }

  function applyGuardrails() {
    rewriteForkLinks();
    guardUpstreamCompare();
  }

  applyGuardrails();
  document.addEventListener("turbo:load", applyGuardrails);
  document.addEventListener("turbo:render", applyGuardrails);

  const observer = new MutationObserver(() => applyGuardrails());
  observer.observe(document.documentElement, {
    childList: true,
    subtree: true,
  });
})();
