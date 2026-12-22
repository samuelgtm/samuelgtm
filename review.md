# A $427.50 quote in four decisions

**This is a fictional exercise. Every quote and site ID belongs to this example.**

At 09:08 UTC, which sites qualified for a visit? The answer depends on which records had arrived when the reviewer looked.

| Known by | Source at E | Best order | Grant for this draft | Amount held |
|---|---|---|---|---:|
| 09:10 | E1 qualifies | E → Q → W | G1 | $0 |
| 09:11 | E2 withdraws E1 | W → Q | None | $427.50 |
| 09:15 | E3 qualifies | E → Q → W | None | $427.50 |
| 09:17 | E3 qualifies | E → Q → W | G2 | $0 |

E2 took effect at 09:07 and arrived at 09:11. E3 took effect at 09:08 and arrived at 09:15. E and W share a parent. They cannot share a qualification.

## Check the numbers

Fifty units at $10 make $500. Take 5% off, then 10% off the remaining $475. The two deductions are $25 and $47.50. The only quote belongs to E. Do not sum successive views of it.

Start at (0,0). E is (1,3), W is (4,1) and Q is (3,7). Count horizontal and vertical distance, including the return. E → Q → W costs 4 + 6 + 7 + 5. W → Q costs 5 + 7 + 10. Both fit a 24-unit limit. When distances tie, use the earliest stop in the order E, W, Q at the first differing position.

## Test the decision

1. Read only the evidence available to the reviewer at that cutoff.
2. Compute the feasible order and price. Check that the quoted site is present.
3. Match the current terms, order and evidence to the exact human grant.
4. Before starting any pending work, check again. If a prior outcome is unknown, preserve the reservation and reconcile it.

Try copying G1 into the third row. The price, order and distance agree. The source has changed from E1 to E3, so the original approval fails. Only G2 covers E3. Neither approval permits sending anything.

[Back to the three questions](README.md)
