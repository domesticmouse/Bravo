#!/usr/bin/env python3
"""PreToolUse hook: block accidental PRs, issues, or pushes to upstream (config101/Bravo)."""

from __future__ import annotations

import json
import re
import shlex
import sys

FORK_REPO = "domesticmouse/Bravo"
FORK_REPO_NORM = FORK_REPO.lower()
UPSTREAM_REPO = "config101/Bravo"
UPSTREAM_REPO_NORM = UPSTREAM_REPO.lower()

SHELL_SEPARATORS = {"&&", "||", ";", "|", "&", "\n"}
COMMAND_WRAPPERS = {"env", "command", "noglob", "nohup", "time"}

GH_PR_WRITE_SUBCOMMANDS = {
    "create",
    "edit",
    "comment",
    "close",
    "reopen",
    "merge",
    "ready",
    "review",
    "revert",
    "update-branch",
}
GH_ISSUE_WRITE_SUBCOMMANDS = {
    "create",
    "edit",
    "comment",
    "close",
    "reopen",
    "delete",
    "develop",
    "pin",
    "unpin",
    "transfer",
    "lock",
    "unlock",
}

GIT_GLOBAL_VALUE_FLAGS = {
    "-C",
    "-c",
    "--git-dir",
    "--work-tree",
    "--namespace",
    "--super-prefix",
    "--config-env",
}
GIT_PUSH_VALUE_FLAGS = {
    "--repo",
    "--receive-pack",
    "--exec",
    "-o",
    "--push-option",
}


def _emit(obj: dict[str, str]) -> int:
    print(json.dumps(obj))
    return 0


def _normalize_repo(value: str) -> str:
    s = value.strip().lower()
    s = re.sub(r"^(?:https?://|ssh://git@|git@)", "", s)
    s = re.sub(r"^github\.com[:/]", "", s)
    s = s.removesuffix(".git").strip("/")
    return s


def _is_upstream_ref(value: str) -> bool:
    norm = _normalize_repo(value)
    return norm == UPSTREAM_REPO_NORM or UPSTREAM_REPO_NORM in norm


def _split_segments(command: str) -> list[list[str]]:
    """Split a shell command string into individual command token lists."""
    try:
        lexer = shlex.shlex(command, posix=True, punctuation_chars=True)
        lexer.whitespace_split = True
        tokens = list(lexer)
    except ValueError:
        tokens = command.split()

    segments: list[list[str]] = []
    current: list[str] = []
    for tok in tokens:
        if tok in SHELL_SEPARATORS or "\n" in tok:
            if current:
                segments.append(current)
                current = []
        else:
            current.append(tok)
    if current:
        segments.append(current)
    return segments


def _strip_wrappers(tokens: list[str]) -> list[str]:
    """Strip leading env assignments and simple shell wrappers."""
    idx = 0
    while idx < len(tokens):
        tok = tokens[idx]
        if re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", tok):
            idx += 1
            continue
        if tok in COMMAND_WRAPPERS:
            idx += 1
            while idx < len(tokens) and tokens[idx].startswith("-"):
                idx += 1
            continue
        break
    return tokens[idx:]


def _extract_gh_repo_flag(tokens: list[str]) -> str | None:
    for idx, tok in enumerate(tokens):
        if tok in {"-R", "--repo"} and idx + 1 < len(tokens):
            return tokens[idx + 1]
        if tok.startswith("--repo="):
            return tok.split("=", 1)[1]
        if tok.startswith("-R") and len(tok) > 2:
            return tok[2:]
    return None


def _check_gh(tokens: list[str]) -> str | None:
    if len(tokens) < 2:
        return None
    sub = tokens[1]
    action = tokens[2] if len(tokens) > 2 and not tokens[2].startswith("-") else None
    repo_flag = _extract_gh_repo_flag(tokens[1:])
    norm_repo = _normalize_repo(repo_flag) if repo_flag else None

    if sub == "pr" and action == "create":
        if not norm_repo:
            return (
                f"Blocked: `gh pr create` must explicitly pass `--repo {FORK_REPO}` "
                f"so pull requests are never opened against upstream ({UPSTREAM_REPO})."
            )
        if norm_repo != FORK_REPO_NORM:
            return (
                f"Blocked: refusing to open a pull request against `{repo_flag}`. "
                f"Use `--repo {FORK_REPO}` instead."
            )

    if (
        sub == "pr"
        and action in GH_PR_WRITE_SUBCOMMANDS
        and norm_repo == UPSTREAM_REPO_NORM
    ):
        return (
            f"Blocked: refusing to run `gh pr {action}` against upstream ({UPSTREAM_REPO}). "
            f"Target `{FORK_REPO}` instead."
        )

    if (
        sub == "issue"
        and action in GH_ISSUE_WRITE_SUBCOMMANDS
        and norm_repo == UPSTREAM_REPO_NORM
    ):
        return (
            f"Blocked: refusing to run `gh issue {action}` against upstream ({UPSTREAM_REPO}). "
            f"Target `{FORK_REPO}` instead."
        )

    if sub == "repo" and action == "set-default":
        for tok in tokens[3:]:
            if not tok.startswith("-") and _is_upstream_ref(tok):
                return (
                    f"Blocked: refusing to set default gh repo to upstream ({UPSTREAM_REPO}). "
                    f"Keep `{FORK_REPO}` as the default."
                )

    if sub == "api":
        rest = tokens[2:]
        targets_upstream = any(
            f"repos/{UPSTREAM_REPO_NORM}" in tok.lower() for tok in rest
        )
        if targets_upstream:
            is_mutating = False
            for idx, tok in enumerate(rest):
                if tok in {"-X", "--method"} and idx + 1 < len(rest):
                    if rest[idx + 1].upper() in {"POST", "PUT", "PATCH", "DELETE"}:
                        is_mutating = True
                elif tok.startswith("--method="):
                    if tok.split("=", 1)[1].upper() in {
                        "POST",
                        "PUT",
                        "PATCH",
                        "DELETE",
                    }:
                        is_mutating = True
                elif tok in {
                    "-f",
                    "-F",
                    "--raw-field",
                    "--field",
                    "--input",
                } or tok.startswith(("--raw-field=", "--field=", "--input=")):
                    is_mutating = True
            if is_mutating:
                return (
                    f"Blocked: refusing mutating `gh api` request against upstream "
                    f"({UPSTREAM_REPO}). Target `{FORK_REPO}` instead."
                )

    return None


def _check_git(tokens: list[str]) -> str | None:
    idx = 1
    while idx < len(tokens) and tokens[idx].startswith("-"):
        tok = tokens[idx]
        idx += 1
        if tok in GIT_GLOBAL_VALUE_FLAGS and idx < len(tokens):
            idx += 1
    if idx >= len(tokens):
        return None

    sub = tokens[idx]
    args = tokens[idx + 1 :]

    if sub == "push":
        pos_args: list[str] = []
        i = 0
        while i < len(args):
            tok = args[i]
            if tok == "--":
                pos_args.extend(args[i + 1 :])
                break
            if tok.startswith("--repo="):
                repo_val = tok.split("=", 1)[1]
                if repo_val == "upstream" or _is_upstream_ref(repo_val):
                    return (
                        f"Blocked: pushing to upstream ({UPSTREAM_REPO}) is prohibited. "
                        f"Push to `origin` ({FORK_REPO}) instead."
                    )
                i += 1
                continue
            if tok in GIT_PUSH_VALUE_FLAGS:
                if tok == "--repo" and i + 1 < len(args):
                    repo_val = args[i + 1]
                    if repo_val == "upstream" or _is_upstream_ref(repo_val):
                        return (
                            f"Blocked: pushing to upstream ({UPSTREAM_REPO}) is prohibited. "
                            f"Push to `origin` ({FORK_REPO}) instead."
                        )
                i += 2
                continue
            if tok.startswith("-"):
                i += 1
                continue
            pos_args.append(tok)
            i += 1

        if pos_args:
            remote_target = pos_args[0]
            if remote_target == "upstream" or _is_upstream_ref(remote_target):
                return (
                    f"Blocked: pushing to upstream ({UPSTREAM_REPO}) is prohibited. "
                    f"Push to `origin` ({FORK_REPO}) instead."
                )

    if (
        sub == "remote"
        and args
        and args[0] == "set-url"
        and "--push" in args[1:]
        and "upstream" in args[1:]
        and any(_is_upstream_ref(t) for t in args[1:])
    ):
        return (
            f"Blocked: refusing to re-enable push URL for upstream ({UPSTREAM_REPO})."
        )

    return None


def inspect_command(command: str) -> str | None:
    """Return a block reason if command targets upstream for PR/issue/push, else None."""
    for segment in _split_segments(command):
        tokens = _strip_wrappers(segment)
        if not tokens:
            continue
        binary = tokens[0].rsplit("/", 1)[-1]
        if binary == "gh":
            reason = _check_gh(tokens)
            if reason:
                return reason
        elif binary == "git":
            reason = _check_git(tokens)
            if reason:
                return reason
    return None


def main() -> int:
    raw = sys.stdin.read().strip()
    if not raw:
        return _emit({"decision": "allow"})
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        return _emit({"decision": "allow"})

    tool_call = payload.get("toolCall") or {}
    args = tool_call.get("args") or {}
    command = args.get("CommandLine") or args.get("commandLine")
    if not isinstance(command, str) or not command.strip():
        return _emit({"decision": "allow"})

    reason = inspect_command(command)
    if reason:
        return _emit({"decision": "deny", "reason": reason})
    return _emit({"decision": "allow"})


if __name__ == "__main__":
    raise SystemExit(main())
