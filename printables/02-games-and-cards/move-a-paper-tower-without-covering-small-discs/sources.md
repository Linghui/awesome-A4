# Source and reuse
Classic Tower of Hanoi mathematical puzzle, background [Wolfram MathWorld](https://mathworld.wolfram.com/TowerofHanoi.html). Our arrangement of reusable width-numbered discs and all illustrations, examples and writing are original CC0 1.0; no source diagrams or text copied. This uses the standard rule permitting moves between any pair of pads, not the linear variant.

The routes were generated and checked by recursively moving the top n−1 stack to an intermediate pad, transferring the largest disc, and restoring the n−1 stack on top. Any solution has to clear n−1 discs to move the largest, then put n−1 on the destination. The recurrence for the shortest route is T(n) = 2T(n−1)+1 with T(0)=0, giving 7 and 15. No hands-on claims are made.
