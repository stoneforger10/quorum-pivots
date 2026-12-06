# QuorumPivots — Exact Voting Power from Published Charters

**Contribution type**

Builder → Intelligent Contracts

QuorumPivots computes exactly which coalitions win under a charter written in prose. GenLayer's leader and validators independently fetch the complete commit-pinned charter, verify its SHA-256, and extract the quota, voting weights, and individually required affirmative votes. They compare the full evidence and all normalized rule fields exactly.

The accepted rule determines a packed bitset of winning coalitions. A public query explains each coalition's outcome and lists the losing coalitions that each member can turn into winners. These witnesses make the raw Banzhaf swing counts independently checkable.

In the fictional gallery charter, SOUND has the lowest weight, yet its vote is required. The contract distinguishes a five-vote coalition lacking SOUND from a four-vote coalition that includes it.
