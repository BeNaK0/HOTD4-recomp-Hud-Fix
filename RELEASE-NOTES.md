# HOTD4 v1.3.33

Windows performance update for [#51](https://github.com/davidptrssvea/HOTD4-recomp/issues/51).

Periodic cabinet saves now run on a background thread so slow storage can no longer hold up gameplay during those writes. The save format stays the same. Normal exit waits for pending changes. A forced termination can lose the most recent pending changes.

If you still see periodic stutter, please run Play HOTD4 (Performance Log).cmd and attach the new CSV to #51.
