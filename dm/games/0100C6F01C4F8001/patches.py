"""Timing and render-thread synchronization for Japanese Peace Walker HD Edition."""
from nxn_compat_engine_patches import peace_walker_60_fps, peace_walker_60_fps_binding, peace_walker_render_thread_sync, peace_walker_render_thread_sync_binding   # sync_nxnative.py: not in Polar's engine_patches

MATCH_CUTS = {'main': [peace_walker_60_fps]}
MATCH_STUBS = {'main': [peace_walker_render_thread_sync]}
BINDING = peace_walker_render_thread_sync_binding + peace_walker_60_fps_binding
