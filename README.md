# QuorumPivots

QuorumPivots computes how often each member is pivotal under a published weighted voting charter. Deploy with the GitHub commit path and SHA-256 of one JSON charter containing a roster of two to six members and a prose rule. Anyone can call `compile()`.

The leader and validators independently fetch the complete pinned charter. Each verifies the digest and extracts the quota, every member's weight, and every member whose affirmative vote is individually required. Validators compare the exact source and normalized rule. An unresolved rule leaves the charter pending.

The contract compiles a bitset with one bit per coalition. A coalition wins when its weight reaches the quorum and all required members are present. `coalition(mask)` explains an individual outcome. Member positions in the source roster determine the bits in each mask.

`pivots()` gives exact raw Banzhaf swing counts and the masks that witness them. Each witness is a losing coalition that wins when the named member joins. `get_charter()` exposes the complete source and normalized rule. The demo uses a fictional gallery charter.

```sh
pip install -r requirements-dev.txt
genvm-lint check contracts/QuorumPivots.py
python -m pytest tests -q
```

[StudioNet verification](LIVE_PROOFS.md) · [Submission text](SUBMISSION.md)
