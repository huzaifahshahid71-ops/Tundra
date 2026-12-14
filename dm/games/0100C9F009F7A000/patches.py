"""Use the shared BF2 player camera timing correction for standalone Torna."""
from nxn_compat_engine_patches import bf2_camera_binding, bf2_camera_step   # sync_nxnative.py: not in Polar's engine_patches

MATCH_STUBS = {'main': [bf2_camera_step]}
BINDING = bf2_camera_binding
