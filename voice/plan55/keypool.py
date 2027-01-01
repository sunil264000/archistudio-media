"""ElevenLabs multi-key pool: free + paid accounts, with rotation.

Reads keys from:
  RECORDING_POOL   - newline-separated list of API keys (preferred)
  RECORDING_ACCOUNT - single legacy key (backward compatible)

Env:
  ALLOW_FREE_TIER  - "true" (default) to include free-tier accounts
"""
import os
import json
import urllib.request
import urllib.error

API = "https://api.elevenlabs.io/v1"

# ElevenLabs subscription tier names that count as paid.
PAID_TIERS = {
    "starter",
    "creator",
    "pro",
    "scale",
    "business",
    "enterprise",
}


def load_keys():
    """Collect unique non-empty keys from env, preserving order."""
    raw = []
    pool = os.environ.get("RECORDING_POOL", "")
    raw += [k.strip() for k in pool.splitlines()]
    single = os.environ.get("RECORDING_ACCOUNT", "").strip()
    if single:
        raw.append(single)

    seen = set()
    out = []
    for k in raw:
        if k and k not in seen:
            seen.add(k)
            out.append(k)
    return out


def _get(path, key):
    """GET an ElevenLabs API path with the given key."""
    req = urllib.request.Request(
        f"{API}{path}",
        headers={"xi-api-key": key, "Accept": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def account_info(key):
    """Return tier/credit info for one key. Raises on invalid key."""
    sub = _get("/user/subscription", key)
    limit = int(sub.get("character_limit") or 0)
    used = int(sub.get("character_count") or 0)
    tier = (sub.get("tier") or "free").lower()
    return {
        "key": key,
        "tier": tier,
        "paid": tier in PAID_TIERS,
        "limit": limit,
        "used": used,
        "remaining": max(0, limit - used),
    }


def usable_keys(allow_free=True):
    """Return all keys that have credits left, paid accounts first."""
    out = []
    for k in load_keys():
        try:
            info = account_info(k)
        except urllib.error.HTTPError as e:
            print(f"[keypool] key ...{k[-4:]} rejected: HTTP {e.code}")
            continue
        except Exception as e:
            print(f"[keypool] key ...{k[-4:]} error: {e}")
            continue

        if not info["paid"] and not allow_free:
            print(f"[keypool] ...{k[-4:]} is {info['tier']} -> skipped (paid only)")
            continue
        if info["remaining"] <= 0:
            print(f"[keypool] ...{k[-4:]} out of credits")
            continue

        out.append(info)

    # paid first, then highest remaining credits
    out.sort(key=lambda i: (not i["paid"], -i["remaining"]))
    return out


def total_remaining(keys):
    """Combined remaining credits across all usable keys."""
    return sum(k["remaining"] for k in keys)


class Rotator:
    """Walk through usable keys; move to the next on quota/429/401."""

    def __init__(self, keys):
        self.keys = keys
        self.i = 0

    @property
    def current(self):
        if not self.keys:
            raise RuntimeError("no usable ElevenLabs key")
        return self.keys[self.i]["key"]

    @property
    def current_info(self):
        if not self.keys:
            raise RuntimeError("no usable ElevenLabs key")
        return self.keys[self.i]

    def next(self):
        self.i += 1
        if self.i >= len(self.keys):
            raise RuntimeError("all keys exhausted")
        print(f"[keypool] rotating to key ...{self.keys[self.i]['key'][-4:]}")
        return self.current

    def charge(self, chars):
        """Deduct characters used; auto-advance if this key is spent."""
        if not self.keys:
            return
        self.keys[self.i]["remaining"] -= chars
        if self.keys[self.i]["remaining"] <= 0 and self.i + 1 < len(self.keys):
            self.next()
