#!/usr/bin/env python3
"""Source contract for reusing the existing RX34 builder observer.
Retail EXE witness is checked separately against the owner's exact binary.
"""
from pathlib import Path
asm=Path("renderer-core/integrated/flver_identity_detour.asm").read_text()
cpp=Path("renderer-core/src/runtime/flver_engine_hooks.cpp").read_text()
assert "retail\n; 0x14022084F" in asm
assert "mov rcx,rdi\n    mov rdx,rsi\n    call dsrrl_clustered_pnts_builder_observer" in asm
assert "void dsrrl_clustered_pnts_builder_observer(" in cpp
start=cpp.index("void dsrrl_clustered_pnts_builder_observer(")
end=cpp.index("\n}",start)+2
body=cpp[start:end]
assert "clustered_pnts_builder_event_bridge(" in body
assert "pmetal_env_source_selector_event(" not in body
assert "pmetal_producer_state_latest(" not in body
assert "g_dsrrl_flver_builder_trampoline" in asm
print("V475_EXISTING_HOOK_SOURCE_CONTRACT PASS: exact draw/context forwarded; observer still PointLight-only")
print("V475_LIGHTBANK_INGRESS_WIRED=NO (expected research-only state)")
