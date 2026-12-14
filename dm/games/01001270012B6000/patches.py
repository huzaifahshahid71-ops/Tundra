"""Use the shared SONIC FORCES render divisor rule."""
from nxn_compat_engine_patches import sonic_forces_render_binding, sonic_forces_render_divisor   # sync_nxnative.py: not in Polar's engine_patches

MATCH_CUTS = {'main': [sonic_forces_render_divisor]}
BINDING = sonic_forces_render_binding
