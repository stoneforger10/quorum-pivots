# StudioNet verification

- [Deployed contract](https://explorer-studio.genlayer.com/address/0x9BdDcB05F061Ee9Be1093e746DF3559D4E700aCC)
- [Exact deployed source](https://github.com/stoneforger10/quorum-pivots/blob/30e43b1fdcd01438407c108878b2da6c0f3078ae/contracts/QuorumPivots.py)
- [Complete evidence, queries, and receipts](PROOFS.json)

The deployment and charter compilation finalized with validator majority agreement. The deployed code matched the published source. The stored charter matched the pinned document and the expected quota, weights, and required affirmative vote.

| Operation | Receipt | Agree votes |
| --- | --- | ---: |
| Deployment | [StudioNet transaction](https://explorer-studio.genlayer.com/transactions/0x1d009445bf53113c8bb4ce2c0c4b32a20b6379d43f2228ce1a3dc82b4b84a277) | 3 |
| Compile charter | [StudioNet transaction](https://explorer-studio.genlayer.com/transactions/0x578565ae97681a1f18e4231a021ce8a47b84943ca909413f554743937774d8eb) | 3 |

The ART and LIGHT coalition loses with five votes because SOUND is absent. ART and SOUND win with four votes. The script verified all eight coalition outcomes. For each reported swing, it verified a loss before adding the named member and a win afterward.

| Member | Raw swing count | Losing-coalition masks |
| --- | ---: | --- |
| ART | 2 | 4, 6 |
| LIGHT | 0 | — |
| SOUND | 2 | 1, 3 |

Run `npm ci` and `node scripts/live.mjs --verify-only` to recheck the receipts and public views.
