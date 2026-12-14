"""SORA allocator reservation cut for Trails in the Sky 1st Chapter (Asian release)."""
from nxn_compat_engine_patches import sora_allocator_reservation, sora_allocator_reservation_binding   # sync_nxnative.py: not in Polar's engine_patches

MATCH_CUTS = {'main': [sora_allocator_reservation]}
BINDING = sora_allocator_reservation_binding
