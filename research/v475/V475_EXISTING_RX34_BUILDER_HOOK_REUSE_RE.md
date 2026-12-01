# V475 — reuse the already-installed native RX34 builder observation point

Date: 2026-12-01. Base: v2.3.1 exact source commit `614a55cda57296f6e460c740f556e534c4114f8b`; research continues from V474. Original retail EXE SHA256 `a45aaa36dd2f6cc151670a639ea5547043cf38ea79ff4178b963c6ed71f98d7b`.

## New verified finding

The existing v2.3.1 hook at RVA `0x22084F` is **not a separate helper**: it is an interior instruction boundary of the same native `FrpgModelDrawEntity` builder beginning at RVA `0x2200D0`. Retail bytes at 0x22084F are `48 8D 8F D0 00 00 00` (`lea rcx,[rdi+0xD0]`). Existing `flver_identity_detour.asm` documents the hook site and forwards `RDI` as `draw` and `RSI` as `renderer_context` to `dsrrl_clustered_pnts_builder_observer`, preserving GPR/XMM state and jumping to the original trampoline. The observer currently only calls `clustered_pnts_builder_event_bridge(draw,renderer_context)`.

The same native builder contains the type5/type6 issue calls at RVAs `0x220632` and `0x220639`, which target `0x1C0C10` and `0x1C0BE0`. Static RE confirms that this function uses the same `RDI` model instance and its embedded `FrpgDrawParam` at `entity+0x108`; the Light selector lanes are in that embedded object. A reproducible exact-SHA verifier `verify_v475_existing_builder_hook.py` checks original PE identity, function entry, hook-site bytes and both issuer call edges.

## Why this matters

A future exact-instance ingress may be added to the **already existing** observer/assembly hook, avoiding a second detour and avoiding a new independent native hook lifetime. It can obtain the same draw pointer and renderer context already passed into C++. This is narrower than hooking another function and can preserve the existing PointLight observer unchanged.

## What this does NOT establish

- The current observer is not yet a LightBank selector ingress; it only forwards to the clustered PointLight bridge.
- The V474 exact ticket journal is not wired to the active addon.
- We have not proven the exact material/MTD identity for each issued RX34 packet at this site.
- We have not proven a correct LightBank source-to-material mapping, a player/NPC owner, or PTDE pixel improvement.
- No production code, v2.3.1 binary, Source2/R43 protected path, or LightBank semantics were changed.

## Next implementation gate

Before code wiring, establish the exact ABI and ordering for the observer relative to every RX34 issue path and prove whether the native model pointer + embedded DrawParam + full registration handle can be correlated with the *same* issued GPU packet and its exact material/receiver. If the callback is only model-level and covers multiple material draws, it must not authorize per-material substitution. Use exact packet ticket + material identity at the consumer, otherwise fail open. No row30/31 forcing and no use of global latest-material.

Status: **HIGH CONFIDENCE — existing ingress location is reusable**; actual Source1/consumer bridge remains **OPEN**.
